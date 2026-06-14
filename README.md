# Resume Parser NLP

## Overview

Resume Parser NLP is a Python application that automatically extracts useful information from resumes (CVs). The program can read PDF, DOCX, and TXT files, analyze their content, and convert unstructured resume data into a structured format.

The extracted information can be exported to JSON and CSV files, making it useful for recruitment systems, HR automation, candidate screening, and data analysis.

---

## Features

* Read resumes from PDF files
* Read resumes from DOCX files
* Read resumes from TXT files
* Extract candidate name
* Extract email address
* Extract phone number
* Detect technical skills
* Detect education-related information
* Detect work experience information
* Export results to JSON
* Export results to CSV
* Basic error handling

---

## Technologies Used

* Python 3
* Regular Expressions (Regex)
* pdfplumber
* python-docx
* pandas
* JSON

---

## Project Structure

```text
resume_parser/
│
├── main.py
├── resumes/
│   └── example_cv.pdf
│
├── output/
│   ├── parsed_resume.json
│   └── parsed_resume.csv
│
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/resume-parser-nlp.git
```

Navigate to the project folder:

```bash
cd resume-parser-nlp
```

Install required packages:

```bash
pip install pdfplumber python-docx pandas
```

---

## Usage

Run the application:

```bash
python main.py
```

Enter the path to a resume file when prompted:

```text
resumes/example_cv.pdf
```

Example output:

```json
{
    "file_name": "example_cv.pdf",
    "name": "John Smith",
    "email": "johnsmith@email.com",
    "phone": "+48 123 456 789",
    "skills": [
        "python",
        "sql",
        "git"
    ]
}
```

---

## Supported File Formats

| Format | Supported |
| ------ | --------- |
| PDF    | Yes       |
| DOCX   | Yes       |
| TXT    | Yes       |

---

## Example Use Cases

### Recruitment

Automatically process large numbers of resumes and extract candidate information.

### HR Automation

Reduce manual resume screening and organize candidate data.

### Data Analysis

Convert unstructured resume content into structured datasets for analytics.

### Portfolio Project

Demonstrates practical usage of:

* Python
* NLP concepts
* Regular Expressions
* File Processing
* Data Export
* Data Analysis

---

## Example Skills Database

The parser currently detects skills such as:

* Python
* Java
* JavaScript
* TypeScript
* HTML
* CSS
* React
* Node.js
* Django
* Flask
* FastAPI
* SQL
* MySQL
* PostgreSQL
* MongoDB
* Git
* GitHub
* Docker
* Linux
* AWS
* Azure
* Power BI
* Tableau
* NLP
* Machine Learning

---

## Learning Objectives

This project was created to practice:

* Text Processing
* Natural Language Processing Basics
* Pattern Matching
* Data Extraction
* File Handling
* Working with External Libraries
* Exporting Data

---

## License

This project is available for educational.

---

## Author
nhypen
