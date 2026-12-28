import json
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from schemas import ExtractedIntel

load_dotenv()
client = genai.Client()

def extract_intel(text:str, source_file:str) -> ExtractedIntel:
    if not text.strip():
        raise ValueError("Input text cannot be empty")
    else:
        response =  client.models.generate_content(
            model = "gemini-3.5-flash-lite",
            contents = f"Extract entities, atomic facts, optional ISO dates, and confidence scores (0.0 to 1.0) from {text} and use {source_file} as source_file",
            config = types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=ExtractedIntel,
                temperature=0.0,  # more deterministic extraction
            )
        )
    
    if not response.text:
        raise ValueError("Gemini returned an empty response")
    else:
        return ExtractedIntel.model_validate_json(response.text)
    
if __name__ == "__main__":
    source_file = Path("docs/postgres_indexing.md")
    text =  source_file.read_text(encoding="utf-8")

    intel =  extract_intel(text, source_file.name)

    index_path = Path("extract_op.json")
    
    if index_path.exists():
        data = json.loads(index_path.read_text(encoding="utf-8"))

    else:
        index_path.write_text(
            intel.model_dump_json(indent=2)
        )
