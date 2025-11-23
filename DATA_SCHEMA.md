# GATE Compass - Data Schema Documentation

## Overview

This document describes the data models and schemas used in GATE Compass.

## Database Models

### 1. Subject

Stores information about GATE CSE subjects.

```python
{
    "id": Integer (Primary Key),
    "name": String(100),  # e.g., "Data Structures and Algorithms"
    "code": String(20),   # e.g., "DSA"
    "description": Text,
    "created_at": DateTime
}
```

**Standard Subjects:**
- DSA - Data Structures and Algorithms
- DBMS - Database Management Systems
- OS - Operating Systems
- CN - Computer Networks
- CO - Computer Organization and Architecture
- TOC - Theory of Computation
- CD - Compiler Design
- DM - Discrete Mathematics
- DLD - Digital Logic and Design
- PL - Programming and Languages
- GA - General Aptitude

### 2. Topic

Stores topics within each subject.

```python
{
    "id": Integer (Primary Key),
    "subject_id": Integer (Foreign Key → Subject),
    "name": String(200),     # e.g., "Binary Search Trees"
    "subtopic": String(200), # e.g., "AVL Trees"
    "description": Text,
    "created_at": DateTime
}
```

### 3. Question

Stores GATE CSE questions from past years.

```python
{
    "id": Integer (Primary Key),
    "year": Integer,              # 2010-2024
    "question_number": String(20),
    "subject_id": Integer (Foreign Key → Subject),
    "topic_id": Integer (Foreign Key → Topic),
    "question_text": Text,
    "options": JSON,              # {"A": "...", "B": "...", "C": "...", "D": "..."}
    "correct_answer": String(10), # "A", "B", "C", "D", or numeric for NAT
    "explanation": Text,
    "marks": Float,               # 1.0 or 2.0
    "negative_marks": Float,      # 0.33 or 0.66
    "difficulty": Enum,           # easy, medium, hard
    "question_type": String(50),  # MCQ, MSQ, NAT
    "image_url": String(500),
    "reference": Text,            # Textbook reference
    "created_at": DateTime,
    "updated_at": DateTime
}
```

**Question Types:**
- **MCQ**: Multiple Choice Question (single correct answer)
- **MSQ**: Multiple Select Question (multiple correct answers)
- **NAT**: Numerical Answer Type (numeric answer)

### 4. TopicTrend

Stores historical trend analysis for topics.

```python
{
    "id": Integer (Primary Key),
    "topic_id": Integer (Foreign Key → Topic),
    "year": Integer,
    "question_count": Integer,
    "total_marks": Float,
    "weightage_percentage": Float,  # Percentage of total marks
    "avg_difficulty": Float,        # 1.0 (easy) to 3.0 (hard)
    "trend_score": Float,           # ML-predicted importance
    "created_at": DateTime,
    "updated_at": DateTime
}
```

### 5. Prediction

Stores ML predictions for upcoming exams.

```python
{
    "id": Integer (Primary Key),
    "topic_id": Integer (Foreign Key → Topic),
    "target_year": Integer,          # Year being predicted
    "predicted_weightage": Float,    # Predicted percentage
    "confidence_score": Float,       # 0.0 to 1.0
    "predicted_question_count": Integer,
    "historical_avg_weightage": Float,
    "recent_trend": String(50),      # increasing, decreasing, stable
    "model_version": String(50),
    "created_at": DateTime
}
```

### 6. MockTest

Stores generated mock tests.

```python
{
    "id": Integer (Primary Key),
    "title": String(200),
    "description": Text,
    "total_marks": Float,            # 100.0
    "duration_minutes": Integer,     # 180
    "question_distribution": JSON,   # Topic-wise distribution
    "difficulty_distribution": JSON, # Difficulty-wise distribution
    "is_published": Boolean,
    "created_by": String(100),
    "created_at": DateTime,
    "updated_at": DateTime
}
```

**Question Distribution JSON:**
```json
{
    "DSA_Arrays": 5,
    "DSA_Trees": 4,
    "OS_Process Management": 6,
    ...
}
```

### 7. MockTestQuestion

Links questions to mock tests.

```python
{
    "id": Integer (Primary Key),
    "mock_test_id": Integer (Foreign Key → MockTest),
    "question_id": Integer (Foreign Key → Question),
    "question_order": Integer,
    "section": String(50),  # General Aptitude, Technical
    "created_at": DateTime
}
```

### 8. ChatHistory

Stores chatbot conversation history.

```python
{
    "id": Integer (Primary Key),
    "session_id": String(100),
    "user_query": Text,
    "bot_response": Text,
    "retrieved_sources": JSON,  # List of source documents
    "confidence_score": Float,
    "created_at": DateTime
}
```

**Retrieved Sources JSON:**
```json
[
    {
        "source": "Cormen - Introduction to Algorithms",
        "page": 154,
        "content_preview": "Binary search trees...",
        "relevance_score": 0.89
    }
]
```

