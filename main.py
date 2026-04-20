import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def read_logs(file_path):
    with open(file_path, "r") as f:
        return f.readlines()

def filter_important_logs(logs):
    important = []
    for line in logs:
        if "ERROR" in line or "WARNING" in line:
            important.append(line)
    return important

def analyze_logs(log_text):
    prompt = f"""
    You are an IT operations expert.

    Analyze the following logs and provide:
    1. Summary
    2. Root cause
    3. Suggested fix

    Logs:
    {log_text}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

def main():
    logs = read_logs("sample.log")
    important_logs = filter_important_logs(logs)

    log_text = "".join(important_logs)

    result = analyze_logs(log_text)

    print("\n=== AI ANALYSIS ===\n")
    print(result)

if __name__ == "__main__":
    main()
