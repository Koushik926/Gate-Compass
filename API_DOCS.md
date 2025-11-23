# API Documentation

Complete reference for GATE Compass REST API.

**Base URL**: `http://localhost:8000/api` (development)

**Production URL**: `https://your-domain.com/api`

## Table of Contents

- [Authentication](#authentication)
- [Error Handling](#error-handling)
- [Predictions API](#predictions-api)
- [Mock Tests API](#mock-tests-api)
- [Chatbot API](#chatbot-api)
- [Analytics API](#analytics-api)
- [Questions API](#questions-api)
- [Rate Limiting](#rate-limiting)

## Authentication

Currently, the API does not require authentication. Future versions will implement JWT-based authentication.

**Planned**: 
```http
Authorization: Bearer <token>
```

## Error Handling

All errors follow this format:

```json
{
  "detail": "Error message here"
}
```

### HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 201 | Created |
| 400 | Bad Request - Invalid input |
| 404 | Not Found - Resource doesn't exist |
| 422 | Validation Error - Request body validation failed |
| 500 | Internal Server Error |

### Validation Error Format

```json
{
  "detail": [
    {
      "loc": ["body", "field_name"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

## Predictions API

### Get Predicted Topics

Predict which topics are likely to appear in the next GATE exam.

**Endpoint**: `GET /predictions/topics`

**Parameters**:

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| subject | string | No | all | Filter by subject (e.g., "Data Structures") |
| top_n | integer | No | 10 | Number of top topics to return |

**Example Request**:
```http
GET /api/predictions/topics?subject=Data Structures&top_n=5
```

**Example Response**:
```json
{
  "predicted_topics": [
    {
      "topic": "Binary Search Trees",
      "subject": "Data Structures",
      "probability": 0.85,
      "trend": "increasing",
      "last_appeared": 2023,
      "frequency": {
        "2022": 3,
        "2023": 4,
        "2024": 5
      }
    }
  ],
  "analysis_date": "2024-01-15T10:30:00Z",
  "total_questions_analyzed": 150
}
```

### Get Subject Predictions

Get predictions for all subjects.

**Endpoint**: `GET /predictions/subjects`

**Example Request**:
```http
GET /api/predictions/subjects
```

**Example Response**:
```json
{
  "subjects": [
    {
      "subject": "Data Structures",
      "total_questions": 45,
      "average_marks": 2.5,
      "trend": "stable",
      "recommended_study_hours": 40
    },
    {
      "subject": "Algorithms",
      "total_questions": 38,
      "average_marks": 2.3,
      "trend": "increasing",
      "recommended_study_hours": 35
    }
  ]
}
```

### Get Difficulty Distribution

Analyze difficulty distribution across topics.

**Endpoint**: `GET /predictions/difficulty`

**Parameters**:

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| subject | string | No | Filter by subject |

**Example Request**:
```http
GET /api/predictions/difficulty?subject=Algorithms
```

**Example Response**:
```json
{
  "distribution": {
    "easy": 25,
    "medium": 45,
    "hard": 30
  },
  "by_topic": [
    {
      "topic": "Sorting",
      "easy": 5,
      "medium": 8,
      "hard": 3
    }
  ]
}
```

## Mock Tests API

### Generate Mock Test

Generate a personalized mock test based on parameters.

**Endpoint**: `POST /mock-tests/generate`

**Request Body**:
```json
{
  "subjects": ["Data Structures", "Algorithms"],
  "num_questions": 25,
  "difficulty": "medium",
  "focus_weak_areas": true,
  "include_previous_years": true
}
```

**Field Descriptions**:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| subjects | array[string] | Yes | List of subjects to include |
| num_questions | integer | Yes | Total number of questions (1-100) |
| difficulty | string | No | "easy", "medium", "hard", or "mixed" (default) |
| focus_weak_areas | boolean | No | Include more questions from weak areas |
| include_previous_years | boolean | No | Include GATE previous year questions |

**Example Response**:
```json
{
  "test_id": "mock-test-12345",
  "questions": [
    {
      "id": 1,
      "question_text": "What is the time complexity of...",
      "options": ["O(n)", "O(log n)", "O(n^2)", "O(1)"],
      "subject": "Algorithms",
      "topic": "Time Complexity",
      "difficulty": "medium",
      "marks": 2,
      "negative_marks": 0.66
    }
  ],
  "total_questions": 25,
  "total_marks": 50,
  "duration_minutes": 75,
  "created_at": "2024-01-15T10:30:00Z"
}
```

### Submit Mock Test

Submit answers for a mock test and get results.

**Endpoint**: `POST /mock-tests/{test_id}/submit`

**Request Body**:
```json
{
  "answers": [
    {
      "question_id": 1,
      "selected_option": "O(log n)"
    },
    {
      "question_id": 2,
      "selected_option": "B"
    }
  ],
  "time_taken_minutes": 60
}
```

**Example Response**:
```json
{
  "test_id": "mock-test-12345",
  "score": 42,
  "total_marks": 50,
  "percentage": 84.0,
  "correct_answers": 21,
  "incorrect_answers": 3,
  "unattempted": 1,
  "time_taken_minutes": 60,
  "subject_wise_performance": [
    {
      "subject": "Data Structures",
      "score": 20,
      "total": 24,
      "percentage": 83.3
    }
  ],
  "detailed_results": [
    {
      "question_id": 1,
      "correct": true,
      "selected_option": "O(log n)",
      "correct_option": "O(log n)",
      "marks_awarded": 2,
      "explanation": "Binary search divides the search space in half..."
    }
  ],
  "rank_estimate": {
    "percentile": 85,
    "estimated_rank": 1500
  }
}
```

### Get Test History

Get user's mock test history.

**Endpoint**: `GET /mock-tests/history`

**Parameters**:

| Parameter | Type | Description |
|-----------|------|-------------|
| limit | integer | Number of tests to return (default: 10) |
| offset | integer | Pagination offset |

**Example Response**:
```json
{
  "tests": [
    {
      "test_id": "mock-test-12345",
      "date": "2024-01-15T10:30:00Z",
      "score": 42,
      "total_marks": 50,
      "percentage": 84.0
    }
  ],
  "total_tests": 15,
  "average_score": 78.5
}
```

## Chatbot API

### Ask Question

Ask a question to the RAG-powered chatbot.

**Endpoint**: `POST /chatbot/ask`

**Request Body**:
```json
{
  "question": "Explain deadlock in operating systems",
  "context": {
    "subject": "Operating Systems",
    "conversation_id": "conv-123"
  }
}
```

**Field Descriptions**:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| question | string | Yes | User's question |
| context.subject | string | No | Subject for better context |
| context.conversation_id | string | No | For multi-turn conversations |

**Example Response**:
```json
{
  "answer": "Deadlock is a situation in operating systems where...",
  "sources": [
    {
      "title": "Operating Systems - Deadlocks",
      "relevance_score": 0.92,
      "excerpt": "A deadlock occurs when a set of processes..."
    }
  ],
  "related_topics": ["Mutex", "Semaphores", "Resource Allocation"],
  "conversation_id": "conv-123",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

### Get Conversation History

Retrieve previous conversations.

**Endpoint**: `GET /chatbot/conversations/{conversation_id}`

**Example Response**:
```json
{
  "conversation_id": "conv-123",
  "messages": [
    {
      "role": "user",
      "content": "What is a deadlock?",
      "timestamp": "2024-01-15T10:30:00Z"
    },
    {
      "role": "assistant",
      "content": "Deadlock is a situation...",
      "timestamp": "2024-01-15T10:30:05Z"
    }
  ],
  "created_at": "2024-01-15T10:30:00Z"
}
```

### Get Study Recommendations

Get personalized study recommendations based on chat history.

**Endpoint**: `POST /chatbot/recommendations`

**Request Body**:
```json
{
  "weak_subjects": ["Operating Systems", "Computer Networks"],
  "preparation_days": 60
}
```

**Example Response**:
```json
{
  "recommendations": [
    {
      "topic": "Process Synchronization",
      "subject": "Operating Systems",
      "priority": "high",
      "estimated_hours": 8,
      "resources": [
        {
          "type": "textbook",
          "title": "Operating Systems Concepts",
          "chapter": 5
        }
      ]
    }
  ],
  "study_plan": {
    "week_1": ["Deadlocks", "Semaphores"],
    "week_2": ["CPU Scheduling", "Memory Management"]
  }
}
```

## Analytics API

### Get Performance Analytics

Get overall performance analytics.

**Endpoint**: `GET /analytics/performance`

**Parameters**:

| Parameter | Type | Description |
|-----------|------|-------------|
| period | string | "week", "month", "all" (default: "all") |

**Example Response**:
```json
{
  "total_questions_attempted": 450,
  "correct_answers": 360,
  "accuracy": 80.0,
  "time_spent_hours": 120,
  "subject_wise": [
    {
      "subject": "Data Structures",
      "attempted": 120,
      "correct": 100,
      "accuracy": 83.3,
      "average_time_per_question": 2.5
    }
  ],
  "difficulty_wise": {
    "easy": {"accuracy": 95.0},
    "medium": {"accuracy": 78.0},
    "hard": {"accuracy": 62.0}
  },
  "trend": [
    {
      "date": "2024-01-01",
      "accuracy": 75.0
    },
    {
      "date": "2024-01-08",
      "accuracy": 80.0
    }
  ]
}
```

### Get Progress Report

Get detailed progress report.

**Endpoint**: `GET /analytics/progress`

**Example Response**:
```json
{
  "overall_progress": 65.0,
  "subjects": [
    {
      "subject": "Data Structures",
      "topics_completed": 15,
      "topics_total": 20,
      "progress_percentage": 75.0,
      "weak_topics": ["AVL Trees", "Red-Black Trees"],
      "strong_topics": ["Arrays", "Linked Lists"]
    }
  ],
  "milestones": [
    {
      "name": "Completed 100 Questions",
      "achieved": true,
      "date": "2024-01-10"
    }
  ],
  "next_goals": [
    {
      "goal": "Master all DSA topics",
      "progress": 75.0,
      "target_date": "2024-03-01"
    }
  ]
}
```

### Get Topic-wise Analysis

Analyze performance for specific topics.

**Endpoint**: `GET /analytics/topics/{topic_name}`

**Example Request**:
```http
GET /api/analytics/topics/Binary%20Search%20Trees
```

**Example Response**:
```json
{
  "topic": "Binary Search Trees",
  "subject": "Data Structures",
  "questions_attempted": 25,
  "accuracy": 84.0,
  "average_time": 2.3,
  "difficulty_breakdown": {
    "easy": {"attempted": 8, "correct": 8},
    "medium": {"attempted": 12, "correct": 10},
    "hard": {"attempted": 5, "correct": 3}
  },
  "common_mistakes": [
    "Confusion between inorder and preorder traversal"
  ],
  "recommended_practice": [
    {
      "question_id": 45,
      "difficulty": "hard",
      "topic": "AVL Trees"
    }
  ]
}
```

### Compare with Peers

Compare performance with other users (anonymized).

**Endpoint**: `GET /analytics/compare`

**Example Response**:
```json
{
  "your_score": 75.0,
  "average_score": 68.5,
  "percentile": 78,
  "better_than_percentage": 78.0,
  "subject_comparison": [
    {
      "subject": "Data Structures",
      "your_score": 82.0,
      "average_score": 70.0,
      "percentile": 85
    }
  ]
}
```

## Questions API

### Get All Questions

Retrieve questions with filtering and pagination.

**Endpoint**: `GET /questions/`

**Parameters**:

| Parameter | Type | Description |
|-----------|------|-------------|
| subject | string | Filter by subject |
| topic | string | Filter by topic |
| difficulty | string | "easy", "medium", "hard" |
| year | integer | GATE year |
| limit | integer | Results per page (default: 50) |
| offset | integer | Pagination offset |

**Example Request**:
```http
GET /api/questions/?subject=Data Structures&difficulty=medium&limit=10
```

**Example Response**:
```json
{
  "questions": [
    {
      "id": 1,
      "question_text": "What is the worst-case time complexity...",
      "options": ["O(n)", "O(log n)", "O(n^2)", "O(1)"],
      "correct_option": "O(n^2)",
      "subject": "Data Structures",
      "topic": "Sorting",
      "difficulty": "medium",
      "year": 2023,
      "marks": 2,
      "explanation": "In the worst case, bubble sort..."
    }
  ],
  "total": 150,
  "limit": 10,
  "offset": 0
}
```

### Get Question by ID

Get a specific question.

**Endpoint**: `GET /questions/{question_id}`

**Example Response**:
```json
{
  "id": 1,
  "question_text": "What is the worst-case time complexity...",
  "options": ["O(n)", "O(log n)", "O(n^2)", "O(1)"],
  "correct_option": "O(n^2)",
  "subject": "Data Structures",
  "topic": "Sorting",
  "difficulty": "medium",
  "year": 2023,
  "marks": 2,
  "explanation": "In the worst case, bubble sort...",
  "related_questions": [2, 5, 12],
  "statistics": {
    "total_attempts": 1500,
    "correct_attempts": 900,
    "accuracy": 60.0
  }
}
```

### Get Random Question

Get a random question based on criteria.

**Endpoint**: `GET /questions/random`

**Parameters**:

| Parameter | Type | Description |
|-----------|------|-------------|
| subject | string | Filter by subject |
| difficulty | string | Filter by difficulty |

**Example Request**:
```http
GET /api/questions/random?subject=Algorithms&difficulty=hard
```

**Example Response**: Same format as "Get Question by ID"

### Search Questions

Search questions by text.

**Endpoint**: `GET /questions/search`

**Parameters**:

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| q | string | Yes | Search query |
| limit | integer | No | Results limit |

**Example Request**:
```http
GET /api/questions/search?q=binary+search&limit=10
```

**Example Response**:
```json
{
  "results": [
    {
      "id": 15,
      "question_text": "Binary search is applicable when...",
      "subject": "Algorithms",
      "relevance_score": 0.95
    }
  ],
  "total": 8
}
```

## Rate Limiting

**Current**: No rate limiting implemented

**Planned**:
- 100 requests per minute per IP
- 1000 requests per hour per user
- Response headers:
  - `X-RateLimit-Limit`: Maximum requests allowed
  - `X-RateLimit-Remaining`: Remaining requests
  - `X-RateLimit-Reset`: Time when limit resets

## Pagination

All list endpoints support pagination:

**Parameters**:
- `limit`: Number of results (default: 50, max: 100)
- `offset`: Number of results to skip

**Response includes**:
```json
{
  "results": [...],
  "total": 500,
  "limit": 50,
  "offset": 0,
  "next": "/api/questions/?limit=50&offset=50",
  "previous": null
}
```

## Webhooks

**Planned Feature**: Webhooks for test completion, milestones, etc.

## WebSocket API

**Planned Feature**: Real-time updates for:
- Live mock test sessions
- Chatbot streaming responses
- Real-time leaderboard updates

## SDK and Client Libraries

**Planned**:
- Python SDK
- JavaScript/TypeScript SDK
- React Hooks library

## Changelog

### v1.0.0 (Current)
- Initial API release
- Basic CRUD operations
- Predictions, mock tests, chatbot, analytics

### Planned v1.1.0
- Authentication/Authorization
- Rate limiting
- WebSocket support
- Enhanced analytics

## Support

For API issues or questions:
- GitHub Issues: [github.com/yourusername/gate-compass/issues](https://github.com/yourusername/gate-compass/issues)
- API Status: [status.gatecompass.com](https://status.gatecompass.com) (planned)

---

**API Version**: 1.0.0
**Last Updated**: January 2024
