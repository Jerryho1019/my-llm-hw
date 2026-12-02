# AI 客服信件自動分類系統

本專案使用 Python (`uv`) 呼叫 OpenAI API，透過 **Structured Outputs（結構化輸出）** 自動解析客戶來信，輸出分類、緊急程度、摘要與建議回覆。

## 專案結構
- `src/main.py`：核心 AI 程式，定義 Pydantic 資料結構並呼叫 LLM 進行結構化解析[cite: 14]。
- `src/generate_page.py`：呼叫主程式執行測試案例，並生成靜態展示網頁 `dist/index.html`[cite: 14]。
- `.github/workflows/deploy.yml`：GitHub Actions 自動化工作流程，每次推送時自動呼叫 LLM 並部署至 GitHub Pages。

## 執行步驟
1. 安裝依賴套件：
   ```bash
   uv sync
