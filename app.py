from ai.resume_reader import ResumeReader
from ai.ollama_client import OllamaClient


def main():
    print("=" * 80)
    print("🤖 AI Job Assistant")
    print("=" * 80)

    reader = ResumeReader("data/resume.pdf")
    resume_text = reader.extract_text()

    print("✅ Resume loaded")

    client = OllamaClient()

    prompt = f"""
You are an expert career coach.

Below is my resume.

{resume_text}

Please provide:

1. A professional summary
2. My top technical skills
3. My strongest achievements
4. Best job roles for me
5. ATS score out of 100
"""

    print("\n🧠 Thinking...\n")

    answer = client.ask("Say Hello To Abhishek")

    print(answer)


if __name__ == "__main__":
    main()