# AI 社團活動報名系統

輸入姓名與一句話報名社團期末活動，透過 Groq AI (`openai/gpt-oss-20b`) 解析社團與人數，並以 SQLite 儲存紀錄、Gradio 提供網頁介面。

## 執行方式

1. 安裝套件：`pip install -r requirements.txt`
2. 複製 `.env.example` 為 `.env`，填入 `GROQ_API_KEY`
3. 啟動程式：`python app.py`