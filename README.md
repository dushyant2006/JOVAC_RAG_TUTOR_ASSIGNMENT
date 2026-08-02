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

### Step 3: Get Groq API Key

1. Go to: **https://console.groq.com/keys**
2. Sign up (email + password, **FREE**, no credit card needed)
3. Click **"Create API Key"**
4. **Copy your API key** (starts with `gsk_`)

### Step 4: Create `.env` File

Run this command (replace `gsk_YOUR_KEY` with your actual key):

```bash
python -c "open('.env', 'w').write('GROQ_API_KEY=gsk_YOUR_KEY')"
```

**Example:**
```bash
python -c "open('.env', 'w').write('GROQ_API_KEY=gsk_abc123xyz789')"
```

### Step 5: Run the Application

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

### Step 6: Open in Browser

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

### `.env` File - API Configuration

**Format:**
```
GROQ_API_KEY=gsk_your_key_here
```

⚠️ **IMPORTANT:**
- **DO NOT** commit this file to GitHub
- Keep it local only
- It's protected by `.gitignore`
- Share `.env.example` instead (template with placeholder)

### `.gitignore` - Git Configuration

Prevents uploading sensitive files:
- `.env` - Your API key
- `__pycache__/` - Python cache
- `*.pyc` - Compiled Python files

---

## API Integration: Groq

### Why Groq?

| Feature | Groq |
|---------|------|
| **Cost** | Free forever |
| **Credit Card** | Not required |
| **Rate Limits** | None! |
| **Speed** | Very fast |
| **Models** | Mixtral, Llama 3, etc. |

### API Configuration

**Endpoint:** `https://api.groq.com/openai/v1/chat/completions`

**Model Used:** `mixtral-8x7b-32768`

**Request Format:**
```python
headers = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json"
}

payload = {
    "model": "mixtral-8x7b-32768",
    "messages": [...],
    "temperature": 0.7,
    "max_tokens": 500
}
```

---

## Retrieval System

### How Document Retrieval Works

1. **Input:** User question + selected topic
2. **Filter:** Get all documents for selected topic
3. **Score:** Count matching keywords in each document
4. **Rank:** Sort by match score (highest first)
5. **Output:** Return top 3 most relevant documents

### Example

**User Query:** "How does photosynthesis work?"

**Query Words:** ["how", "does", "photosynthesis", "work"]

**Scoring:**
- Document 1 (Overview): 2 matches (photosynthesis, work)
- Document 2 (Light Reactions): 2 matches (photosynthesis, how)
- Document 3 (Calvin Cycle): 1 match (photosynthesis)

**Result:** Returns Documents 1, 2, and 3 in order

---

## Prompt Engineering

### Reading Level Adaptation

**Beginner Instruction:**
```
"Explain this for a high school student. 
Use simple language, avoid jargon."
```

**Intermediate Instruction:**
```
"Explain this for an undergraduate. 
Use technical terms but explain them clearly."
```

**Advanced Instruction:**
```
"Explain this for a graduate student. 
Use advanced terminology."
```

### Prompt Structure

```
System: [Level instruction + retrieved documents]
User: [User's question]
```

---

## Troubleshooting

### Error: "GROQ_API_KEY not set"

**Cause:** `.env` file missing or API key not added

**Solution:**
```bash
python -c "open('.env', 'w').write('GROQ_API_KEY=gsk_YOUR_KEY')"
```

### Error: "UnicodeDecodeError"

**Cause:** File encoding issues (Windows PowerShell issue)

**Solution:** Don't use PowerShell `echo` command. Use Python instead:
```bash
python -c "open('.env', 'w').write('GROQ_API_KEY=gsk_YOUR_KEY')"
```

### Error: "No relevant documents found"

**Cause:** Query doesn't match any documents in knowledge base

**Solution:**
- Try different keywords
- Check topic is selected correctly
- Rephrase the question

### Error: "Connection error"

**Cause:** API unreachable or invalid key

**Solution:**
1. Check internet connection
2. Verify API key is correct
3. Visit console.groq.com to confirm key is active

### Port 5000 Already in Use

**Cause:** Another app is using port 5000

**Solution:** Edit `app.py` line at bottom, change:
```python
app.run(debug=True, port=5000)
```
to:
```python
app.run(debug=True, port=5001)
```

Then access: `http://localhost:5001`

---

## Code Walkthrough

### Full RAG Pipeline Example

```python
# User asks question
query = "How does photosynthesis work?"
topic = "photosynthesis"
reading_level = "beginner"

# Step 1: RETRIEVE
documents = retrieve_documents(query, topic, top_k=3)
# Returns: [Overview doc, Light Reactions doc, Calvin Cycle doc]

# Step 2: AUGMENT
context = build_context(documents)
# Creates context string with all 3 documents

prompt = create_prompt(context, reading_level)
# Adds instruction: "Explain for a high school student"

# Step 3: GENERATE
explanation = call_groq(query, prompt)
# Calls Groq API, returns explanation

# Return to user
return {
    "success": True,
    "explanation": explanation,
    "sources": [doc titles]
}
```

---

## Adding More Content

### Add a New Topic

