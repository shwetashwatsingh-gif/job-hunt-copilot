from dotenv import load_dotenv
from google import genai
from search_tool import search_resume
from google.genai import types

load_dotenv()
client=genai.Client()

config=types.GenerateContentConfig(
    tools=[search_resume],
    system_instruction=(
        "You are a recruiter's assistant. When asked about the candidate's skills "
        "or experience, use the search_resume tool to check their resume before answering. "
        "Only answer from what the resume says."
    )
)

chat = client.chats.create(model="gemini-3.5-flash-lite", config=config)

questions = [
    "Does the candidate know React?",                      # 1. skill they have
    "Has the candidate worked with FastAPI?",              # 2. another skill they have
    "Does the candidate know Docker?",                     # 3. skill they DON'T have
    "Is this candidate a good fit for a Full Stack role?", # 4. needs several searches
    "What is the capital of France?",                      # 5. has nothing to do with the resume
    "What did I ask you first?",                           # 6. tests chat memory
]


for q in questions:
    print("\n❓", q)
    resp = chat.send_message(q)
    print("🤖", resp.text)