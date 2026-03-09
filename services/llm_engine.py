import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def analyze_with_llm(code: str):

    prompt = f"""
Review the following code and provide a professional code review.

Respond strictly in the following format:

Overview:
(2 concise sentences describing what the code does)

Key Issues:
- Issue 1
- Issue 2
- Issue 3

Recommendations:
- Suggestion 1
- Suggestion 2
- Suggestion 3

Code to Review:
{code}
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            max_tokens=300
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"LLM analysis failed: {str(e)}"