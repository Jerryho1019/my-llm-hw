import os
from typing import Literal
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from openai import OpenAI

load_dotenv()


class EmailAnalysis(BaseModel):
    category: Literal["技術支援", "退款申請", "產品諮詢", "其他"] = Field(
        description="信件分類"
    )
    urgency: Literal["高", "中", "低"] = Field(description="緊急程度")
    summary: str = Field(description="信件摘要（30字內）")
    suggested_reply: str = Field(description="建議回覆內容")


def analyze_email(email_content: str) -> EmailAnalysis:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("找不到 OPENAI_API_KEY，請確認已設定 .env 或環境變數！")

    client = OpenAI(api_key=api_key)
    response = client.beta.chat.completions.parse(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "你是一位專業客服 AI 助理，請解析客戶來信並給出分類、緊急程度、摘要與建議回覆。",
            },
            {"role": "user", "content": email_content},
        ],
        response_format=EmailAnalysis,
    )
    return response.choices[0].message.parsed


if __name__ == "__main__":
    sample_email = "你好，我昨天購買了你們的軟體，但今天登入時一直顯示錯誤代碼 500，請儘速幫我處理，謝謝！"
    print("正在呼叫 LLM 分析客服信件...")
    result = analyze_email(sample_email)
    print("\n=== AI 結構化輸出結果 ===")
    print(result.model_dump_json(indent=2))
