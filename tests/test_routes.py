"""Run from the project root:  python tests/test_routes.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app import CLASSES, TRAINERS, app

client = app.test_client()


def test_home():
    page = client.get("/")
    assert page.status_code == 200
    assert b"IRON" in page.data and b"Forge Your" in page.data
    assert b'href="/classes"' in page.data
    assert b'href="/trainers"' in page.data


def test_classes():
    assert len(CLASSES) == 4
    page = client.get("/classes")
    assert page.status_code == 200
    for gym_class in CLASSES:
        assert gym_class["name"].encode() in page.data
        assert gym_class["days"].encode() in page.data
        assert gym_class["time"].encode() in page.data
    assert b"Back to Home" in page.data


def test_trainers():
    assert len(TRAINERS) == 3
    page = client.get("/trainers")
    assert page.status_code == 200
    for trainer in TRAINERS:
        assert trainer["name"].encode() in page.data
        # Jinja escapes & as &amp; in the rendered HTML.
        assert trainer["specialty"].replace("&", "&amp;").encode() in page.data
    assert b"Back to Home" in page.data


if __name__ == "__main__":
    test_home()
    test_classes()
    test_trainers()
    print("All gym route tests passed.")
