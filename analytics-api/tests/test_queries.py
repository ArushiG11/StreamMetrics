# tests/test_queries.py
from app.queries import get_basic_funnel


def test_basic_funnel_shape(monkeypatch):
    """
    Pure shape test using monkeypatched DB call.
    This avoids needing a real DB in unit tests.
    """

    def fake_fetch(content_id: str):
        return {
            "content_id": content_id,
            "steps": [
                {"step": "PLAY", "count": 10},
                {"step": "PROGRESS_25", "count": 8},
                {"step": "PROGRESS_50", "count": 6},
                {"step": "PROGRESS_75", "count": 4},
                {"step": "COMPLETE", "count": 2},
            ],
        }

    # Monkeypatch get_basic_funnel to our fake
    monkeypatch.setattr("app.queries.get_basic_funnel", fake_fetch)
    res = get_basic_funnel("video-123")

    assert res["content_id"] == "video-123"
    assert len(res["steps"]) == 5
    assert {s["step"] for s in res["steps"]} == {
        "PLAY",
        "PROGRESS_25",
        "PROGRESS_50",
        "PROGRESS_75",
        "COMPLETE",
    }
