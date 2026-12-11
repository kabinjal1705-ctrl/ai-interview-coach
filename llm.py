import os
from dotenv import load_dotenv
from google import genai

# .env file la irukkura API key-a padikkum
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def ask_ai(prompt):
    """Prompt anuppi, AI-oda answer text-ah thirumba tharum."""
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",  # model name maaritha inga maathunga
        contents=prompt,
    )
    return response.text


if __name__ == "__main__":
    print(ask_ai("Python developer role-ku oru interview question kelu."))
