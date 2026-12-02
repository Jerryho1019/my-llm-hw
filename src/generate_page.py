import os
import sys

# 確保可以順利匯入同資料夾下的 main.py
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from main import analyze_email


def build_website():
    test_emails = [
        "你好，我昨天購買了你們的軟體，但今天登入時一直顯示錯誤代碼 500，無法正常開啟，請儘速幫我處理！",
        "請問你們的企業版方案有支援多人同時編輯嗎？另外年繳是否有優惠價格？謝謝。",
    ]

    results_html = ""
    for idx, email in enumerate(test_emails, start=1):
        print(f"正在分析第 {idx} 封測試信件...")
        result = analyze_email(email)
        raw_json = result.model_dump_json(indent=2)

        results_html += f"""
        <div class="result-box">
            <h3>測試案例 {idx}</h3>
            <p><strong>輸入測試信件：</strong>「{email}」</p>
            <ul>
                <li><strong>分類：</strong> <span class="badge">{result.category}</span></li>
                <li><strong>緊急度：</strong> {result.urgency}</li>
                <li><strong>摘要：</strong> {result.summary}</li>
                <li><strong>建議回覆：</strong> {result.suggested_reply}</li>
            </ul>
            <details>
                <summary>查看 LLM 原始結構化 JSON 輸出</summary>
                <pre><code>{raw_json}</code></pre>
            </details>
        </div>
        """

    html_content = f"""<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI 客服信件自動分類系統</title>
    <style>
        body {{ font-family: sans-serif; margin: 40px auto; max-width: 860px; background: #f4f6f9; line-height: 1.6; padding: 0 20px; }}
        .card {{ background: #fff; padding: 24px; border-radius: 8px; margin-bottom: 20px; box-shadow: 0 2px 5px rgba(0,0,0,0.08); }}
        .result-box {{ background: #f8fafc; border-left: 4px solid #2563eb; padding: 16px; margin-bottom: 16px; border-radius: 4px; }}
        h1 {{ color: #1e293b; }}
        h2 {{ color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 6px; }}
        .badge {{ background: #2563eb; color: #fff; padding: 3px 10px; border-radius: 4px; font-size: 0.9em; }}
        pre {{ background: #1e293b; color: #f8fafc; padding: 15px; border-radius: 6px; overflow-x: auto; }}
        summary {{ cursor: pointer; color: #2563eb; font-weight: bold; margin-top: 8px; }}
    </style>
</head>
<body>
    <h1>AI 客服信件自動分類系統 - 作品頁</h1>

    <div class="card">
        <h2>1. 做了什麼</h2>
        <p>本專案使用 Python（uv）串接 Google Gemini API，利用 <strong>Structured Outputs（結構化輸出）</strong> 技術，自動解析非結構化的客戶來信，精準輸出信件分類、緊急程度、重點摘要與建議回覆草稿。</p>
    </div>

    <div class="card">
        <h2>2. 怎麼執行</h2>
        <pre><code># 1. 下載專案並安裝套件
git clone https://github.com/Jerryho1019/my-llm-hw.git
cd my-llm-hw
uv sync

# 2. 建立 .env 檔案並填入你的金鑰
echo "GEMINI_API_KEY=你的API金鑰" > .env

# 3. 執行主程式查看結構化輸出
uv run python src/main.py</code></pre>
    </div>

    <div class="card">
        <h2>3. 執行結果（由 GitHub Actions 實際呼叫 LLM 生成）</h2>
        {results_html}
    </div>

    <div class="card">
        <h2>4. AI 使用說明</h2>
        <ul>
            <li><strong>使用的 AI 工具：</strong> Gemini 輔助撰寫程式架構與除錯。</li>
            <li><strong>應用位置：</strong> 協助設計 Pydantic <code>EmailAnalysis</code> 資料模型、Google Gemini 結構化輸出呼叫邏輯，以及 GitHub Actions 自動部署腳本。</li>
            <li><strong>人工修改與驗證：</strong> 補齊獨立可執行的 <code>src/main.py</code> 與 <code>src/generate_page.py</code>，設定 GitHub Repository Secrets 保護 API 金鑰，並實際驗證終端機執行與網頁部署結果無誤。</li>
        </ul>
    </div>
</body>
</html>"""

    os.makedirs("dist", exist_ok=True)
    with open("dist/index.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print("成功產生真實結果網頁：dist/index.html")


if __name__ == "__main__":
    build_website()
