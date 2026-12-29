import os
from typing import Optional, Tuple
from dotenv import load_dotenv
from groq import Groq
import config

load_dotenv()


def parse_ai_response(text: str) -> Tuple[str, Optional[int]]:
    """將 AI 回覆的 '社團|人數' 解析並對照社團清單。"""
    if not text or "|" not in text:
        return "未知", None

    parts = text.strip().splitlines()[0].split("|", 1)
    raw_club = parts[0].strip()
    raw_count = parts[1].strip()

    club = raw_club if raw_club in config.CLUBS else "未知"

    try:
        count = int(raw_count)
    except ValueError:
        count = None

    return club, count


def analyze_registration(content: str) -> Tuple[bool, str, Optional[int]]:
    """
    呼叫 Groq API 解析報名內容。
    回傳: (是否呼叫成功, 社團名稱或'未知', 人數或None)
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return False, "未知", None

    clubs_str = "、".join(config.CLUBS)
    system_prompt = (
        f"你是一個社團報名小幫手。可報名的社團有：{clubs_str}。\n"
        "請判斷使用者的報名內容，只回覆一行，兩個欄位用直線符號 | 隔開：社團|人數\n"
        "例如：吉他社|2\n"
        "沒有寫人數時，人數為 1。\n"
        "如果無法判斷是哪一個社團，社團請填「未知」。\n"
        "不要輸出任何其他說明文字。"
    )

    try:
        client = Groq(api_key=api_key)
        completion = client.chat.completions.create(
            model=config.MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": content},
            ],
            temperature=0,
        )
        reply = completion.choices[0].message.content or ""
        club, count = parse_ai_response(reply)
        return True, club, count
    except Exception:
        return False, "未知", None


def fake_analyze_registration(content: str) -> Tuple[bool, str, Optional[int]]:
    """提供測試與離線使用的假 AI。"""
    if "FAIL" in content:
        return False, "未知", None

    club = "未知"
    for c in config.CLUBS:
        if c in content:
            club = c
            break

    import re
    match = re.search(r"(\d+)", content)
    count = int(match.group(1)) if match else 1
    return True, club, count