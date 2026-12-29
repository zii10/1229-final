# AI 社團活動報名系統

輸入姓名與一句話報名社團期末活動，透過 Groq AI (`openai/gpt-oss-20b`) 解析社團與人數，並以 SQLite 儲存紀錄、Gradio 提供網頁介面。

## 執行方式

1. 安裝套件：`pip install -r requirements.txt`
2. 複製 `.env.example` 為 `.env`，填入 `GROQ_API_KEY`
3. 啟動程式：`python app.py`

## 系統架構

| 檔案 | 職責 |
| --- | --- |
| `config.py` | **設定層**：存放社團清單、名額上限、人數範圍、字數上限、模型名稱、資料庫檔名 |
| `ai_service.py` | **AI 呼叫與解讀層**：讀取 API key、呼叫 Groq、解析 AI 回覆，並提供測試用假 AI |
| `repository.py` | **資料層**：所有 SQLite 操作（建表、新增、刪除、查詢報名紀錄與各社團人數） |
| `service.py` | **應用邏輯層**：輸入檢查、錯誤與成功訊息、名額計算與重複報名檢查 |
| `app.py` | **介面層**：Gradio 網頁畫面與事件綁定 |