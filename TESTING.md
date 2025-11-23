# Testing Guide

Comprehensive guide for testing GATE Compass application.

## Table of Contents

- [Testing Strategy](#testing-strategy)
- [Backend Testing](#backend-testing)
- [Frontend Testing](#frontend-testing)
- [Integration Testing](#integration-testing)
- [End-to-End Testing](#end-to-end-testing)
- [Performance Testing](#performance-testing)
- [Security Testing](#security-testing)

## Testing Strategy

### Testing Pyramid

```
        /\
       /E2E\        End-to-End Tests (5%)
      /------\
     /Integration\   Integration Tests (15%)
    /------------\
   /   Unit Tests  \  Unit Tests (80%)
  /----------------\
```

### Test Coverage Goals

- **Unit Tests**: 80% code coverage
- **Integration Tests**: All API endpoints
- **E2E Tests**: Critical user flows
- **Performance**: Response time < 200ms for 95% of requests

## Backend Testing

### Setup

**Install testing dependencies**:

```bash
cd backend
pip install pytest pytest-cov pytest-asyncio httpx
```

**Create `pytest.ini`**:

```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --cov=. --cov-report=html --cov-report=term
```

### Unit Tests

**Test Structure**:

```
backend/
├── tests/
│   ├── __init__.py
│   ├── conftest.py           # Shared fixtures
│   ├── test_models.py        # Database models
│   ├── test_predictions.py   # ML predictions
│   ├── test_chatbot.py       # RAG chatbot
│   └── api/
│       ├── test_questions.py
│       ├── test_mock_tests.py
│       └── test_analytics.py
```

**Example: `tests/conftest.py`**:

```python
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from main import app
from database import Base, get_db

# Test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="function")
def db():
    """Create test database"""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def client(db):
    """Test client with database override"""
    def override_get_db():
        try:
            yield db
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()

@pytest.fixture
def sample_question(db):
    """Create sample question for testing"""
    from models import Question
    question = Question(
        question_text="What is 2+2?",
        options=["3", "4", "5", "6"],
        correct_option="4",
        subject="Mathematics",
        topic="Basic Arithmetic",
        difficulty="easy",
        year=2024,
        marks=1
    )
    db.add(question)
    db.commit()
    db.refresh(question)
    return question
```

**Example: `tests/test_models.py`**:

```python
import pytest
from models import Question, Subject, Topic

def test_create_question(db):
    """Test creating a question"""
    question = Question(
        question_text="Test question?",
        options=["A", "B", "C", "D"],
        correct_option="A",
        subject="Test Subject",
        topic="Test Topic",
        difficulty="medium",
        year=2024,
        marks=2
    )
    db.add(question)
    db.commit()
    
    assert question.id is not None
    assert question.subject == "Test Subject"
    assert question.marks == 2

def test_question_validation(db):
    """Test question validation"""
    with pytest.raises(ValueError):
        question = Question(
            question_text="",  # Empty question
            options=["A", "B"],  # Only 2 options
            correct_option="C",  # Invalid option
            subject="Test",
            difficulty="invalid"  # Invalid difficulty
        )
        db.add(question)
        db.commit()
```

**Example: `tests/api/test_questions.py`**:

```python
def test_get_all_questions(client, sample_question):
    """Test GET /api/questions/"""
    response = client.get("/api/questions/")
    assert response.status_code == 200
    data = response.json()
    assert "questions" in data
    assert len(data["questions"]) > 0

def test_get_question_by_id(client, sample_question):
    """Test GET /api/questions/{id}"""
    response = client.get(f"/api/questions/{sample_question.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == sample_question.id
    assert data["question_text"] == sample_question.question_text

def test_get_nonexistent_question(client):
    """Test GET /api/questions/{id} with invalid ID"""
    response = client.get("/api/questions/99999")
    assert response.status_code == 404

def test_filter_questions_by_subject(client, sample_question):
    """Test filtering questions by subject"""
    response = client.get(f"/api/questions/?subject={sample_question.subject}")
    assert response.status_code == 200
    data = response.json()
    for q in data["questions"]:
        assert q["subject"] == sample_question.subject

def test_search_questions(client, sample_question):
    """Test question search"""
    response = client.get("/api/questions/search?q=2+2")
    assert response.status_code == 200
    data = response.json()
    assert len(data["results"]) > 0
```

**Example: `tests/test_predictions.py`**:

```python
import pytest
from ml_models.trend_analysis import TrendAnalyzer

@pytest.fixture
def analyzer():
    return TrendAnalyzer()

def test_predict_topics(analyzer, db, sample_question):
    """Test topic prediction"""
    predictions = analyzer.predict_topics(subject="Mathematics", top_n=5)
    assert len(predictions) <= 5
    assert all("topic" in p for p in predictions)
    assert all("probability" in p for p in predictions)

def test_analyze_trends(analyzer):
    """Test trend analysis"""
    trends = analyzer.analyze_trends(subject="Data Structures")
    assert "increasing" in trends or "stable" in trends or "decreasing" in trends

def test_invalid_subject(analyzer):
    """Test prediction with invalid subject"""
    with pytest.raises(ValueError):
        analyzer.predict_topics(subject="NonexistentSubject")
```

**Example: `tests/test_chatbot.py`**:

```python
import pytest
from rag_chatbot.chatbot import RAGChatbot

@pytest.fixture
def chatbot():
    return RAGChatbot()

@pytest.mark.asyncio
async def test_ask_question(chatbot):
    """Test asking a question to chatbot"""
    response = await chatbot.ask("What is a binary search tree?")
    assert response is not None
    assert len(response["answer"]) > 0
    assert "sources" in response

@pytest.mark.asyncio
async def test_chatbot_with_context(chatbot):
    """Test chatbot with context"""
    response = await chatbot.ask(
        "Explain time complexity",
        context={"subject": "Data Structures"}
    )
    assert "O(" in response["answer"] or "complexity" in response["answer"].lower()

def test_load_documents(chatbot):
    """Test loading textbook documents"""
    docs = chatbot.load_documents()
    assert len(docs) > 0
```

### Running Backend Tests

**Run all tests**:
```bash
pytest
```

**Run specific test file**:
```bash
pytest tests/test_models.py
```

**Run with coverage**:
```bash
pytest --cov=. --cov-report=html
# Open htmlcov/index.html to view coverage report
```

**Run with verbose output**:
```bash
pytest -v -s
```

**Run specific test**:
```bash
pytest tests/test_models.py::test_create_question
```

## Frontend Testing

### Setup

**Install testing dependencies**:

```bash
cd frontend
npm install --save-dev @testing-library/react @testing-library/jest-dom @testing-library/user-event vitest jsdom
```

**Create `vitest.config.ts`**:

```typescript
import { defineConfig } from 'vitest/config'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  test: {
    globals: true,
    environment: 'jsdom',
    setupFiles: './src/setupTests.ts',
    coverage: {
      reporter: ['text', 'html'],
      exclude: ['node_modules/', 'src/setupTests.ts'],
    },
  },
})
```

**Create `src/setupTests.ts`**:

```typescript
import '@testing-library/jest-dom'
```

### Unit Tests

**Test Structure**:

```
frontend/
├── src/
│   ├── components/
│   │   ├── Layout.tsx
│   │   └── Layout.test.tsx
│   ├── pages/
│   │   ├── Dashboard.tsx
│   │   └── Dashboard.test.tsx
│   └── utils/
│       ├── api.ts
│       └── api.test.ts
```

**Example: `src/components/Layout.test.tsx`**:

```typescript
import { render, screen } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import Layout from './Layout'

describe('Layout Component', () => {
  it('renders navigation menu', () => {
    render(
      <BrowserRouter>
        <Layout />
      </BrowserRouter>
    )
    
    expect(screen.getByText('Dashboard')).toBeInTheDocument()
    expect(screen.getByText('Predictions')).toBeInTheDocument()
    expect(screen.getByText('Mock Tests')).toBeInTheDocument()
    expect(screen.getByText('Chatbot')).toBeInTheDocument()
  })

  it('highlights active route', () => {
    render(
      <BrowserRouter>
        <Layout />
      </BrowserRouter>
    )
    
    // Check if current route is highlighted
    const dashboardLink = screen.getByText('Dashboard').closest('div')
    expect(dashboardLink).toHaveClass('active')
  })
})
```

**Example: `src/pages/Dashboard.test.tsx`**:

```typescript
import { render, screen, waitFor } from '@testing-library/react'
import { vi } from 'vitest'
import Dashboard from './Dashboard'

// Mock API calls
vi.mock('../utils/api', () => ({
  fetchDashboardData: vi.fn(() => Promise.resolve({
    totalQuestions: 150,
    accuracy: 75.5,
    testsCompleted: 12
  }))
}))

describe('Dashboard Page', () => {
  it('displays loading state initially', () => {
    render(<Dashboard />)
    expect(screen.getByText(/loading/i)).toBeInTheDocument()
  })

  it('displays dashboard data after loading', async () => {
    render(<Dashboard />)
    
    await waitFor(() => {
      expect(screen.getByText('150')).toBeInTheDocument()
      expect(screen.getByText('75.5%')).toBeInTheDocument()
      expect(screen.getByText('12')).toBeInTheDocument()
    })
  })

  it('displays error message on API failure', async () => {
    const { fetchDashboardData } = await import('../utils/api')
    vi.mocked(fetchDashboardData).mockRejectedValueOnce(new Error('API Error'))
    
    render(<Dashboard />)
    
    await waitFor(() => {
      expect(screen.getByText(/error/i)).toBeInTheDocument()
    })
  })
})
```

**Example: `src/utils/api.test.ts`**:

```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest'
import { fetchQuestions, submitMockTest } from './api'

global.fetch = vi.fn()

describe('API Utilities', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  it('fetches questions successfully', async () => {
    const mockQuestions = [
      { id: 1, question_text: 'Test?', subject: 'Test' }
    ]
    
    vi.mocked(fetch).mockResolvedValueOnce({
      ok: true,
      json: async () => ({ questions: mockQuestions })
    } as Response)

    const result = await fetchQuestions()
    expect(result.questions).toEqual(mockQuestions)
    expect(fetch).toHaveBeenCalledWith(expect.stringContaining('/api/questions/'))
  })

  it('handles API errors', async () => {
    vi.mocked(fetch).mockResolvedValueOnce({
      ok: false,
      status: 500,
      statusText: 'Internal Server Error'
    } as Response)

    await expect(fetchQuestions()).rejects.toThrow()
  })

  it('submits mock test answers', async () => {
    const answers = [{ question_id: 1, selected_option: 'A' }]
    const mockResult = { score: 80, percentage: 80.0 }
    
    vi.mocked(fetch).mockResolvedValueOnce({
      ok: true,
      json: async () => mockResult
    } as Response)

    const result = await submitMockTest('test-123', answers)
    expect(result.score).toBe(80)
  })
})
```

### Running Frontend Tests

**Run all tests**:
```bash
npm test
```

**Run with coverage**:
```bash
npm run test:coverage
```

**Run in watch mode**:
```bash
npm test -- --watch
```

**Run specific test file**:
```bash
npm test src/components/Layout.test.tsx
```

## Integration Testing

Integration tests verify that different parts of the system work together correctly.

**Example: `tests/integration/test_mock_test_flow.py`**:

```python
import pytest
from fastapi.testclient import TestClient

def test_complete_mock_test_flow(client, db):
    """Test complete flow: generate -> submit -> get results"""
    
    # 1. Generate mock test
    generate_response = client.post("/api/mock-tests/generate", json={
        "subjects": ["Data Structures"],
        "num_questions": 10,
        "difficulty": "medium"
    })
    assert generate_response.status_code == 200
    test_data = generate_response.json()
    test_id = test_data["test_id"]
    
    # 2. Submit answers
    answers = [
        {"question_id": q["id"], "selected_option": q["options"][0]}
        for q in test_data["questions"]
    ]
    submit_response = client.post(f"/api/mock-tests/{test_id}/submit", json={
        "answers": answers,
        "time_taken_minutes": 30
    })
    assert submit_response.status_code == 200
    results = submit_response.json()
    assert "score" in results
    assert "percentage" in results
    
    # 3. Get test history
    history_response = client.get("/api/mock-tests/history")
    assert history_response.status_code == 200
    history = history_response.json()
    assert any(test["test_id"] == test_id for test in history["tests"])
```

## End-to-End Testing

E2E tests simulate real user interactions using Playwright.

### Setup

```bash
cd frontend
npm install --save-dev @playwright/test
npx playwright install
```

**Create `playwright.config.ts`**:

```typescript
import { defineConfig } from '@playwright/test'

export default defineConfig({
  testDir: './e2e',
  use: {
    baseURL: 'http://localhost:5173',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
  },
  webServer: {
    command: 'npm run dev',
    port: 5173,
    reuseExistingServer: !process.env.CI,
  },
})
```

**Example: `e2e/mock-test.spec.ts`**:

```typescript
import { test, expect } from '@playwright/test'

test.describe('Mock Test Flow', () => {
  test('user can generate and take mock test', async ({ page }) => {
    // Navigate to mock tests page
    await page.goto('/mock-tests')
    
    // Generate test
    await page.click('text=Generate New Test')
    await page.selectOption('select[name="subject"]', 'Data Structures')
    await page.fill('input[name="num_questions"]', '10')
    await page.click('button[type="submit"]')
    
    // Wait for test to load
    await expect(page.locator('h1')).toContainText('Mock Test')
    
    // Answer questions
    for (let i = 0; i < 10; i++) {
      await page.click(`input[name="question-${i}"]`)
      await page.click('text=Next')
    }
    
    // Submit test
    await page.click('text=Submit Test')
    await page.click('text=Confirm')
    
    // Verify results page
    await expect(page.locator('h1')).toContainText('Results')
    await expect(page.locator('text=/Score:/')).toBeVisible()
  })
})
```

**Run E2E tests**:
```bash
npx playwright test
npx playwright test --headed  # With browser UI
npx playwright test --debug   # Debug mode
```

## Performance Testing

### Backend Performance

**Using Locust** (`tests/performance/locustfile.py`):

```python
from locust import HttpUser, task, between

class GATECompassUser(HttpUser):
    wait_time = between(1, 3)
    
    @task(3)
    def get_questions(self):
        self.client.get("/api/questions/")
    
    @task(2)
    def get_predictions(self):
        self.client.get("/api/predictions/topics")
    
    @task(1)
    def generate_mock_test(self):
        self.client.post("/api/mock-tests/generate", json={
            "subjects": ["Data Structures"],
            "num_questions": 25,
            "difficulty": "medium"
        })
```

**Run performance test**:
```bash
pip install locust
locust -f tests/performance/locustfile.py
# Open http://localhost:8089
```

### Frontend Performance

**Lighthouse CI** (`.github/workflows/lighthouse.yml`):

```yaml
name: Lighthouse CI
on: [push]
jobs:
  lighthouse:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run Lighthouse
        uses: treosh/lighthouse-ci-action@v9
        with:
          urls: |
            http://localhost:5173
          uploadArtifacts: true
```

## Security Testing

### Dependency Scanning

**Backend**:
```bash
pip install safety
safety check
```

**Frontend**:
```bash
npm audit
npm audit fix
```

### SAST (Static Application Security Testing)

**Bandit for Python**:
```bash
pip install bandit
bandit -r backend/
```

**ESLint Security Plugin**:
```bash
npm install --save-dev eslint-plugin-security
```

## Continuous Integration

**GitHub Actions** (`.github/workflows/test.yml`):

```yaml
name: Tests
on: [push, pull_request]

jobs:
  backend-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      - name: Install dependencies
        run: |
          cd backend
          pip install -r requirements.txt
          pip install pytest pytest-cov
      - name: Run tests
        run: |
          cd backend
          pytest --cov=. --cov-report=xml
      - name: Upload coverage
        uses: codecov/codecov-action@v3

  frontend-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: '18'
      - name: Install dependencies
        run: |
          cd frontend
          npm ci
      - name: Run tests
        run: |
          cd frontend
          npm test -- --coverage
      - name: Upload coverage
        uses: codecov/codecov-action@v3
```

## Test Data Management

**Create test fixtures**:

```python
# tests/fixtures/questions.json
[
  {
    "question_text": "What is 2+2?",
    "options": ["3", "4", "5", "6"],
    "correct_option": "4",
    "subject": "Mathematics",
    "difficulty": "easy"
  }
]
```

**Load fixtures in tests**:

```python
import json

@pytest.fixture
def load_question_fixtures(db):
    with open('tests/fixtures/questions.json') as f:
        questions = json.load(f)
    
    for q_data in questions:
        question = Question(**q_data)
        db.add(question)
    db.commit()
```

## Best Practices

1. **Follow AAA Pattern**: Arrange, Act, Assert
2. **One assertion per test** (when possible)
3. **Use descriptive test names**: `test_user_can_submit_mock_test_and_see_results`
4. **Mock external dependencies**: APIs, databases, file system
5. **Test edge cases**: Empty inputs, large inputs, invalid data
6. **Keep tests independent**: Each test should run in isolation
7. **Use fixtures for setup**: Avoid code duplication
8. **Clean up after tests**: Delete test data, close connections
9. **Run tests before commit**: Use pre-commit hooks
10. **Maintain test coverage**: Aim for 80%+ coverage

## Troubleshooting

**Tests fail with database errors**:
```bash
# Reset test database
rm test.db
pytest
```

**Frontend tests timeout**:
```typescript
// Increase timeout in test
it('slow test', async () => {
  // ...
}, 10000) // 10 second timeout
```

**E2E tests fail**:
```bash
# Update browser
npx playwright install

# Run with UI for debugging
npx playwright test --headed --debug
```

---

**Last Updated**: January 2024
