from presidio_analyzer import AnalyzerEngine, PatternRecognizer, Pattern
from presidio_anonymizer import AnonymizerEngine, OperatorConfig
from app.synthetic import generate_fake

analyzer = AnalyzerEngine()
anonymizer = AnonymizerEngine()

# Custom MRN recognizer
mrn_pattern = Pattern(name="mrn_pattern", regex=r"\bMRN\d{6}\b", score=0.85)

mrn_recognizer = PatternRecognizer(
    supported_entity="MEDICAL_RECORD_NUMBER",
    patterns=[mrn_pattern]
)

analyzer.registry.add_recognizer(mrn_recognizer)

def deidentify_text(text):
    results = analyzer.analyze(text=text, language="en")

    operators = {}

    for r in results:
        fake_value = generate_fake(r.entity_type)
        operators[r.entity_type] = OperatorConfig(
            "replace",
            {"new_value": fake_value}
        )

    anonymized = anonymizer.anonymize(
        text=text,
        analyzer_results=results,
        operators=operators
    )

    report = [
        {
            "entity_type": r.entity_type,
            "start": r.start,
            "end": r.end,
            "score": r.score
        }
        for r in results
    ]

    return anonymized.text, report