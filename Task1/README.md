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

### Run 1 – Fresh Ingestion
- Files indexed: 4
- Files skipped: 0
- Total chunks: 149

### Run 2 – Unchanged Files
- Files indexed: 0
- Files skipped: 4
- Total chunks: 149

### Run 3 – One File Modified
- Files indexed: 1
- Files skipped: 3
- Total chunks: 149

### Additional Verification
- PDF sources: 2
- DOCX sources: 1
- Excel workbook sheets: 2
- Scanned PDF OCR: Successfully extracted text
- Required metadata fields: Present in all 149 chunks
- Unit tests: 4/4 passed (previously reported; verify again before final submission)


## Technologies
Python, FastAPI, PyMuPDF, Tesseract OCR, python-docx, openpyxl, SHA-256, ThreadPoolExecutor.

## Note
This project is developed as a learning assessment demonstrating multi-format document ingestion and incremental indexing.