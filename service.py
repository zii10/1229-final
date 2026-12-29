from typing import Callable, List, Optional, Tuple
import config
import repository
import ai_service


AnalyzerFunc = Callable[[str], Tuple[bool, str, Optional[int]]]


def init_system(db_path: Optional[str] = None) -> None:
    repository.init_db(db_path)


def register_club(
    name: str,
    content: str,
    analyzer: Optional[AnalyzerFunc] = None,
    db_path: Optional[str] = None,
) -> str:
    clean_name = (name or "").strip()
    if not clean_name:
        return "請填寫姓名。"

    if not content or not content.strip():
        return "請輸入報名內容。"

    if len(content) > config.MAX_CONTENT_LENGTH:
        return f"內容太長，請在 {config.MAX_CONTENT_LENGTH} 字以內。"

    ai_fn = analyzer or ai_service.analyze_registration
    ok, club, count = ai_fn(content)

    if not ok:
        return "AI 暫時無法回應，請稍後再試。"

    if club not in config.CLUBS:
        return "請說明要報名哪個社團（例如：吉他社、熱舞社）。"

    if (
        not isinstance(count, int)
        or isinstance(count, bool)
        or count < config.MIN_PEOPLE
        or count > config.MAX_PEOPLE
    ):
        return f"每次報名 {config.MIN_PEOPLE} 到 {config.MAX_PEOPLE} 人。"

    if repository.has_registered(clean_name, club, db_path):
        return f"{clean_name}已經報名過{club}了。"

    counts = repository.get_club_counts(db_path)
    used = counts.get(club, 0)
    remaining = config.MAX_CAPACITY - used

    if count > remaining:
        return f"{club}只剩 {remaining} 個名額。"

    reg_id = repository.insert_registration(clean_name, club, count, db_path)
    return f"已報名{club}，共 {count} 人，報名編號 {reg_id}。活動前一天會寄提醒信。"


def get_quota_table(db_path: Optional[str] = None) -> List[List]:
    counts = repository.get_club_counts(db_path)
    rows = []
    for club in config.CLUBS:
        used = counts.get(club, 0)
        remaining = config.MAX_CAPACITY - used
        rows.append([club, used, remaining])
    return rows


def cancel_registration(reg_id_input, db_path: Optional[str] = None) -> str:
    try:
        reg_id = int(str(reg_id_input).strip())
    except (ValueError, TypeError):
        return f"找不到 {reg_id_input} 號報名。"

    result = repository.delete_registration(reg_id, db_path)
    if result is None:
        return f"找不到 {reg_id} 號報名。"

    club, count = result
    return f"已取消 {reg_id} 號報名，{club}釋出 {count} 個名額。"