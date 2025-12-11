# app/pubsub_client.py
import json
from typing import Dict, Any

from google.cloud import pubsub_v1

from .config import settings
from .utils.logger import logger


class PubSubPublisher:
    def __init__(self) -> None:
        self.project_id = settings.gcp_project_id
        self.topic_id = settings.pubsub_topic
        self.publisher = pubsub_v1.PublisherClient()
        self.topic_path = self.publisher.topic_path(self.project_id, self.topic_id)
        logger.info(f"Initialized Pub/Sub publisher for topic {self.topic_path}")

    def publish_event(self, event: Dict[str, Any]) -> None:
        """
        Publish an event dict to Pub/Sub as UTF-8 JSON bytes.
        """
        data = json.dumps(event).encode("utf-8")
        future = self.publisher.publish(self.topic_path, data=data)
        message_id = future.result()
        logger.debug(f"Published message to Pub/Sub: message_id={message_id}")


publisher = PubSubPublisher()
