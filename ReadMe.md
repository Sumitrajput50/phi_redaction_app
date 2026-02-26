🛡 PHI Redaction API
A FastAPI-based backend service that detects and anonymizes Protected Health Information (PHI) from medical documents using Microsoft Presidio and spaCy NLP models.

The system supports automatic detection and redaction of sensitive data such as:

    Patient Names
    Phone Numbers
    Email Addresses
    Dates
    Locations
    Medical Record Numbers
    Other identifiable entities

The API is fully containerized using Docker for easy deployment.

🚀 Features

    Automatic PHI detection
    Entity extraction using Presidio
    NLP powered by spaCy (en_core_web_lg)
    Text redaction and anonymization
    REST API built with FastAPI
    Dockerized setup
    Ready for production deployment

🏗 Tech Stack

    Python 3.11
    FastAPI
    Uvicorn
    Microsoft Presidio (Analyzer + Anonymizer)
    spaCy NLP
    Docker & Docker Compose