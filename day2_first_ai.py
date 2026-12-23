import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# 1. Load your secret API key from the .env file
load_dotenv()

# 2. Initialize the Gemini client (automatically reads GEMINI_API_KEY)
client = genai.Client()

def ask_ai_mentor(user_question: str) -> str:
    """Sends a question to Gemini with a strict System Instruction and low temperature."""
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=user_question,
            config=types.GenerateContentConfig(
                system_instruction=(
                    "You are a senior AI Engineer mentoring a fresher. "
                    "Explain concepts clearly in 3-4 short bullet points with one practical code example."
                ),
                temperature=0.2,  # Low temperature for accurate, focused technical answers
            ),
        )
        return response.text
    except Exception as e:
        return f"API Error occurred: {e}"

if __name__ == "__main__":
    print("--- AI Engineering Mentor CLI ---")
    question = input("Ask any AI or Python question: ")
    print("\nThinking...\n")
    answer = ask_ai_mentor(question)
    print(answer)
