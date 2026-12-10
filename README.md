# ATLAS AI — Intelligent Knowledge Assistant

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Version](https://img.shields.io/badge/Version-0.1.0-green)

## Overview

ATLAS AI is an evolving AI engineering project designed to become an intelligent knowledge assistant capable of processing documents, retrieving relevant information and generating contextual answers.

The project is being developed incrementally, starting with Python fundamentals and progressing toward machine learning, natural language processing, large language models and production AI systems.

## Current Version — v0.2.0

### Features

- Interactive text input
- UTF-8 text document ingestion
- Modular text processing architecture
- Text normalization
- Punctuation-aware tokenization
- Word and character counting
- Unique word extraction
- Word frequency analysis
- File exception handling
- Automated unit testing with pytest

### Technology Stack

- Python 3.12
- Git and GitHub
- Visual Studio Code

## Getting Started

### Create a virtual environment

```powershell
py -3.12 -m venv .venv
```

### Activate the environment on Windows

```powershell
.\.venv\Scripts\Activate.ps1
```
### Testing

Install development dependencies:

```powershell
python -m pip install -r requirements-dev.txt
```

Run the automated test suite:

```powershell
python -m pytest -v
```

The current test suite contains 8 unit tests
covering the text processing functions.

### Run the application

```powershell
python main.py
```

No external Python dependencies are required for the current version.

## Project Structure

```text
atlas-ai/
├── main.py
├── README.md
└── .gitignore
```

## Development Roadmap

- [x] Development environment setup
- [x] Text processing engine
- [x] Basic text statistics
- [x] Unique word extraction
- [x] Document ingestion
- [x] Automated testing
- [ ] Database integration
- [ ] Machine learning classification
- [ ] Embeddings and semantic search
- [ ] Retrieval-Augmented Generation (RAG)
- [ ] API development
- [ ] Application deployment

## Engineering Objectives

This project explores practical AI engineering through incremental development, version control, testing, documentation and system design.