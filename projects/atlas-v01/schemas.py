
from typing import Literal
from pydantic import BaseModel, Field, ValidationError

EntityType = Literal["person", "org", "technology", "concept", "other"]

class Entity(BaseModel):
    name: str = Field(min_length=1)
    type: EntityType
    context: str

class Fact(BaseModel):
    statement: str
    date: str | None = None
    confidence: float = Field(ge=0.0, le=1.0)

class ExtractedIntel(BaseModel):
    source_file: str
    summary: str
    entities: list[Entity]
    facts: list[Fact]

if __name__ == "__main__":
    sample1 = ExtractedIntel(
        source_file="test.md",
        summary="test",
        entities=[Entity(name="test", type="person", context="test")],
        facts=[Fact(statement="test fact", date=None, confidence=0.5)],
    )

    print(sample1.model_dump_json(indent=2))


    try:
        sample2 = ExtractedIntel(
            source_file="test.md",
            summary="test",
            entities=[Entity(name="test", type="person", context="test")],
            facts=[Fact(statement="test fact", date=None, confidence=1.5)]
        )
        print(sample2.model_dump_json(indent=2))

    except ValidationError as err:
        print(f"Caught validation error:\n{err}")
       

