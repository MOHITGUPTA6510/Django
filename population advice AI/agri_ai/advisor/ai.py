import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"

HEADERS = {
    "Authorization": "Bearer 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",
    "Content-Type": "application/json"
}

def query_ai(prompt):
    data = {
        "model": "openai/gpt-3.5-turbo",
        "messages": [
            {
                "role": "system",
                "content": "You are an expert of rular population . Answer in simple english with practical advice.Give answere with some points and more details."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    try:
        response = requests.post(API_URL, headers=HEADERS, json=data)

        print("STATUS:", response.status_code)
        print("RAW:", response.text)

        result = response.json()

        return result['choices'][0]['message']['content']

    except Exception as e:
        return f"Error: {str(e)}"