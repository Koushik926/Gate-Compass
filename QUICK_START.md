# 🚀 GATE Compass - Quick Start Guide

## Prerequisites

- Python 3.9 or higher
- Node.js 16 or higher
- Git
- Terminal/Command Line

## Installation Steps

### 1. Backend Setup (5 minutes)

```bash
# Navigate to backend directory
cd "Gate Compass/backend"

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate     # On Windows

# Install dependencies
pip install -r requirements.txt

# Initialize database
python init_db.py
```

**Expected Output**:
```
Creating database tables...
✓ Tables created successfully
✓ Total Subjects: 11
✓ Total Topics: 80+
✓ Database initialization completed successfully!
```

### 2. Start Backend Server

```bash
# Make sure virtual environment is activated
uvicorn main:app --reload
```

**Expected Output**:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

**Test**: Open http://localhost:8000/docs to see API documentation

### 3. Frontend Setup (3 minutes)

Open a **new terminal** window:

```bash
# Navigate to frontend directory
cd "Gate Compass/frontend"

# Install dependencies
npm install

# Start development server
npm run dev
```

**Expected Output**:
```
VITE v5.0.8  ready in 500 ms
➜  Local:   http://localhost:3000/
```

**Test**: Open http://localhost:3000 to see the application

## 🎯 Quick Navigation

Once both servers are running:

### Backend API Endpoints
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Predictions**: http://localhost:8000/api/v1/predictions/
- **Mock Tests**: http://localhost:8000/api/v1/mock-tests/
- **Chatbot**: http://localhost:8000/api/v1/chatbot/ask
- **Analytics**: http://localhost:8000/api/v1/analytics/overview

### Frontend Pages
- **Dashboard**: http://localhost:3000/
- **Predictions**: http://localhost:3000/predictions
- **Mock Tests**: http://localhost:3000/mock-tests
- **Chatbot**: http://localhost:3000/chatbot
- **Analytics**: http://localhost:3000/analytics

## ✅ Verify Installation

### Test Backend
```bash
curl http://localhost:8000/health
# Expected: {"status": "healthy", "service": "GATE Compass API"}

curl http://localhost:8000/api/v1/predictions/?year=2025
# Expected: JSON with predictions data
```

### Test Frontend
1. Open http://localhost:3000
2. Should see Dashboard with stats cards
3. Click "Predictions" in navigation
4. Should see predictions table
5. Click "Chatbot" 
6. Should see chat interface

## 📊 Sample Data Available

### Backend
- ✅ 11 GATE subjects pre-loaded
- ✅ 80+ topics with subtopics
- ✅ Sample responses for all API endpoints

### Question Papers
- ✅ 50 GATE questions (2022-2024)
- ✅ Location: `/data/raw/question_papers/`

### RAG Textbooks
- ✅ 3 comprehensive chapters
- ✅ Location: `/rag_chatbot/textbooks/`
- ✅ Topics: Time Complexity, Deadlocks, Normalization

## 🔧 Optional: Process Question Data

```bash
# Navigate to data directory
cd "Gate Compass/data"

# Run question parser
python question_parser.py
```

This will:
- Parse all JSON question files
- Generate statistics
- Create processed datasets

## 🐛 Troubleshooting

### Backend Issues

**Problem**: `ModuleNotFoundError: No module named 'fastapi'`
```bash
# Solution: Make sure virtual environment is activated
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

**Problem**: `Port 8000 already in use`
```bash
# Solution: Use different port
uvicorn main:app --reload --port 8001
```

**Problem**: Database errors
```bash
# Solution: Re-initialize database
rm gate_compass.db
python init_db.py
```

### Frontend Issues

**Problem**: `Cannot find module 'react'`
```bash
# Solution: Reinstall dependencies
rm -rf node_modules package-lock.json
npm install
```

**Problem**: `Port 3000 already in use`
```bash
# Solution: Use different port
npm run dev -- --port 3001
```

## 📚 Project Structure

```
Gate Compass/
├── backend/           # FastAPI backend
│   ├── api/          # API route modules (5 files)
│   ├── models/       # Database models
│   ├── init_db.py    # Database setup script
│   └── main.py       # FastAPI application
│
├── frontend/         # React frontend
│   ├── src/
│   │   ├── pages/   # Page components (3 files)
│   │   └── App.tsx  # Main application
│   └── package.json
│
├── data/             # Question papers
│   ├── raw/question_papers/  # 50 GATE questions
│   └── question_parser.py
│
├── rag_chatbot/      # AI Chatbot
│   ├── textbooks/    # Sample textbook content
│   └── chatbot.py
│
├── ml_models/        # ML models
│   ├── trend_analysis.py
│   └── mock_test_generator.py
│
└── Documentation/    # 13+ doc files
```

## 🎓 What You Can Do Now

### 1. Explore API Documentation
- Visit http://localhost:8000/docs
- Try out different endpoints
- See request/response schemas

### 2. Test Predictions Feature
- Go to http://localhost:3000/predictions
- Filter by year and subject
- View topic predictions with confidence scores
- See trending topics

### 3. Try the Chatbot
- Go to http://localhost:3000/chatbot
- Ask sample questions:
  - "Explain time complexity"
  - "What are the conditions for deadlock?"
  - "Explain database normalization"
- See source citations
- Try suggested questions

### 4. View Dashboard
- Go to http://localhost:3000/
- See mock stats and metrics
- Check recent activity
- View AI recommendations

### 5. Check Analytics
- Visit http://localhost:8000/api/v1/analytics/overview
- See subject distribution
- View difficulty analysis
- Check performance benchmarks

## 📖 Next Steps

1. **Customize Settings**
   - Edit `.env` file in backend
   - Configure database URL
   - Add API keys for OpenAI (for production RAG)

2. **Add Real Data**
   - Import actual GATE question papers
   - Add more textbook content
   - Populate with real predictions

3. **Deploy**
   - Backend: Deploy to Heroku/AWS/GCP
   - Frontend: Deploy to Vercel/Netlify
   - Database: Use PostgreSQL for production

4. **Integrate ML Models**
   - Connect trend_analysis.py to predictions API
   - Link mock_test_generator.py to test generation
   - Enable RAG chatbot with ChromaDB

## 📞 Support

- **Documentation**: See `/Documentation/` folder
- **API Reference**: http://localhost:8000/docs
- **Project Summary**: See `PROJECT_SUMMARY.md`
- **Roadmap**: See `ROADMAP.md`

## ⚡ Quick Commands

```bash
# Start backend
cd backend && source venv/bin/activate && uvicorn main:app --reload

# Start frontend
cd frontend && npm run dev

# Initialize database
cd backend && python init_db.py

# Process questions
cd data && python question_parser.py

# Run tests (when implemented)
cd backend && pytest

# Build frontend for production
cd frontend && npm run build
```

---

**Status**: ✅ All systems ready
**Version**: 1.0.0
**Last Updated**: January 2024

Enjoy building with GATE Compass! 🎓📊🤖
