from dotenv import load_dotenv
from google import genai

load_dotenv()

client=genai.Client()

resp=client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="do you know sam altman?"
)
print(resp.text)