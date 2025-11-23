# GATE Compass - Setup Guide

This guide will help you set up and run the GATE Compass platform locally.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.9 or higher**
- **Node.js 16 or higher** and npm
- **PostgreSQL 13 or higher** (optional for production, SQLite works for development)
- **Git**

## Step 1: Clone the Repository

```bash
cd "Gate Compass"
```

## Step 2: Backend Setup

### 2.1 Create Virtual Environment

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows
```

### 2.2 Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 2.3 Configure Environment Variables

Create a `.env` file in the `backend` directory:

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```env
# OpenAI API Key (required for RAG chatbot)
OPENAI_API_KEY=your-openai-api-key-here

# Database (SQLite for development)
DATABASE_URL=sqlite:///./gate_compass.db

# Optional: PostgreSQL for production
# DATABASE_URL=postgresql://user:password@localhost:5432/gate_compass
```

### 2.4 Initialize Database

```bash
# Create database tables
python -c "from database import Base, engine; Base.metadata.create_all(bind=engine)"
```

## Step 3: Data Processing

### 3.1 Prepare Question Papers

Create sample data or add your own GATE question papers:

```bash
cd ../data
python question_parser.py
```

This will:
- Create sample question data
- Process question papers from `data/raw/question_papers/`
- Generate structured CSV files in `data/processed/`

### 3.2 Add Textbooks (for RAG Chatbot)

Place your GATE CSE textbook PDFs in `data/textbooks/`:

```
data/textbooks/
├── cormen_algorithms.pdf
├── galvin_os.pdf
├── tanenbaum_networks.pdf
└── ... other standard textbooks
```

**Recommended textbooks:**
- Introduction to Algorithms (Cormen, Leiserson, Rivest, Stein)
- Operating System Concepts (Galvin, Silberschatz, Gagne)
- Computer Networks (Tanenbaum)
- Computer Organization and Design (Patterson & Hennessy)
- Database System Concepts (Korth, Silberschatz)

## Step 4: Machine Learning Models

### 4.1 Train Trend Analysis Model

```bash
cd ../ml_models
python trend_analysis.py
```

This will:
- Load processed question data
- Train predictive models
- Generate predictions for 2025
- Create visualizations
- Save trained models

### 4.2 Generate Mock Tests

```bash
python mock_test_generator.py
```

## Step 5: RAG Chatbot Setup

### 5.1 Initialize Vector Database

```bash
cd ../rag_chatbot
python chatbot.py
```

This will:
- Load textbook PDFs
- Create embeddings
- Build vector database (ChromaDB)
- Initialize the QA chain

**Note:** First-time setup may take 10-30 minutes depending on the number and size of textbooks.

### 5.2 Test the Chatbot

```bash
# Interactive mode
python chatbot.py

# Or run as a service
python chatbot_server.py  # (create this for production)
```

## Step 6: Frontend Setup

### 6.1 Install Dependencies

```bash
cd ../frontend
npm install
```

### 6.2 Start Development Server

```bash
npm run dev
```

The frontend will be available at: `http://localhost:3000`

## Step 7: Run the Backend API

Open a new terminal:

```bash
cd backend
source venv/bin/activate  # Activate virtual environment
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

API will be available at: `http://localhost:8000`
API documentation: `http://localhost:8000/docs`

## Step 8: Verify Installation

### 8.1 Check Backend

Visit: `http://localhost:8000/health`

Expected response:
```json
{
  "status": "healthy",
  "service": "GATE Compass API"
}
```

### 8.2 Check Frontend

Visit: `http://localhost:3000`

You should see the GATE Compass dashboard.

## Common Issues and Solutions

### Issue: OpenAI API Key Error

**Solution:** Ensure you've set the `OPENAI_API_KEY` in `backend/.env`

For free/local alternative, use Hugging Face embeddings (modify `rag_chatbot/chatbot.py`)

### Issue: No Question Data Found

**Solution:** Run the question parser:
```bash
cd data
python question_parser.py
```

### Issue: Module Not Found Errors

**Solution:** Ensure all dependencies are installed:
```bash
cd backend
pip install -r requirements.txt

cd ../frontend
npm install
```

### Issue: Database Connection Error

**Solution:** Check your `DATABASE_URL` in `.env`. For development, use SQLite:
```env
DATABASE_URL=sqlite:///./gate_compass.db
```

### Issue: Port Already in Use

**Solution:** Change ports in configuration:
- Backend: Edit `backend/main.py` (default: 8000)
- Frontend: Edit `frontend/vite.config.ts` (default: 3000)

## Project Structure Overview

```
Gate Compass/
├── backend/              # FastAPI backend
│   ├── main.py          # Main application
│   ├── database.py      # Database configuration
│   ├── models/          # Database models
│   └── api/             # API routes (to be added)
├── frontend/            # React frontend
│   ├── src/
│   │   ├── App.tsx
│   │   ├── pages/
│   │   └── components/
├── ml_models/           # ML models
│   ├── trend_analysis.py
│   └── mock_test_generator.py
├── rag_chatbot/         # RAG chatbot
│   └── chatbot.py
└── data/                # Data storage
    ├── raw/
    ├── processed/
    └── textbooks/
```

## Next Steps

1. **Add Your Data**: Place GATE question papers in `data/raw/question_papers/`
2. **Train Models**: Run trend analysis with your complete dataset
3. **Customize**: Modify the UI, add features, or train custom models
4. **Deploy**: Follow deployment guide for production setup

## Development Workflow

### Backend Development

```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload
```

### Frontend Development

```bash
cd frontend
npm run dev
```

### Running Tests

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## API Endpoints (Planned)

- `GET /api/v1/predictions` - Get topic predictions
- `GET /api/v1/mock-tests` - List mock tests
- `POST /api/v1/mock-tests/generate` - Generate new mock test
- `POST /api/v1/chatbot/ask` - Ask a question to the chatbot
- `GET /api/v1/analytics/trends` - Get trend analytics

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [LangChain Documentation](https://python.langchain.com/)
- [Material-UI Documentation](https://mui.com/)

## Support

If you encounter issues:
1. Check this setup guide
2. Review error messages carefully
3. Ensure all prerequisites are installed
4. Verify environment variables are set correctly

## License

MIT License - See LICENSE file for details
