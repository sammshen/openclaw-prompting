import requests
import uuid
import json
import sys
import os

# Configuration
TOKEN = "1cb6c9df1b4c916cff813d94ff1858d515e525ae0a0e37e6"
BASE_URL = "http://localhost:18789"
MODEL = "my-proxy/MiniMaxAI/MiniMax-M2.5"


def send_query(prompt, session_id):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {TOKEN}",
        "x-openclaw-agent-id": session_id,
    }
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
    }
    response = requests.post(
        f"{BASE_URL}/v1/chat/completions",
        headers=headers,
        json=payload,
    )
    return response


def run_level(level):
    questions_file = os.path.join(os.path.dirname(__file__), f"level{level}_questions.json")
    if not os.path.exists(questions_file):
        print(f"Questions file not found: {questions_file}")
        print("Run questions.py first to generate the question files.")
        sys.exit(1)

    with open(questions_file) as f:
        questions = json.load(f)

    print(f"Sending {len(questions)} Level {level} questions to openclaw...")

    for i, q in enumerate(questions, 1):
        session_id = str(uuid.uuid4())
        print(f"\n[{i}/{len(questions)}] task_id={q['task_id']} session={session_id}")

        try:
            response = send_query(q["prompt"], session_id)
            print(f"  Status: {response.status_code}")
            print(f"  Response: {response.text[:300]}")
        except Exception as e:
            print(f"  Error: {e}")


if __name__ == "__main__":
    level = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    run_level(level)
