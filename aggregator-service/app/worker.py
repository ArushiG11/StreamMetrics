# app/worker.py
import json
import signal
import sys
from concurrent.futures import TimeoutError as FuturesTimeoutError

from google.cloud import pubsub_v1

from .config import settings
from .utils.logger import logger
from .db import init_pool, close_pool
from .processors import process_event


class Worker:
    def __init__(self) -> None:
        self.subscriber = pubsub_v1.SubscriberClient()
        self.subscription_path = self.subscriber.subscription_path(
            settings.gcp_project_id, settings.pubsub_subscription
        )
        self.streaming_pull_future = None

    def _callback(self, message: pubsub_v1.subscriber.message.Message) -> None:
        try:
            event = json.loads(message.data.decode("utf-8"))
            logger.debug(f"Received message: {event}")
            process_event(event)
            message.ack()
        except Exception as e:
            logger.error(f"Error handling message: {e}")
            # NACK to allow retry; in production you may send to a DLQ
            message.nack()

    def start(self) -> None:
        logger.info(
            f"Starting aggregator worker on subscription {self.subscription_path}"
        )
        init_pool()  # Ensure DB pool is ready

        self.streaming_pull_future = self.subscriber.subscribe(
            self.subscription_path, callback=self._callback
        )
        logger.info("Aggregator worker is now listening for messages...")

        def shutdown(signum, frame):
            logger.info(f"Received signal {signum}, shutting down gracefully...")
            self.stop()
            sys.exit(0)

        signal.signal(signal.SIGINT, shutdown)
        signal.signal(signal.SIGTERM, shutdown)

        try:
            self.streaming_pull_future.result()
        except FuturesTimeoutError:
            logger.warning("Streaming pull future timed out")
        except Exception as e:
            logger.error(f"Worker stopped due to error: {e}")
        finally:
            self.stop()

    def stop(self) -> None:
        logger.info("Stopping worker...")
        if self.streaming_pull_future:
            self.streaming_pull_future.cancel()
        self.subscriber.close()
        close_pool()
        logger.info("Worker stopped")


def main() -> None:
    worker = Worker()
    worker.start()


if __name__ == "__main__":
    main()
