# 🇮🇳 SevaSaathi AI – Intelligent Government Services Assistant

**An AI-powered citizen assistance platform for discovering and understanding Andhra Pradesh government services.**

SevaSaathi AI is an intelligent government services assistant designed to simplify how citizens discover government services, understand eligibility requirements, prepare documents, and access relevant service information.

Using Generative AI, voice interaction, document processing, and a structured government services catalogue, SevaSaathi AI provides an easy-to-use platform that helps citizens navigate government services more conveniently.

---

## 🚀 Project Overview

Accessing government services can sometimes be confusing because citizens may not know:

- Which government service is relevant to their needs.
- Whether they meet the general eligibility requirements.
- Which documents they need to prepare.
- Where to find the relevant service information.
- How to understand official documents and instructions.

SevaSaathi AI aims to address these challenges through an AI-powered citizen assistance platform.

Users can describe their problems in everyday language, explore relevant services, upload PDF documents for explanations, and organize their application-related tasks.

---

## ✨ Key Features

### 1. 🏠 Home Dashboard
- User-friendly dashboard.
- Overview of available platform features.
- Quick navigation to important services.
- Modern and responsive interface.

### 2. 🤖 AI Government Services Assistant
- Ask government-related questions in natural language.
- Gemini-powered AI responses.
- Supports English and Telugu interactions.
- Provides simple explanations of government services.
- Voice input for asking questions.
- Text-to-speech responses.

### 3. 🔍 Find Government Services
- Search for government services.
- Explore available service categories.
- View general eligibility information.
- Understand required documents.
- Access available official portal links.

### 4. ✅ Eligibility Checker
- Select a government service.
- View general eligibility requirements.
- Understand the documents commonly required.
- Get guidance before proceeding with an application.

### 5. 📄 AI Document Assistant
- Upload PDF documents.
- Extract readable text from PDFs.
- Generate AI-powered document explanations.
- View extracted document content.
- Download AI-generated explanations.
- Clear uploaded documents and upload new ones.

### 6. 📋 My Applications
- Add application records.
- View saved application information.
- Update application details.
- Delete application records.
- Track personal application progress.
- View application dashboard statistics.

*Application tracking is maintained locally in the project database; it does not retrieve live government application status.*

### 7. 🧠 Smart Government Service Recommendations
- Describe a problem in natural language.
- AI analyzes the described requirement.
- Recommends relevant services from the available catalogue.
- Explains why a service may be relevant.
- Provides available eligibility and document information.

---

## 🏗️ System Architecture

SevaSaathi AI follows a modular architecture.

```text
                 CITIZEN
                    |
                    v
             STREAMLIT UI
                    |
       +------------+-------------+
       |            |             |
       v            v             v
   AI Assistant  Find Services  Document
       |            |          Assistant
       |            |             |
       v            v             v
   GEMINI AI    SERVICES.JSON   PDF READER
       |            |             |
       +------------+-------------+
                    |
                    v
           APPLICATION DATABASE
                    |
                    v
             SQLITE DATABASE
```

### Main Components

| Component | Responsibility |
|---|---|
| app.py | Main Streamlit application and user interface |
| ai_agent.py | Gemini AI integration and document explanation |
| database.py | Application database operations |
| document_reader.py | PDF text extraction |
| services.json | Government services catalogue |
| .env | API key configuration |
| requirements.txt | Project dependencies |

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Google Gemini API | Generative AI capabilities |
| Google Gen AI SDK | Gemini API integration |
| SQLite | Local application data storage |
| PyMuPDF | PDF text extraction |
| gTTS | Text-to-speech |
| Streamlit Mic Recorder | Voice input |
| Pandas | Data handling |
| Plotly | Data visualization |
| JSON | Government service catalogue |
| Python-dotenv | Environment variable management |

---

## 📁 Project Structure

```text
SevaSaathi-AI/
│
├── app.py
│
├── ai_agent.py
│
├── database.py
│
├── document_reader.py
│
├── services.json
│
├── requirements.txt
│
├── .env
│
├── README.md
│
└── venv/
```

---

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Replace the URL with your actual GitHub repository URL.

### Step 2: Open the Project Folder

```bash
cd SevaSaathi-AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

If needed, install the dependencies manually:

```bash
pip install streamlit python-dotenv pymupdf pandas plotly google-genai streamlit-mic-recorder gTTS
```

### Step 6: Configure Gemini API Key

Create a `.env` file in the project root directory.

Add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key.

**Security:** Never upload your `.env` file or expose your API key on GitHub.

### Step 7: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🔐 Security and Privacy

- Keep API keys in environment variables.
- Do not commit `.env` files to GitHub.
- Use sample or redacted documents for testing.
- Avoid uploading sensitive personal information.
- Application records are stored in the local SQLite database.

---

## 🎯 Real-World Applications

SevaSaathi AI is designed as a citizen-assistance prototype that can help users:

- Discover relevant government services.
- Understand general service requirements.
- Prepare documents before applying.
- Get explanations of government-related PDF documents.
- Organize personal application tasks.
- Interact through text and voice.

The prototype currently uses a locally maintained service catalogue and AI-generated guidance. It is not an official government platform and does not submit applications or access live government records.

---

## 🔮 Future Enhancements

Potential improvements include:

- Integration with verified government service APIs.
- More regional language support.
- OCR for scanned documents.
- Personalized document checklists.
- Government scheme discovery.
- Government notification summarization.
- Nearby government office discovery.
- Secure user authentication.
- Cloud database integration.
- Production deployment with privacy and security controls.

---

## 🌟 Project Highlights

- Generative AI integration.
- Natural language processing.
- Voice-enabled citizen interaction.
- AI-powered document understanding.
- Government service discovery.
- Intelligent service recommendations.
- Database management.
- Modular application architecture.

---

## 👩‍💻 Project Information

**Project Name:** SevaSaathi AI

**Domain:** Artificial Intelligence / Government Services

**Application Type:** AI-powered Citizen Assistance Platform

**Primary Technology:** Python, Streamlit, Google Gemini API

**Project Status:** Working Prototype

---

## ⚠️ Disclaimer

SevaSaathi AI is an independent educational and demonstration prototype. It is not affiliated with, endorsed by, or operated by the Government of Andhra Pradesh or any government department.

Service information and AI-generated explanations are provided for general guidance only. Users should verify current eligibility, document requirements, and application procedures through the relevant official government portals.
## Video
https://github.com/user-attachments/assets/f9f0b633-cb05-4e09-ae33-87c28e164633
## Screenshot
<img width="1920" height="1020" alt="Screenshot 2026-12-08 164742" src="https://github.com/user-attachments/assets/b6d9938a-15a4-46e8-8eac-a4f2ee92df23" />








