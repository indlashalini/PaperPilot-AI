# 📄 PaperPilot AI — Intelligent Document Assistant

PaperPilot AI is an AI-powered document assistant that helps users understand PDF documents through automatic summarization, key-point extraction, and document-based question answering.

Built using Python, Streamlit, Google's Gemini API, and SQLite.

## ✨ Features

- **PDF Text Extraction:** Extract readable text from uploaded PDF documents.
- **AI Document Summary:** Generate an overview, key points, findings, important terms, and conclusion.
- **Ask Your Document:** Ask questions and receive answers grounded in the uploaded document.
- **Key Point Extraction:** Identify the most important information.
- **Document History:** Save and revisit previously analyzed documents.
- **Document Statistics:** View word, sentence, and character counts.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web interface |
| Google Gemini API | AI-powered analysis |
| PyPDF | PDF text extraction |
| SQLite | Document history |
| python-dotenv | Environment configuration |

## 📁 Project Structure

```text
PaperPilot-AI/
│
├── app.py
├── ai_engine.py
├── document_processor.py
├── database.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── assets/
└── data/
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd PaperPilot-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_actual_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Never publish your actual API key.

### 6. Run the application

```bash
streamlit run app.py
```

## 📄 Supported Documents

- PDF files with selectable text.
- Scanned or image-only PDFs may require OCR and are not currently supported.

## 🔐 Security

- API credentials are stored in `.env`.
- `.env` is excluded from Git.
- The SQLite database is excluded from Git.

## 🚀 Future Enhancements

- Word document support.
- OCR for scanned PDFs.
- Long-document chunking and analysis.
- More advanced document search.
- Multi-document comparison.

## 👩‍💻 Project

**Project Name:** PaperPilot AI  
**Category:** Artificial Intelligence / Document Intelligence  
**Interface:** Streamlit  
**AI Model:** Google Gemini

---

*PaperPilot AI — Making document understanding smarter and simpler.*