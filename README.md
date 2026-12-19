# 🎯 ResumeMatch — Resume Match Analyzer

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![License](https://img.shields.io/badge/License-MIT-green)

ResumeMatch is an open-source resume analysis tool that
compares resumes with job descriptions using Natural
Language Processing and text similarity techniques.

It helps job seekers understand how closely their resume
aligns with a specific job opportunity.

## ✨ Features

- Upload PDF, DOCX and TXT resumes
- Paste resume text manually
- Overall resume match percentage
- Keyword coverage analysis
- Text similarity analysis
- Matching and missing keyword identification
- Resume improvement recommendations
- Downloadable analysis report
- Modern dark-themed dashboard
- No external AI API required

## 🛠 Technology Stack

- Python
- Streamlit
- Scikit-learn
- TF-IDF
- Cosine Similarity
- PyPDF
- Python-docx

## 📁 Project Structure

```text
resume-match-analyzer/
├── app.py
├── analyzer.py
├── utils.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
└── .streamlit/
    └── config.toml
```

## 🚀 Installation

Python 3.11 or 3.12 is recommended.

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/resume-match-analyzer.git
cd resume-match-analyzer
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Activate on macOS or Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

Open your browser at:

http://localhost:8501

## 📊 How the Score Is Calculated

The application combines two scoring methods:

| Component | Weight |
|-----------|--------|
| Keyword Coverage | 60% |
| TF-IDF Cosine Similarity | 40% |

Overall Match Score:

```text
Match Score =
(Keyword Coverage × 0.60)
+ (Text Similarity × 0.40)
```

### Score Interpretation

| Score | Interpretation |
|-------|----------------|
| 80–100% | Excellent text match |
| 60–79% | Good text match |
| 40–59% | Moderate text match |
| Below 40% | Low text match |

## 🔒 Privacy

The application does not require external AI APIs
or API keys.

Resume analysis runs within the Python application.
When running locally, resume processing takes place
on your own computer.

When deployed online, uploaded documents are processed
on the hosting server.

The application does not intentionally save uploaded
resumes to permanent storage.

## ⚠️ Limitations

- The score is a heuristic text-matching estimate.
- It is not an official ATS score.
- It does not verify professional qualifications.
- Scanned PDFs require OCR before analysis.
- Keyword analysis is primarily designed for English.
- Hiring decisions should not be based solely on this tool.

## ☁️ Deployment

The application can be deployed using Streamlit
Community Cloud.

1. Publish the repository on GitHub.
2. Sign in to Streamlit Community Cloud.
3. Create a new application.
4. Select your GitHub repository.
5. Set app.py as the entry point.
6. Click Deploy.

## 🔮 Future Enhancements

- Semantic matching using language models
- Multiple job description comparison
- Industry-specific skill dictionaries
- Experience and qualification matching
- PDF analysis reports
- Resume improvement assistant
- Multilingual resume support

## 🤝 Contributing

Contributions, suggestions and bug reports are welcome.

Fork the repository, create a feature branch and
submit a pull request.

## 📜 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Nabil Abdullakutty

Built to help job seekers identify relevant career
opportunities and improve resume alignment.