## File-Based Data Schemas

### Question Paper JSON

Format for raw question papers in `data/raw/question_papers/`:

```json
{
    "year": 2024,
    "exam_date": "2024-02-03",
    "questions": [
        {
            "question_number": "1",
            "subject": "DSA",
            "topic": "Arrays",
            "subtopic": "Array Operations",
            "question_text": "What is the time complexity...",
            "options": {
                "A": "O(1)",
                "B": "O(n)",
                "C": "O(log n)",
                "D": "O(n²)"
            },
            "correct_answer": "A",
            "explanation": "Array access is direct...",
            "marks": 1,
            "negative_marks": 0.33,
            "difficulty": "easy",
            "question_type": "MCQ",
            "reference": "Cormen, Chapter 2"
        }
    ]
}
```

### Topic Summary CSV

Generated in `data/processed/topic_summary.csv`:

```csv
year,subject,topic,question_count,total_marks,common_difficulty,weightage_percentage
2024,DSA,Arrays,5,7,medium,7.0
2024,OS,Process Management,6,10,hard,10.0
```

### Predictions CSV

Generated in `data/processed/predictions_2025.csv`:

```csv
subject,topic,predicted_weightage,confidence_score,historical_avg,predicted_trend
DSA,Trees,8.5,0.87,7.2,increasing
OS,Deadlocks,6.2,0.73,5.8,stable
```

### Mock Test JSON

Generated in `data/mock_tests/`:

```json
{
    "metadata": {
        "title": "GATE CSE 2025 - Mock Test 1",
        "description": "Full-length mock test",
        "total_marks": 100,
        "duration_minutes": 180,
        "total_questions": 65,
        "created_at": "2024-11-23T10:00:00"
    },
    "questions": [
        {
            "test_question_number": 1,
            "subject": "GA",
            "topic": "Verbal Ability",
            "question_text": "...",
            "options": {...},
            "marks": 1
        }
    ],
    "statistics": {
        "subject_distribution": {"GA": 10, "DSA": 12, ...},
        "difficulty_distribution": {"easy": 20, "medium": 32, "hard": 13}
    }
}
```

## Vector Database Schema (ChromaDB)

For RAG chatbot in `rag_chatbot/chroma_db/`:

### Document Chunk

```python
{
    "id": "chunk_001",
    "embedding": [0.123, 0.456, ...],  # Vector embedding
    "metadata": {
        "source": "cormen_algorithms.pdf",
        "page": 154,
        "chapter": "Binary Search Trees",
        "chunk_index": 42,
        "total_chunks": 1250
    },
    "content": "A binary search tree is a data structure..."
}
```

## API Response Schemas

### Prediction Response

```json
{
    "target_year": 2025,
    "predictions": [
        {
            "subject": "DSA",
            "topic": "Trees",
            "predicted_weightage": 8.5,
            "confidence": 0.87,
            "trend": "increasing",
            "predicted_questions": 6
        }
    ],
    "generated_at": "2024-11-23T10:00:00"
}
```

### Chatbot Response

```json
{
    "question": "What is a binary search tree?",
    "answer": "A binary search tree is...",
    "confidence": 0.92,
    "sources": [
        {
            "source_number": 1,
            "content": "Binary search trees...",
            "metadata": {
                "source": "cormen_algorithms.pdf",
                "page": 154
            }
        }
    ]
}
```

### Mock Test Generation Request

```json
{
    "title": "Practice Test 1",
    "use_predictions": true,
    "difficulty_mix": {
        "easy": 0.30,
        "medium": 0.50,
        "hard": 0.20
    },
    "total_questions": 65
}
```

## Data Validation Rules

### Question Validation
- Year: 2010-2024
- Marks: 1.0 or 2.0
- Negative marks: marks / 3
- Options: Must have 4 choices for MCQ
- Correct answer: Must match one of the options

### Topic Trend Validation
- Weightage percentage: 0-100
- Question count: ≥ 0
- Total marks per year: Should sum to ~100

### Prediction Validation
- Confidence score: 0.0-1.0
- Predicted weightage: 0-100
- Sum of all predictions per year: ~100

## Migration Notes

When updating schema:
1. Create migration script in `backend/migrations/`
2. Update models in `backend/models/models.py`
3. Update API schemas
4. Update documentation
5. Test with sample data

## Data Sources

### Required Data
- GATE question papers (2010-2024) - ~1500 questions
- Standard textbooks (PDF format) - 5-10 books
- Topic taxonomy - ~150 topics across 11 subjects

### Optional Data
- Previous year analysis reports
- Expert annotations
- Student performance data (anonymized)

## Data Privacy

- No personal information stored
- Chat history anonymized
- Session IDs hashed
- No tracking cookies
- GDPR compliant

---

**Last Updated**: November 2025
**Version**: 1.0
