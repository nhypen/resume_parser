import os
import re
import json
import pdfplumber
import pandas as pd
from docx import Document


SKILLS = [
    "python", "java", "javascript", "typescript", "html", "css",
    "react", "node.js", "django", "flask", "fastapi",
    "sql", "mysql", "postgresql", "mongodb",
    "git", "github", "docker", "linux",
    "excel", "power bi", "tableau",
    "machine learning", "nlp", "data analysis",
    "aws", "azure", "jira", "scrum"
]


EDUCATION_KEYWORDS = [
    "university", "college", "school", "bachelor", "master",
    "degree", "engineering", "licencjat", "magister",
    "technikum", "studia", "uczelnia"
]


EXPERIENCE_KEYWORDS = [
    "experience", "work experience", "employment",
    "praca", "doświadczenie", "stanowisko",
    "internship", "staż", "company", "firma"
]


def read_pdf(file_path):
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    return text


def read_docx(file_path):
    document = Document(file_path)
    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


def read_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def read_resume(file_path):
    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return read_pdf(file_path)
    elif extension == ".docx":
        return read_docx(file_path)
    elif extension == ".txt":
        return read_txt(file_path)
    else:
        raise ValueError("Unsupported file format. Use PDF, DOCX or TXT.")


def extract_email(text):
    pattern = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
    result = re.findall(pattern, text)

    return result[0] if result else None


def extract_phone(text):
    pattern = r"(\+?\d[\d\s\-()]{7,}\d)"
    result = re.findall(pattern, text)

    if result:
        return result[0].strip()

    return None


def extract_name(text):
    lines = text.strip().split("\n")

    for line in lines[:5]:
        clean_line = line.strip()

        if clean_line and not extract_email(clean_line) and not extract_phone(clean_line):
            words = clean_line.split()

            if 2 <= len(words) <= 4:
                return clean_line

    return None


def extract_skills(text):
    found_skills = []
    lower_text = text.lower()

    for skill in SKILLS:
        if skill.lower() in lower_text:
            found_skills.append(skill)

    return found_skills


def extract_section(text, keywords):
    lines = text.split("\n")
    found_lines = []

    for line in lines:
        lower_line = line.lower()

        for keyword in keywords:
            if keyword.lower() in lower_line:
                found_lines.append(line.strip())
                break

    return found_lines


def parse_resume(file_path):
    text = read_resume(file_path)

    parsed_data = {
        "file_name": os.path.basename(file_path),
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "education": extract_section(text, EDUCATION_KEYWORDS),
        "experience": extract_section(text, EXPERIENCE_KEYWORDS),
        "raw_text_preview": text[:500]
    }

    return parsed_data


def save_to_json(data, output_path):
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def save_to_csv(data, output_path):
    csv_data = data.copy()

    csv_data["skills"] = ", ".join(csv_data["skills"])
    csv_data["education"] = " | ".join(csv_data["education"])
    csv_data["experience"] = " | ".join(csv_data["experience"])

    df = pd.DataFrame([csv_data])
    df.to_csv(output_path, index=False, encoding="utf-8")


def main():
    input_file = input("Podaj ścieżkę do CV, np. resumes/example_cv.pdf: ")

    if not os.path.exists(input_file):
        print("Plik nie istnieje.")
        return

    os.makedirs("output", exist_ok=True)

    try:
        result = parse_resume(input_file)

        print("\n===== WYNIK ANALIZY CV =====")
        print(json.dumps(result, indent=4, ensure_ascii=False))

        save_to_json(result, "output/parsed_resume.json")
        save_to_csv(result, "output/parsed_resume.csv")

        print("\nZapisano wyniki:")
        print("- output/parsed_resume.json")
        print("- output/parsed_resume.csv")

    except Exception as error:
        print(f"Wystąpił błąd: {error}")


if __name__ == "__main__":
    main()