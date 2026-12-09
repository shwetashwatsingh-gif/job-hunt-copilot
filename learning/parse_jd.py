from pathlib import Path

from dotenv import load_dotenv
from google import genai

from models import ParsedJD

load_dotenv()
client = genai.Client()


def parse_jd(text: str) -> ParsedJD:
   
    prompt = f"""You are an expert technical recruiter.
Extract the job requirements from the job description below.

Rules:
- title: copy the job title exactly as written at the top, including words like "Junior" or "Senior".
- must_have: technical skills the job clearly REQUIRES (usually under "Requirements" or "Must-have").
- nice_to_have: skills described as "preferred", "a plus", "good to have", "bonus" or listed under "Nice-to-have".
- Keep every skill in the section where the job description puts it. Never move a nice-to-have skill into must_have.
- ONLY inside the must-have section: if it says "X or Y" (e.g. "FastAPI or Flask"), put X in must_have and Y in nice_to_have.
- In the nice-to-have section, keep both X and Y in nice_to_have.
- Do NOT include soft skills like communication, teamwork or problem solving.
- Use short, standard, singular names in Title Case, for example:
  "React" (not "React.js" or "ReactJS"), "REST API", "Prompt Engineering", "RAG",
  "Vector Database", "Gemini API", "LLM", "PostgreSQL", "SQL".
- min_years: the MINIMUM years required. "0-2 years" or "freshers" means 0. "1-2 years" means 1.
- Only include skills actually written in the job description. Never guess.

Job description:
{text}
"""

    resp = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": ParsedJD,
        },
    )
    return resp.parsed


if __name__ == "__main__":
    jd_files = sorted(Path("learning/jds").glob("*.txt"))
    print(f"Found {len(jd_files)} job descriptions\n")

    for file in jd_files:
        text = file.read_text()
        jd = parse_jd(text)

        print("=" * 60)
        print("File:", file.name)
        print("Title:", jd.title)
        print("Company:", jd.company)
        print("Must have:", jd.must_have)
        print("Nice to have:", jd.nice_to_have)
        print("Min years:", jd.min_years)
        print("Location:", jd.location)
        print()