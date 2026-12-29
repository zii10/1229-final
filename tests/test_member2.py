import ai_service
import config


def test_fake_analyze_registration_success(monkeypatch):
    monkeypatch.setattr(config, "CLUBS", ["吉他社", "熱舞社", "攝影社", "羽球社"])
    ok, club, count = ai_service.fake_analyze_registration("我想報羽球社 2 人")
    assert ok is True
    assert club == "羽球社"
    assert count == 2


def test_fake_analyze_registration_fail():
    ok, club, count = ai_service.fake_analyze_registration("FAIL 測試")
    assert ok is False
    assert club == "未知"
    assert count is None


def test_parse_ai_response_valid(monkeypatch):
    monkeypatch.setattr(config, "CLUBS", ["吉他社", "熱舞社", "攝影社", "羽球社"])
    club, count = ai_service.parse_ai_response("羽球社|3")
    assert club == "羽球社"
    assert count == 3


def test_parse_ai_response_invalid():
    club, count = ai_service.parse_ai_response("亂回的文字")
    assert club == "未知"
    assert count is None