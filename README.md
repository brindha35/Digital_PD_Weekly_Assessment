# Task 1 – Multi-Format Document Ingestion Pipeline

## Overview
This project implements a multi-format document ingestion pipeline for processing enterprise documents.

## Supported Formats
- PDF documents
- Scanned PDF documents using OCR
- DOCX documents
- Excel workbooks (XLSX)

## Project Features
- Multi-format document loading
- PDF text extraction using PyMuPDF
- OCR extraction using Tesseract
- DOCX processing using python-docx
- Excel processing using openpyxl
- Text chunking with overlap
- SHA-256 file hashing
- Incremental ingestion to skip unchanged files
- Metadata generation
- Background ingestion using ThreadPoolExecutor
- FastAPI endpoints for ingestion and status tracking
- Unit testing

## Project Structure
```text
Task1/
├── data/
│   ├── pdfs/
│   ├── docx/
│   └── excel/
├── app/
├── output/
├── tests/
├── requirements.txt
└── README.md
```

## Installation

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run Ingestion

```powershell
python -m app.ingestion
```

## Run Tests

```powershell
python -m unittest discover -s tests -v
```

## Latest Test Results
- Total files indexed in the latest run: 2
- Files skipped: 3
- Total chunks: 217
- Unit tests passed: 4/4

## Technologies
Python, FastAPI, PyMuPDF, Tesseract OCR, python-docx, openpyxl, SHA-256, ThreadPoolExecutor.

## Note
This project is developed as a learning assessment demonstrating multi-format document ingestion and incremental indexing.