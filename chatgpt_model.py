from openai import OpenAI
import os

def chatgpt_response(prompt: str) -> str:
    try:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            return "❌ OPENAI_API_KEY not found"

        client = OpenAI(api_key=api_key)

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        print("-----------------------------",response)
        return response.choices[0].message.content

    except Exception as e:
        return f"❌ ChatGPT Error: {e}"
