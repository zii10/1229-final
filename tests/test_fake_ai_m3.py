import ai_service


def test_fake_ai_default_count():
    ok, club, count = ai_service.fake_analyze_registration("我想報名吉他社")
    assert ok is True
    assert club == "吉他社"
    assert count == 1
