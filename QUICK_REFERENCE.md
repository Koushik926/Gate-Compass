# GATE Compass - Quick Reference

## Common Commands

### Backend

```bash
# Activate virtual environment
cd backend
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run development server
uvicorn main:app --reload

# Run with custom host/port
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

# Check Python version
python --version

# Install single package
pip install package-name

# Create new migration
alembic revision --autogenerate -m "description"

# Run migrations
alembic upgrade head
```

### Frontend

```bash
# Install dependencies
cd frontend
npm install

# Run development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Run linting
npm run lint

# Install single package
npm install package-name

# Install dev dependency
npm install --save-dev package-name
```

### Data Processing

```bash
# Process question papers
cd data
python question_parser.py

# Generate topic summary
python question_parser.py --summary

# Process specific year
python question_parser.py --year 2024
```

### ML Models

```bash
# Train trend analysis model
cd ml_models
python trend_analysis.py

# Generate mock tests
python mock_test_generator.py

# Create visualizations
python trend_analysis.py --visualize

# Save trained model
python trend_analysis.py --save
```

### RAG Chatbot

```bash
# Initialize chatbot (first time)
cd rag_chatbot
python chatbot.py --init

# Run interactive chat
python chatbot.py

# Force rebuild vector database
python chatbot.py --rebuild

# Test chatbot
python chatbot.py --test
```

### Database

```bash
# Create database (PostgreSQL)
createdb gate_compass

# Drop database
dropdb gate_compass

# Connect to database
psql gate_compass

# Export data
pg_dump gate_compass > backup.sql

# Import data
psql gate_compass < backup.sql
```

### Git

```bash
# Clone repository
git clone <repository-url>

# Create new branch
git checkout -b feature/your-feature-name

# Stage changes
git add .

# Commit changes
git commit -m "feat: description"

# Push changes
git push origin feature/your-feature-name

# Pull latest changes
git pull origin main

# Check status
git status
```

### Docker (Future)

```bash
# Build image
docker build -t gate-compass .

# Run container
docker run -p 8000:8000 gate-compass

# Run with docker-compose
docker-compose up

# Stop containers
docker-compose down

# View logs
docker-compose logs -f
```

## File Locations

### Configuration Files
```
backend/.env                 # Backend environment variables
frontend/.env               # Frontend environment variables
backend/database.py         # Database configuration
```

### Data Files
```
data/raw/question_papers/   # Raw GATE papers (JSON)
data/processed/            # Processed data (CSV/JSON)
data/textbooks/            # Reference textbooks (PDF)
data/mock_tests/           # Generated mock tests
```

### Model Files
```
ml_models/saved_models/trend_predictor.pkl    # Trend model
ml_models/visualizations/                     # Charts/graphs
rag_chatbot/chroma_db/                       # Vector database
```

### Logs
```
logs/backend.log           # Backend logs
logs/ml_training.log       # ML training logs
logs/chatbot.log          # Chatbot logs
```

## API Endpoints

### Health & Status
```
GET  /                     # Root endpoint
GET  /health              # Health check
GET  /docs                # API documentation (Swagger)
GET  /redoc               # API documentation (ReDoc)
```

### Predictions (Planned)
```
GET  /api/v1/predictions                    # Get all predictions
GET  /api/v1/predictions/{year}            # Get predictions for year
GET  /api/v1/predictions/topic/{topic_id}  # Get topic predictions
```

### Mock Tests (Planned)
```
GET  /api/v1/mock-tests                # List all mock tests
GET  /api/v1/mock-tests/{id}          # Get specific mock test
POST /api/v1/mock-tests/generate      # Generate new mock test
GET  /api/v1/mock-tests/{id}/answers  # Get answer key
```

### Chatbot (Planned)
```
POST /api/v1/chatbot/ask              # Ask a question
GET  /api/v1/chatbot/history          # Get chat history
POST /api/v1/chatbot/feedback         # Submit feedback
```

### Analytics (Planned)
```
GET  /api/v1/analytics/trends         # Get trend data
GET  /api/v1/analytics/subjects       # Subject-wise analytics
GET  /api/v1/analytics/topics         # Topic-wise analytics
```

## Environment Variables

### Backend (.env)
```bash
# Database
DATABASE_URL=postgresql://user:pass@localhost:5432/gate_compass

# API Keys
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...

# Redis
REDIS_URL=redis://localhost:6379/0

# Settings
DEBUG=True
LOG_LEVEL=INFO
```

### Frontend (.env)
```bash
# API URL
VITE_API_URL=http://localhost:8000

# Feature Flags
VITE_ENABLE_CHATBOT=true
VITE_ENABLE_ANALYTICS=true
```

## Troubleshooting

### Backend not starting
```bash
# Check if port is in use
lsof -i :8000
kill -9 <PID>

# Check Python version
python --version  # Should be 3.9+

# Reinstall dependencies
pip install --force-reinstall -r requirements.txt
```

### Frontend not starting
```bash
# Clear node modules
rm -rf node_modules
npm install

# Clear cache
npm cache clean --force

# Check Node version
node --version  # Should be 16+
```

### Database connection error
```bash
# Check if PostgreSQL is running
pg_isready

# Start PostgreSQL (macOS)
brew services start postgresql

# Check connection
psql -h localhost -U username -d gate_compass
```

### Vector database issues
```bash
# Delete and rebuild
rm -rf rag_chatbot/chroma_db
python rag_chatbot/chatbot.py --rebuild

# Check disk space
df -h
```

## Testing

### Backend Tests
```bash
cd backend
pytest                          # Run all tests
pytest tests/test_api.py       # Run specific test
pytest -v                      # Verbose output
pytest --cov                   # Coverage report
```

### Frontend Tests
```bash
cd frontend
npm test                       # Run tests
npm test -- --coverage        # With coverage
```

## Performance

### Monitor API Performance
```bash
# Use httpie
http GET http://localhost:8000/api/v1/predictions

# Use curl
curl -X GET http://localhost:8000/api/v1/predictions

# Benchmark
ab -n 100 -c 10 http://localhost:8000/health
```

### Database Optimization
```sql
-- Create indexes
CREATE INDEX idx_questions_year ON questions(year);
CREATE INDEX idx_questions_subject ON questions(subject_id);

-- Analyze queries
EXPLAIN ANALYZE SELECT * FROM questions WHERE year = 2024;
```

## Deployment

### Build for Production
```bash
# Backend
pip install gunicorn
gunicorn main:app --workers 4 --bind 0.0.0.0:8000

# Frontend
npm run build
```

### Environment Check
```bash
# Check all services
./scripts/check_services.sh

# Health check
curl http://localhost:8000/health
curl http://localhost:3000
```

## Useful Aliases

Add to `.bashrc` or `.zshrc`:

```bash
# GATE Compass aliases
alias gc-backend='cd ~/Gate\ Compass/backend && source venv/bin/activate'
alias gc-frontend='cd ~/Gate\ Compass/frontend'
alias gc-start-backend='gc-backend && uvicorn main:app --reload'
alias gc-start-frontend='gc-frontend && npm run dev'
alias gc-data='cd ~/Gate\ Compass/data'
alias gc-ml='cd ~/Gate\ Compass/ml_models'
```

## Quick Links

- **API Docs**: http://localhost:8000/docs
- **Frontend**: http://localhost:3000
- **GitHub**: (your-repo-url)
- **Documentation**: See docs/ folder

---

**Need help?** Check SETUP.md or open an issue on GitHub
