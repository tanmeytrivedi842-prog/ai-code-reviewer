import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")


def review_code(language, code):

    prompt = f"""
You are a senior software engineer.

Analyze the following {language} code and return:

1. Bugs (if any)
2. Performance improvements
3. Security issues
4. Refactored clean code version

Code:
{code}

Return response in structured JSON format.
"""

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an expert code reviewer."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=600,
        temperature=0.3
    )

    return {
        "analysis": response.choices[0].message.content
    }
