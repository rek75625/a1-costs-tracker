from pydantic import BaseModel, Field

class Movie(BaseModel):
    title: str = Field(description="Title of the movie")
    release_year: int = Field(description="Year the movie was released")
    director: str = Field(description="Director of the movie")
    genres: list[str] = Field(description="List of genres")
    cast: list[str] = Field(description="Main actors in the movie")
    runtime_minutes: int = Field(description="Duration in minutes")
    summary: str = Field(description="Brief plot summary")
