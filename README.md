# 📚 Interactive Learning Platform - RAG Based Educational AI Tutor

## Project Overview

An interactive web-based learning platform that uses **Retrieval-Augmented Generation (RAG)** to provide AI-powered explanations of scientific concepts. The system retrieves relevant textbook excerpts and uses the Groq LLM API to generate explanations tailored to different reading levels (beginner, intermediate, advanced).

**Key Features:**
- 🎯 Multiple topics: Photosynthesis, DNA, Gravity
- 📖 3 reading levels: Beginner, Intermediate, Advanced
- 🔍 Intelligent document retrieval from knowledge base
- ✨ AI-generated explanations using Groq API
- 📚 Source attribution (shows which textbook excerpts were used)
- 🎨 Modern, responsive web interface

---

## How It Works (RAG Pipeline)

```
User Question
    ↓
[RETRIEVE] Find relevant textbook excerpts from knowledge base
    ↓
[AUGMENT] Build prompt with retrieved context + reading level instructions
    ↓
[GENERATE] Call Groq LLM API to create tailored explanation
    ↓
Display explanation + sources to user
```

---

## Project Structure

```
RAG_TUTOR/
│
├── app.py                          # Flask backend (main application)
├── requirements.txt                # Python dependencies
├── .env.example                    # API key template (safe to share)
├── .env                            # Your API key (DO NOT share)
├── .gitignore                      # Prevents uploading .env
│
├── templates/
│   └── index.html                  # Web interface (HTML)
│
├── static/
│   ├── style.css                   # Styling (CSS)
│   └── script.js                   # Interactivity (JavaScript)
│
└── data/
    └── knowledge_base.json         # Textbook content (JSON)
```

---

## Setup Instructions

### Step 1: Prerequisites

Make sure you have:
- Python 3.8 or higher
- pip (Python package manager)
- Internet connection

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `Flask` - Web framework
- `requests` - HTTP library for API calls
- `python-dotenv` - Environment variable management


### Step 3: Run the Application

```bash
python app.py
```

You should see:
```
✓ Starting Learning Platform
✓ Open http://localhost:5000 in your browser
✓ Press Ctrl+C to stop
 * Running on http://127.0.0.1:5000
```

### Step 4: Open in Browser

Go to: **http://localhost:5000**

---

## How to Use the Platform

### 1. Select a Topic (Left Panel)
Choose from:
- 🌱 **Photosynthesis** - Plant energy conversion
- 🧬 **DNA** - Genetic information storage
- 🌍 **Gravity** - Force and spacetime

### 2. Choose Reading Level (Left Panel)
- **Beginner** - High school level (simple language)
- **Intermediate** - Undergraduate level (technical terms explained)
- **Advanced** - Graduate level (deep theory and mechanisms)

### 3. Ask a Question (Left Panel)
- Type your question in the text area
- Click "Ask Question" button
- OR press `Ctrl+Enter` for quick submit
- OR click on suggested questions

### 4. Get Explanation (Right Panel)
- See AI-generated explanation
- View textbook sources that were used
- Read which level was used

---

## File Descriptions

### `app.py` - Backend Logic

**Main Components:**

1. **load_knowledge_base()** - Loads textbook content from JSON
2. **retrieve_documents()** - Finds relevant excerpts using keyword matching
3. **build_context()** - Formats documents into prompt
4. **create_prompt()** - Builds system prompt with reading level instructions
5. **call_groq()** - Calls Groq LLM API for explanation
6. **explain_concept()** - Full RAG pipeline orchestration
7. **Flask Routes:**
   - `GET /` - Serve home page
   - `POST /api/ask` - Process questions and return explanations
   - `GET /api/topics` - Get available topics

### `templates/index.html` - Web Interface

**Sections:**
- Header with title
- Left panel: Topic selection, reading level, question input, suggestions
- Right panel: Loading state, results display, error messages

### `static/style.css` - Styling

- Responsive design (works on desktop and mobile)
- Modern gradient background
- Smooth animations and transitions
- Professional color scheme (purple/blue theme)

### `static/script.js` - Client-Side Logic

**Functions:**
- `askQuestion()` - Main function to submit questions
- `displayResults()` - Show explanation and sources
- `showError()` - Display error messages
- `updateSuggestions()` - Change suggestions based on topic

### `data/knowledge_base.json` - Textbook Content

**Structure:**
```json
{
  "topic_name": [
    {
      "id": 1,
      "title": "Document Title",
      "content": "Document content...",
      "level": "beginner/intermediate/advanced"
    }
  ]
}
```

**Topics:**
- **photosynthesis**: 3 documents (beginner, intermediate, advanced)
- **dna**: 3 documents (beginner, intermediate, advanced)
- **gravity**: 3 documents (beginner, intermediate, advanced)

### `requirements.txt` - Dependencies

```
Flask==2.3.0
requests==2.31.0
python-dotenv==1.0.0
```
## Technologies Used

| Technology | Purpose | Version |
|-----------|---------|---------|
| **Python** | Backend language | 3.8+ |
| **Flask** | Web framework | 2.3.0 |
| **Groq API** | LLM provider | Latest |
| **HTML5** | Frontend markup | - |
| **CSS3** | Styling | - |
| **JavaScript** | Interactivity | ES6+ |
| **JSON** | Data format | - |

---

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────┐
│                   Web Browser                           │
│              (HTML + CSS + JavaScript)                  │
└────────────────────┬────────────────────────────────────┘
                     │ HTTP Requests
                     ↓
┌─────────────────────────────────────────────────────────┐
│                  Flask Backend (app.py)                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐              │
│  │ Retrieve │→ │ Augment  │→ │ Generate │              │
│  └──────────┘  └──────────┘  └──────────┘              │
└────────────────────┬────────────────────────────────────┘
        ↓                           │
    ┌────────────┐                  │
    │  JSON DB   │                  │
    │(Knowledge  │                  │ API Calls
    │  Base)     │                  │
    └────────────┘                  ↓
                           ┌────────────────┐
                           │ Groq API       │
                           │ (LLM Service)  │
                           └────────────────┘




**Happy Learning! 🚀**

Build amazing AI applications with RAG!
