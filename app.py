from flask import Flask, render_template, request
import os
import pdfplumber
from utils.scorer import rank_resumes   # importing upgraded scorer

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if not exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_file():
    files = request.files.getlist("resume")

    if not files or files[0].filename == "":
        return "No files selected"

    job_description = request.form["job_description"]

    resume_texts = []
    resume_names = []

    for file in files:
        file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(file_path)

        text = ""
        try:
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""
        except:
            text = ""

        resume_texts.append(text)
        resume_names.append(file.filename)

    # 🔥 Call upgraded scorer
    results_data, jd_keywords = rank_resumes(resume_texts, job_description)

    results = []

    for i in range(len(resume_names)):
        results.append({
            "name": resume_names[i],
            "score": results_data[i]["score"],
            "missing": results_data[i]["missing_skills"]
        })

    # Sort by highest score
    results.sort(key=lambda x: x["score"], reverse=True)

    # Build output
    output = "<h2>Ranking Results</h2>"
    output += f"<p><strong>Top JD Keywords:</strong> {jd_keywords}</p><hr>"

    for r in results:
        output += f"""
        <p>
        <strong>{r['name']}</strong><br>
        Match Score: {r['score']}%<br>
        Missing Skills: {r['missing']}<br><br>
        </p>
        """

    return output


if __name__ == "__main__":
    app.run(debug=True)