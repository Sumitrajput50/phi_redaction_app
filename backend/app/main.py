from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from presidio_analyzer import AnalyzerEngine
import shutil
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

analyzer = AnalyzerEngine()

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    # Save file temporarily
    file_location = f"temp_{file.filename}"
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Read text file
    with open(file_location, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()

    # Detect PHI entities
    entities = [
        "PERSON",
        "PHONE_NUMBER",
        "EMAIL_ADDRESS",
        "LOCATION",
        "DATE_TIME"
    ]

    results = analyzer.analyze(
        text=text,
        language="en",
        entities=entities
    )

    # Filter low confidence
    results = [r for r in results if r.score > 0.6]

    # Sort by start position
    results = sorted(results, key=lambda x: x.start)

    # Remove overlapping entities
    clean_results = []
    last_end = -1

    for r in results:
        if r.start >= last_end:
            clean_results.append(r)
            last_end = r.end

    # Replace from end (to avoid index shifting)
    anonymized_text = text

    for r in reversed(clean_results):
        anonymized_text = (
            anonymized_text[:r.start]
            + "[REDACTED]"
            + anonymized_text[r.end:]
        )

    # Create Redaction Report
    redaction_report = []
    for r in clean_results:
        redaction_report.append({
            "entity_type": r.entity_type,
            "confidence": round(r.score, 2)
        })

    # Delete temp file
    os.remove(file_location)

    return {
        "original_text": text,
        "anonymized_text": anonymized_text,
        "redaction_report": redaction_report
    }