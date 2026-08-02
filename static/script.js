
// STATE MANAGEMENT
let state = {
    selectedTopic: 'photosynthesis',
    selectedLevel: 'intermediate',
    currentQuery: ''
};

// DOM ELEMENTS
const topicButtons = document.querySelectorAll('.topic-btn');
const levelButtons = document.querySelectorAll('.level-btn');
const queryInput = document.getElementById('queryInput');
const askBtn = document.getElementById('askBtn');
const loading = document.getElementById('loading');
const results = document.getElementById('results');
const noResults = document.getElementById('noResults');
const errorDiv = document.getElementById('error');
const suggestionsList = document.getElementById('suggestionsList');


// EVENT LISTENERS
// Topic selection
topicButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        topicButtons.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        state.selectedTopic = btn.dataset.topic;
        updateSuggestions();
    });
});

// Level selection
levelButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        levelButtons.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        state.selectedLevel = btn.dataset.level;
    });
});

// Ask button
askBtn.addEventListener('click', askQuestion);

// Enter key in textarea
queryInput.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') {
        askQuestion();
    }
});

// Suggestion links
document.addEventListener('click', (e) => {
    if (e.target.classList.contains('suggestion-link')) {
        e.preventDefault();
        queryInput.value = e.target.textContent;
        askQuestion();
    }
});

// SUGGESTION MESSAGES


const suggestionsPerTopic = {
    photosynthesis: [
        'How does photosynthesis work?',
        'What is the light reaction?',
        'Explain the Calvin cycle'
    ],
    dna: [
        'What is DNA?',
        'Explain base pairing',
        'How does DNA replicate?'
    ],
    gravity: [
        'What is gravity?',
        "Explain Newton's law",
        'What is general relativity?'
    ]
};

function updateSuggestions() {
    const suggestions = suggestionsPerTopic[state.selectedTopic] || [];
    suggestionsList.innerHTML = suggestions
        .map(s => `<li><a href="#" class="suggestion-link">${s}</a></li>`)
        .join('');
}


// MAIN FUNCTION: Ask Question
async function askQuestion() {
    const query = queryInput.value.trim();
    
    if (!query) {
        showError('Please enter a question');
        return;
    }
    
    state.currentQuery = query;
    
    // Show loading state
    noResults.style.display = 'none';
    results.style.display = 'none';
    errorDiv.style.display = 'none';
    loading.style.display = 'flex';
    askBtn.disabled = true;
    
    try {
        // Call backend API
        const response = await fetch('/api/ask', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                query: query,
                topic: state.selectedTopic,
                reading_level: state.selectedLevel
            })
        });
        
        const data = await response.json();
        
        // Hide loading
        loading.style.display = 'none';
        askBtn.disabled = false;
        
        if (data.success) {
            displayResults(data);
        } else {
            showError(data.error || 'An error occurred');
        }
    } catch (error) {
        loading.style.display = 'none';
        askBtn.disabled = false;
        showError('Connection error: ' + error.message);
    }
}



function displayResults(data) {
    noResults.style.display = 'none';
    results.style.display = 'block';
    errorDiv.style.display = 'none';
    
    // Display explanation
    const explanationDiv = document.getElementById('explanation');
    explanationDiv.textContent = data.explanation;
    
    // Display sources
    const sourcesDiv = document.getElementById('sources');
    sourcesDiv.innerHTML = data.sources.map(source => `
        <div class="source-item">
            <div class="source-title">${source.title}</div>
            <span class="source-level">${source.level}</span>
            <div class="source-content">${source.content}</div>
        </div>
    `).join('');
}



function showError(message) {
    noResults.style.display = 'none';
    results.style.display = 'none';
    loading.style.display = 'none';
    
    errorDiv.textContent = '❌ Error: ' + message;
    errorDiv.style.display = 'block';
    askBtn.disabled = false;
}



document.addEventListener('DOMContentLoaded', () => {
    updateSuggestions();
});