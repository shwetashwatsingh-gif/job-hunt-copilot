from pydantic import BaseModel, Field


class ParsedJD(BaseModel):
    title: str = Field(description="Job title, e.g. 'Full Stack Developer'")
    company: str | None = Field(default=None, description="Company name if mentioned")
    must_have: list[str] = Field(description="Skills the job clearly requires")
    nice_to_have: list[str] = Field(default=[], description="Skills marked as preferred, good to have, or a plus")
    min_years: int | None = Field(default=None, description="Minimum years of experience required")
    location: str | None = Field(default=None, description="Job location or 'Remote'")

    