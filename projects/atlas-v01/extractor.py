from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from schemas import ExtractedIntel
from google.genai.errors import APIError
import time

load_dotenv()
client = genai.Client()

def extract_intel(text:str, source_file:str) -> ExtractedIntel:
    if not text.strip():
        raise ValueError("Input text cannot be empty")
   
    retryable_codes = {429, 500, 503, 504}

    for attempt in range(3):
        try:
            response =  client.models.generate_content(
                model = "gemini-3.5-flash-lite",
                contents = f"Extract entities, atomic facts, optional ISO dates, and confidence scores (0.0 to 1.0) from {text} and use {source_file} as source_file",
                config = types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=ExtractedIntel,
                    temperature=0.0,  # more deterministic extraction
                )
            )
            break
        except APIError as err:
            if err.code not in retryable_codes or attempt == 2:
                raise
            time.sleep(2 ** attempt)    

    if not response.text:
        raise ValueError("Gemini returned an empty response")

    return ExtractedIntel.model_validate_json(response.text)
    

    
if __name__ == "__main__":
    # source_file = Path("docs/postgres_indexing.md")
    # text =  source_file.read_text(encoding="utf-8")   

    

    succeeded = []
    failures = []

    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    for source_file in sorted(Path("docs").glob("*.md")):
        print(source_file.name)
        index_path = output_dir / f"{source_file.stem}.json"

        try:

            if index_path.exists():
                intel = ExtractedIntel.model_validate_json(index_path.read_text(encoding="utf-8"))

            else:
                text = source_file.read_text(encoding="utf-8")
                intel = extract_intel(text, source_file.name)

                index_path.write_text(
                    intel.model_dump_json(indent=2), encoding="utf-8"
                )

            print(intel)

            succeeded.append(source_file.name)

        except Exception as err:

            failures.append((source_file.name, str(err)))



    print("Succeeded: ", len(succeeded))
    print("Failures: ", len(failures))
    print("Succeeded List: ", succeeded)
    print("Failures List: ", failures)
       