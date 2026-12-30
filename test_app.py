from app import build_status_message


def test_build_status_message():
    assert build_status_message("staging") == "App v1.0.0 is live in staging!"
