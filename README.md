# GATE Compass 🎯

An AI-powered predictive analytics and intelligent doubt-solving platform for GATE CSE aspirants.

## Overview

GATE Compass is an intelligent platform designed to revolutionize GATE CSE exam preparation through:
- **Predictive Analytics**: AI-driven analysis of past-year question papers to predict important topics
- **Mock Test Generation**: Automated creation of balanced, realistic mock tests
- **RAG-based Chatbot**: Doubt-solving assistant trained exclusively on standard GATE CSE textbooks

## Problem Statement

GATE CSE aspirants face two major challenges:
1. **Inefficient Study Planning**: Lack of data-driven insights into topic importance and trends
2. **Unreliable Information Sources**: Risk of learning incorrect concepts from unverified online resources

## Solution

### 1. Predictive Analytics Engine
- Analyzes historical GATE CSE question papers
- Identifies topic-wise weightage trends
- Predicts high-probability topics for upcoming exams
- Generates balanced mock tests reflecting actual exam patterns

### 2. RAG-based AI Chatbot
- Trained exclusively on standard GATE CSE textbooks (Cormen, Galvin, Patterson & Hennessy, etc.)
- Provides accurate, contextually relevant answers
- Eliminates risk of AI hallucinations through retrieval-augmented generation
- Available 24/7 as an on-demand academic tutor

## Project Structure

```
Gate Compass/
├── backend/              # FastAPI backend server
│   ├── api/             # API endpoints
│   ├── models/          # Database models
│   ├── services/        # Business logic
│   └── utils/           # Utility functions
├── frontend/            # React frontend
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── pages/       # Page components
│   │   └── services/    # API services
├── ml_models/           # Machine learning models
│   ├── trend_analysis/  # Topic trend prediction
│   ├── test_generator/  # Mock test generation
│   └── training/        # Model training scripts
├── rag_chatbot/         # RAG-based chatbot
│   ├── embeddings/      # Vector embeddings
│   ├── retrieval/       # Document retrieval
│   └── knowledge_base/  # Textbook content
└── data/                # Data storage
    ├── raw/             # Raw question papers
    ├── processed/       # Structured data
    └── textbooks/       # Reference materials
```

## Features

### 📊 Predictive Analytics
- Historical trend analysis across 10+ years of GATE papers
- Subject-wise and topic-wise weightage tracking
- Emerging topic identification
- Difficulty level analysis
- Visual dashboards for trend visualization

### 📝 Mock Test Generation
- Automated test creation based on predicted patterns
- Realistic GATE exam simulation
- Balanced topic distribution
- Adaptive difficulty levels
- Detailed performance analytics

### 🤖 AI Chatbot
- Semantic search across standard textbooks
- Contextual answer generation
- Source attribution for transparency
- Support for follow-up questions
- Multi-topic query handling

## Technology Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: PostgreSQL + Vector DB (ChromaDB/Pinecone)
- **ML Libraries**: scikit-learn, pandas, numpy
- **LLM**: OpenAI GPT / Anthropic Claude / Local LLM

### Frontend
- **Framework**: React with TypeScript
- **UI Library**: Material-UI / Tailwind CSS
- **Charts**: Recharts / Chart.js
- **State Management**: React Context / Redux

### ML & AI
- **NLP**: LangChain, Hugging Face Transformers
- **Embeddings**: OpenAI Embeddings / Sentence Transformers
- **Vector Store**: ChromaDB / Pinecone
- **ML**: scikit-learn, TensorFlow/PyTorch

## Getting Started

### Prerequisites
- Python 3.9+
- Node.js 16+
- Git

### Installation

1. **Clone the repository**
```bash
cd "Gate Compass"
```

2. **Backend Setup**
```bash
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate     # On Windows

# Install dependencies
pip install -r requirements.txt

# Initialize database with sample data
python init_db.py
```

3. **Frontend Setup**
```bash
cd frontend
npm install
```

4. **Environment Variables**
The backend comes with a default `.env` file configured for development with SQLite.
For production, edit `backend/.env` and set:
- `DATABASE_URL` for PostgreSQL
- `OPENAI_API_KEY` for RAG chatbot
- `DEBUG=False`

### Running the Application

**Backend** (Terminal 1):
```bash
cd backend
source venv/bin/activate  # Activate if not already
uvicorn main:app --reload
```
Access at: http://localhost:8000
API Docs: http://localhost:8000/docs

**Frontend** (Terminal 2):
```bash
cd frontend
npm run dev
```
Access at: http://localhost:3000 or http://localhost:5173

### Quick Test
1. Visit http://localhost:8000/docs - Interactive API documentation
2. Visit http://localhost:3000 - Main application
3. Try the dashboard, predictions, and chatbot features
4. All features work with sample data immediately!

## Data Included

### Question Papers (50 questions)
- ✅ GATE 2024: 20 questions
- ✅ GATE 2023: 15 questions
- ✅ GATE 2022: 15 questions
- Location: `data/raw/question_papers/`

### Textbooks (3 chapters, ~7,300 words)
- ✅ Algorithm Analysis & Time Complexity
- ✅ Operating Systems - Deadlocks
- ✅ Database Normalization
- Location: `rag_chatbot/textbooks/`

### Database
- ✅ 11 GATE CSE subjects pre-loaded
- ✅ 80+ topics with subtopics
- Initialized via: `python backend/init_db.py`

### Running the Application

**Backend:**
```bash
cd backend
uvicorn main:app --reload
```

**Frontend:**
```bash
cd frontend
npm start
```

**RAG Chatbot:**
```bash
cd rag_chatbot
python chatbot_server.py
```

## Data Requirements

### Question Papers
- GATE CSE question papers (2010-2024)
- Format: PDF/JSON with subject and topic tags
- Location: `data/raw/question_papers/`

### Textbooks
- Standard GATE CSE reference books in PDF format
- Location: `data/textbooks/`
- Recommended:
  - Introduction to Algorithms (Cormen)
  - Operating System Concepts (Galvin)
  - Computer Organization and Design (Patterson & Hennessy)
  - Database System Concepts (Korth)
  - Computer Networks (Tanenbaum)

## API Documentation

Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs (Interactive API testing)
- **Health Check**: http://localhost:8000/health

### Available Endpoints
- `/api/v1/predictions/` - Topic predictions
- `/api/v1/mock-tests/` - Mock test generation
- `/api/v1/chatbot/ask` - AI chatbot
- `/api/v1/analytics/overview` - Analytics dashboard
- `/api/v1/questions/` - Question bank

See full API documentation at `/docs` endpoint.

## Project Status

### ✅ Completed
- [x] Project structure and architecture
- [x] Backend API (26 endpoints)
- [x] Frontend UI (3 main pages)
- [x] Database schema (11 subjects, 80+ topics)
- [x] Sample data (50 GATE questions)
- [x] Sample textbooks (3 comprehensive chapters)
- [x] Documentation (13+ files)

### 🔄 Ready for Integration
- [ ] ML model training with real data
- [ ] RAG chatbot with vector database
- [ ] User authentication system
- [ ] Production deployment

### 📋 Future Enhancements
- [ ] Mobile app (React Native)
- [ ] Advanced analytics and insights
- [ ] Social features (study groups)
- [ ] Gamification and progress tracking

## Support

For questions or support, please open an issue or contact the development team.

## Acknowledgments

- GATE CSE aspirants community for feedback and requirements
- Open-source AI/ML community for tools and libraries
- Standard textbook authors for foundational knowledge

---

**Built with ❤️ for GATE CSE Aspirants**
