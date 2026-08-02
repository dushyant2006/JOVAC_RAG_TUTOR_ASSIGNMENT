from flask import Flask, render_template, request, jsonify
import json
import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv(encoding='utf-8')
app = Flask(__name__)

# Get API key from .env file
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    print("ERROR: GROQ_API_KEY not set in .env file")
    print("Create .env file with: GROQ_API_KEY=your-key-here")
    exit(1)

# Groq API configuration
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "mixtral-8x7b-32768"

# Load knowledge base
def load_knowledge_base():
    """Load textbook content from JSON file"""
    with open('data/knowledge_base.json', 'r') as f:
        return json.load(f)

knowledge_base = load_knowledge_base()

# ============================================================================
# RETRIEVAL: Find relevant documents
# ============================================================================

def retrieve_documents(query, topic, top_k=3):
    """
    Find relevant textbook excerpts.
    Scores documents based on keyword matches.
    """
    
    if topic not in knowledge_base:
        return []
    
    topic_docs = knowledge_base[topic]
    query_words = query.lower().split()
    
    # Score each document
    scored = []
    for doc in topic_docs:
        text = (doc['title'] + ' ' + doc['content']).lower()
        matches = sum(1 for word in query_words if word in text)
        scored.append({**doc, 'score': matches})
    
    # Return top_k documents
    scored.sort(key=lambda x: x['score'], reverse=True)
    return [doc for doc in scored if doc['score'] > 0][:top_k]


# ============================================================================
# BUILD CONTEXT from retrieved documents
# ============================================================================

def build_context(documents):
    """Format documents into context for the prompt"""
    
    parts = []
    for i, doc in enumerate(documents, 1):
        part = f"Source {i}: {doc['title']} ({doc['level']} level)\n{doc['content']}"
        parts.append(part)
    
    return "\n\n".join(parts)


# ============================================================================
# CREATE SYSTEM PROMPT with reading level
# ============================================================================

def create_prompt(context, reading_level):
    """Create prompt based on reading level"""
    
    level_instructions = {
        "beginner": "Explain this for a high school student. Use simple language, avoid jargon.",
        "intermediate": "Explain this for an undergraduate. Use technical terms but explain them.",
        "advanced": "Explain this for a graduate student. Use advanced terminology."
    }
    
    instruction = level_instructions.get(reading_level, level_instructions["intermediate"])
    
    prompt = f"""You are an expert science tutor. {instruction}

Your response should be 2-3 paragraphs. Use only these textbook excerpts:

{context}

Answer the question based on these sources."""
    
    return prompt


# ============================================================================
# CALL GROQ API
# ============================================================================

def call_groq(query, system_prompt):
    """Call Groq API to generate explanation"""
    
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": GROQ_MODEL,
        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": query
            }
        ],
        "temperature": 0.7,
        "max_tokens": 500
    }
    
    try:
        response = requests.post(GROQ_API_URL, json=payload, headers=headers)
        response.raise_for_status()
        
        data = response.json()
        return {
            "success": True,
            "explanation": data['choices'][0]['message']['content']
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


# ============================================================================
# FULL RAG PIPELINE
# ============================================================================

def explain_concept(query, topic, reading_level):
    """Full pipeline: retrieve → augment → generate"""
    
    # Step 1: Retrieve
    documents = retrieve_documents(query, topic)
    
    if not documents:
        return {
            "success": False,
            "error": "No relevant documents found for this query"
        }
    
    # Step 2: Build context
    context = build_context(documents)
    prompt = create_prompt(context, reading_level)
    
    # Step 3: Generate
    result = call_groq(query, prompt)
    
    if result['success']:
        return {
            "success": True,
            "explanation": result['explanation'],
            "sources": [
                {
                    "title": doc['title'],
                    "level": doc['level'],
                    "content": doc['content'][:100] + "..."
                }
                for doc in documents
            ]
        }
    else:
        return {
            "success": False,
            "error": result['error']
        }


# ============================================================================
# WEB ROUTES
# ============================================================================

@app.route('/')
def home():
    """Load the main page"""
    return render_template('index.html')


@app.route('/api/ask', methods=['POST'])
def ask_question():
    """API endpoint to answer questions"""
    
    data = request.json
    query = data.get('query', '')
    topic = data.get('topic', 'photosynthesis')
    reading_level = data.get('reading_level', 'intermediate')
    
    if not query:
        return jsonify({"success": False, "error": "Query is required"})
    
    # Get explanation
    result = explain_concept(query, topic, reading_level)
    
    return jsonify(result)


@app.route('/api/topics', methods=['GET'])
def get_topics():
    """Get available topics"""
    return jsonify({"topics": list(knowledge_base.keys())})


# ============================================================================
# RUN APP
# ============================================================================

if __name__ == '__main__':
    print("✓ Starting Learning Platform")
    print("✓ Open http://localhost:5000 in your browser")
    print("✓ Press Ctrl+C to stop")
    app.run(debug=True, port=5000)