1. **Add to `knowledge_base.json`:**

```json
{
  "your_topic": [
    {
      "id": 1,
      "title": "Topic Overview",
      "content": "Your content here...",
      "level": "beginner"
    },
    {
      "id": 2,
      "title": "Advanced Concepts",
      "content": "More detailed content...",
      "level": "advanced"
    }
  ]
}
```

2. **Update `templates/index.html`** - Add button:

```html
<button class="topic-btn" data-topic="your_topic">
  📖 Your Topic
</button>
```

3. **Update `static/script.js`** - Add suggestions:

```javascript
suggestionsPerTopic = {
  your_topic: [
    'Your suggestion 1',
    'Your suggestion 2'
  ]
}
```

---

## Security Notes

### ✅ DO

- Store API key in `.env` file
- Add `.env` to `.gitignore`
- Share only `.env.example` (template)
- Regenerate key if compromised

### ❌ DON'T

- Hardcode API key in Python files
- Commit `.env` to GitHub
- Share API key in messages/emails
- Upload `.env` anywhere public

---

## Performance

### Response Times

- **Retrieval:** <10ms (keyword matching)
- **API Call:** 1-3 seconds (network latency)
- **Total:** ~2-4 seconds per question

### Optimization Tips

1. **Caching:** Cache API responses for common queries
2. **Vector Search:** Use embeddings instead of keywords (future)
3. **Database:** Store knowledge base in database (future)
4. **Batch Processing:** Process multiple questions together (future)

---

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
```

---

## Learning Objectives

By completing this project, you'll learn:

✅ **RAG Concepts**
- Document retrieval and ranking
- Prompt augmentation with context
- LLM integration

✅ **Web Development**
- Flask backend development
- REST API design
- Frontend-backend communication
- HTML/CSS/JavaScript

✅ **AI/ML Integration**
- API integration
- Prompt engineering
- Reading level adaptation
- Error handling

✅ **Best Practices**
- Environment variable management
- File encoding handling
- Git security (.gitignore)
- Code organization

---

## Future Enhancements

### Phase 1: Improvements
- [ ] Add vector embeddings for better retrieval
- [ ] Implement chat history / memory
- [ ] Add user authentication
- [ ] Store conversations in database
- [ ] Add feedback mechanism

### Phase 2: Scaling
- [ ] Larger knowledge base (Wikipedia, textbooks)
- [ ] Multiple languages support
- [ ] Caching and optimization
- [ ] Batch processing API
- [ ] Mobile app version

### Phase 3: Advanced Features
- [ ] Custom knowledge base upload
- [ ] Fine-tuned models for specific domains
- [ ] Multi-modal (images + text)
- [ ] Real-time collaborative learning
- [ ] Analytics and learning metrics

---

## Assignment Checklist

- [x] Project setup and folder structure
- [x] Flask backend with RAG pipeline
- [x] Web interface (HTML/CSS/JavaScript)
- [x] Knowledge base (3 topics × 3 levels)
- [x] Groq API integration
- [x] Error handling
- [x] Documentation (this README)

---

## Testing

### Test Case 1: Beginner Level

```
Topic: Photosynthesis
Level: Beginner
Query: "How does photosynthesis work?"

Expected: Simple explanation without jargon
```

### Test Case 2: Advanced Level

```
Topic: DNA
Level: Advanced
Query: "Explain DNA replication"

Expected: Technical explanation with mechanisms
```

### Test Case 3: Error Handling

```
Topic: Invalid Topic
Query: "Random question"

Expected: Error message "No relevant documents found"
```

---

## Submission Checklist

When submitting this assignment:

- [ ] All files present (app.py, templates/, static/, data/)
- [ ] `.env.example` included (template, not real key)
- [ ] `.gitignore` configured properly
- [ ] README.md included (this file)
- [ ] Code is well-commented
- [ ] No hardcoded API keys
- [ ] All dependencies in requirements.txt
- [ ] Tested and working (python app.py runs without errors)

---

## Support

### Getting Help

1. **API Issues?** Check Groq docs: https://console.groq.com/docs
2. **Flask Questions?** See Flask tutorial: https://flask.palletsprojects.com
3. **Python Help?** Visit Python docs: https://docs.python.org
4. **Deployment?** Try Heroku, Render, or Railway

---

## Author Notes

**What You Learned:**
- RAG (Retrieval-Augmented Generation) systems
- Building web applications with Flask
- Integrating LLM APIs
- Frontend-backend communication
- Prompt engineering and adaptation
- Error handling and debugging

**Key Takeaways:**
- RAG grounds LLM responses in real data (reduces hallucination)
- Prompt engineering is powerful (can change output dramatically)
- API integration is straightforward (HTTP requests)
- User experience matters (good UI makes apps usable)

---

## License

Educational Project - Use freely for learning purposes

---

## Questions?

If you have questions about:
- **Setup:** Check "Setup Instructions" section
- **Errors:** Check "Troubleshooting" section
- **How it works:** Check "How It Works" and "Code Walkthrough"
- **Adding content:** Check "Adding More Content" section

---

**Happy Learning! 🚀**

Build amazing AI applications with RAG!
