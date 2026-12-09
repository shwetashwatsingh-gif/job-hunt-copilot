from dotenv import load_dotenv
from google import genai
from models import ParsedJD

load_dotenv()
client = genai.Client()

jd_text = """
We are hiring a Full Stack Developer at Acme Tech, Bangalore.
You need 2+ years with React, TypeScript and FastAPI.
Docker experience is a plus.
"""

# 1. FREE TEXT — like on Day 1
resp1 = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=f"What does this job need?\n{jd_text}",
)
print("=== FREE TEXT ===")
print(resp1.text)

# 2. STRUCTURED OUTPUT — fill in the ParsedJD form
resp2 = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=f"Extract the job requirements:\n{jd_text}",
    config={
        "response_mime_type": "application/json",
        "response_schema": ParsedJD,
    },
)
jd = resp2.parsed
print("\n=== STRUCTURED ===")
print(jd)
print("\nSkills list:", jd.must_have)
print("Years as a number:", jd.min_years, "| type:", type(jd.min_years))