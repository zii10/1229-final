import ai_service
import service


def test_register_success(tmp_path):
    db_file = str(tmp_path / "test.db")
    service.init_system(db_file)
    msg = service.register_club(
        "王小明",
        "我想報名吉他社，我們 2 個人",
        analyzer=ai_service.fake_analyze_registration,
        db_path=db_file,
    )
    assert "已報名吉他社，共 2 人，報名編號 1。" in msg