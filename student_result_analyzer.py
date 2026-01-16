import os
import PyPDF2
import docx
import pandas as pd

# --------- Function to extract text from PDF ----------
def extract_text_from_pdf(file_path):
    text = ""
    with open(file_path, "rb") as f:
        pdf_reader = PyPDF2.PdfReader(f)
        for page in pdf_reader.pages:
            text += page.extract_text() or ""
    return text.lower()

# --------- Function to extract text from DOCX ----------
def extract_text_from_docx(file_path):
    doc = docx.Document(file_path)
    return " ".join([para.text for para in doc.paragraphs]).lower()

# --------- Resume Shortlisting ----------
def shortlist_resumes(resume_folder, job_keywords):
    results = []

    for file in os.listdir(resume_folder):
        file_path = os.path.join(resume_folder, file)
        if file.endswith(".pdf"):
            text = extract_text_from_pdf(file_path)
        elif file.endswith(".docx"):
            text = extract_text_from_docx(file_path)
        else:
            continue

        # Count matched keywords
        score = sum(1 for kw in job_keywords if kw.lower() in text)
        results.append({"Resume": file, "Score": score})

    # Convert to DataFrame and sort
    df = pd.DataFrame(results)
    df = df.sort_values(by="Score", ascending=False).reset_index(drop=True)
    return df

# --------- MAIN ----------
if __name__ == "__main__":
    # Folder containing resumes (your path)
    resume_folder = r"C:\Users\navya\OneDrive\Documents\navya project\Student_Resume_Shortlist\resumes"

    # Job Description Keywords (customize as needed)
    job_keywords = ["python", "machine learning", "sql", "django", "data analysis"]

    # Shortlist resumes
    result_df = shortlist_resumes(resume_folder, job_keywords)

    # Selection criteria: Score >= 3 means selected
    threshold = 3
    selected = result_df[result_df["Score"] >= threshold]
    rejected = result_df[result_df["Score"] < threshold]

    # Save only selected resumes to CSV
    selected.to_csv("selected_resumes.csv", index=False)

    # Display summary
    print("✅ Shortlisting complete!")
    print("\nAll Results:")
    print(result_df)
    print("\nSummary:")
    print(f"Total resumes processed: {len(result_df)}")
    print(f"Selected resumes (≥ {threshold} keywords): {len(selected)}")
    print(f"Rejected resumes (< {threshold} keywords): {len(rejected)}")

    print("\n✅ Selected resumes saved to 'selected_resumes.csv'")
    print(selected)
