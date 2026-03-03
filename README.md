# Resume Screening System

A Flask-based web application that ranks multiple resumes against a job description using NLP techniques.

## Features
- Upload multiple PDF resumes
- Extract text using pdfplumber
- Compute similarity using TF-IDF and Cosine Similarity
- Rank resumes based on match percentage

## Tech Stack
- Python
- Flask
- Scikit-learn
- PDFPlumber

## How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Run the app:
   python app.py

3. Open browser:
   http://127.0.0.1:5000