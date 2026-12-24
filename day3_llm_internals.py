import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key from .env
load_dotenv()
client = genai.Client()

def check_token_count(text: str):
    """Counts how many tokens Gemini breaks your text into."""
    response = client.models.count_tokens(
        model="gemini-3.5-flash-lite",
        contents=text,
    )
    print(f"Text: '{text}'")
    print(f"-> Total Tokens: {response.total_tokens}\n")

def test_creativity(prompt: str, temp: float, top_p: float):
    """Shows how Temperature and Top-P change the AI's word choices."""
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=temp,
            top_p=top_p,
            max_output_tokens=50,
        ),
    )
    print(f"[Temperature={temp}, Top-P={top_p}]")
    print(f"-> AI Output: {response.text.strip()}\n")

if __name__ == "__main__":
    print("=== LAB 1: HOW GEMINI COUNTS TOKENS ===")
    check_token_count("Hello")
    check_token_count("Strawberry")
    check_token_count("def add_numbers(a: int, b: int) -> int: return a + b")

    print("=== LAB 2: TEMPERATURE & TOP-P IN ACTION ===")
    my_prompt = "Finish this sentence in one short line: In the future, AI engineers will"
    test_creativity(my_prompt, temp=0.0, top_p=0.95)
    test_creativity(my_prompt, temp=1.3, top_p=0.95)
