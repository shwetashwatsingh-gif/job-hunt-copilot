from models import ParsedJD

# Test 1: a complete JD
jd = ParsedJD(
    title="Full Stack Developer",
    company="Acme Tech",
    must_have=["React", "TypeScript", "FastAPI"],
    nice_to_have=["Docker"],
    min_years=2,
    location="Bangalore",
)
print("Test 1 ✅")
print(jd.model_dump())

# Test 2: only the required fields
jd2 = ParsedJD(title="Python Developer", must_have=["Python", "SQL"])
print("\nTest 2 ✅")
print(jd2.model_dump())

# Test 3: bad data — this SHOULD fail
print("\nTest 3 (should fail):")
bad = ParsedJD(title="Dev", must_have="React", min_years="two")