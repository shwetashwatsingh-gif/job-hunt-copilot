RESUME = [
    "Shwetashwat Singh - Full Stack Developer",
    "B.Tech in Computer Science from UPES Dehradun, graduated 2023",
    "AI Powered Full Stack Developer at Groove Innovations, full-time since September 2025",
    "Frontend intern at Groove Innovations from March 2025",
    "Built frontend features using React, TypeScript and Redux",
    "Built backend APIs using Python and FastAPI",
    "Worked with MySQL databases",
    "Built a Chat with PDF app using RAG, deployed on Railway and Vercel",
    "Skills: HTML, CSS, JavaScript, TypeScript, React, Redux",
    "Skills: Python, FastAPI, MySQL, Git",
]


def search_resume(query: str) -> list[str]:
    """Search the candidate's resume for lines related to a skill, tool or topic.

    Args:
        query: A skill or keyword to look for, e.g. "React" or "FastAPI".

    Returns:
        Resume lines that mention the query. Empty list if nothing matches.
    """
    print(f"   🔧 AI called search_resume('{query}')")
    query = query.lower()
    return [line for line in RESUME if query in line.lower()]


if __name__ == "__main__":
    print("React:", search_resume("React"))
    print("FastAPI:", search_resume("FastAPI"))
    print("Docker:", search_resume("Docker"))