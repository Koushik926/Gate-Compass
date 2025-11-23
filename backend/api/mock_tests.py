from fastapi import APIRouter, Depends, HTTPException, Query, Body
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel, Field
from datetime import datetime
import sys
sys.path.append('..')
from database import get_db
from models.models import MockTest, MockTestQuestion, Question, Topic, Subject

router = APIRouter()


# Pydantic models
class QuestionInTest(BaseModel):
    question_id: int
    question_text: str
    options: dict
    correct_answer: str
    marks: int
    subject: str
    topic: str
    difficulty: str
    
    class Config:
        from_attributes = True


class MockTestResponse(BaseModel):
    id: int
    test_name: str
    total_questions: int
    total_marks: int
    duration_minutes: int
    difficulty_level: str
    created_at: datetime
    questions: List[QuestionInTest] = []
    
    class Config:
        from_attributes = True


class CreateMockTestRequest(BaseModel):
    test_name: str = Field(..., min_length=3, max_length=200)
    total_questions: int = Field(65, ge=10, le=100)
    difficulty_level: str = Field("medium", pattern="^(easy|medium|hard|mixed)$")
    subject_filter: Optional[List[str]] = None
    include_predictions: bool = True


class SubmitAnswersRequest(BaseModel):
    test_id: int
    answers: dict  # {question_id: selected_answer}
    questions: List[QuestionInTest]  # Include questions to calculate accurate results


@router.get("/", response_model=List[MockTestResponse])
async def list_mock_tests(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=50),
    difficulty: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """
    List all available mock tests
    
    - **skip**: Number of tests to skip (pagination)
    - **limit**: Maximum number of tests to return
    - **difficulty**: Filter by difficulty level
    """
    query = db.query(MockTest)
    
    if difficulty:
        query = query.filter(MockTest.difficulty_level == difficulty)
    
    tests = query.order_by(MockTest.created_at.desc()).offset(skip).limit(limit).all()
    
    if not tests:
        # Return sample mock tests
        return [
            {
                "id": 1,
                "test_name": "GATE 2025 Full Length Mock Test #1",
                "total_questions": 65,
                "total_marks": 100,
                "duration_minutes": 180,
                "difficulty_level": "medium",
                "created_at": datetime.now(),
                "questions": []
            },
            {
                "id": 2,
                "test_name": "GATE 2025 Topic-wise: DSA & Algorithms",
                "total_questions": 30,
                "total_marks": 45,
                "duration_minutes": 90,
                "difficulty_level": "medium",
                "created_at": datetime.now(),
                "questions": []
            }
        ]
    
    result = []
    for test in tests:
        result.append(MockTestResponse(
            id=test.id,
            test_name=test.test_name,
            total_questions=test.total_questions,
            total_marks=test.total_marks,
            duration_minutes=test.duration_minutes,
            difficulty_level=test.difficulty_level or "medium",
            created_at=test.created_at,
            questions=[]
        ))
    
    return result


@router.get("/{test_id}", response_model=MockTestResponse)
async def get_mock_test(
    test_id: int,
    include_questions: bool = Query(True),
    db: Session = Depends(get_db)
):
    """
    Get a specific mock test with all questions
    
    - **test_id**: ID of the mock test
    - **include_questions**: Whether to include full question details
    """
    test = db.query(MockTest).filter(MockTest.id == test_id).first()
    
    if not test:
        # Return sample test for demonstration
        test_name = f"GATE 2025 Full Length Mock Test #{test_id}" if test_id == 1 else "GATE 2025 Topic-wise: DSA & Algorithms"
        total_questions = 65 if test_id == 1 else 30
        duration = 180 if test_id == 1 else 90
        total_marks = 100 if test_id == 1 else 45
        
        # Sample questions database
        sample_questions = [
            {
                "question_text": "What is the time complexity of binary search in a sorted array?",
                "options": {"A": "O(n)", "B": "O(log n)", "C": "O(n log n)", "D": "O(1)"},
                "correct_answer": "B",
                "subject": "Data Structures and Algorithms",
                "topic": "Searching Algorithms",
                "difficulty": "easy"
            },
            {
                "question_text": "Which scheduling algorithm can lead to starvation?",
                "options": {"A": "Round Robin", "B": "FCFS", "C": "Priority Scheduling", "D": "SJF"},
                "correct_answer": "C",
                "subject": "Operating Systems",
                "topic": "CPU Scheduling",
                "difficulty": "medium"
            },
            {
                "question_text": "What is the main advantage of B+ tree over B-tree?",
                "options": {"A": "Less height", "B": "Sequential access", "C": "More branching", "D": "Less space"},
                "correct_answer": "B",
                "subject": "Database Management Systems",
                "topic": "Indexing",
                "difficulty": "medium"
            },
            {
                "question_text": "In TCP, what is the purpose of the three-way handshake?",
                "options": {"A": "Error detection", "B": "Connection establishment", "C": "Flow control", "D": "Congestion control"},
                "correct_answer": "B",
                "subject": "Computer Networks",
                "topic": "Transport Layer",
                "difficulty": "easy"
            },
            {
                "question_text": "What is cache coherence problem in multiprocessor systems?",
                "options": {"A": "Cache size", "B": "Multiple copies", "C": "Cache speed", "D": "Cache mapping"},
                "correct_answer": "B",
                "subject": "Computer Organization",
                "topic": "Cache Memory",
                "difficulty": "hard"
            },
            {
                "question_text": "Which of the following is NOT a regular language?",
                "options": {"A": "a*b*", "B": "a^n b^n", "C": "(a|b)*", "D": "ab*a"},
                "correct_answer": "B",
                "subject": "Theory of Computation",
                "topic": "Regular Languages",
                "difficulty": "medium"
            },
            {
                "question_text": "The number of permutations of n distinct objects is:",
                "options": {"A": "n!", "B": "2^n", "C": "n^2", "D": "n(n-1)"},
                "correct_answer": "A",
                "subject": "Discrete Mathematics",
                "topic": "Combinatorics",
                "difficulty": "easy"
            },
            {
                "question_text": "In DBMS, what does ACID stand for?",
                "options": {"A": "Atomicity, Consistency, Isolation, Durability", "B": "Association, Coupling, Integration, Data", "C": "Application, Control, Interface, Design", "D": "None of these"},
                "correct_answer": "A",
                "subject": "Database Management Systems",
                "topic": "Transactions",
                "difficulty": "easy"
            },
            {
                "question_text": "What is the worst-case time complexity of QuickSort?",
                "options": {"A": "O(n log n)", "B": "O(n^2)", "C": "O(n)", "D": "O(log n)"},
                "correct_answer": "B",
                "subject": "Data Structures and Algorithms",
                "topic": "Sorting Algorithms",
                "difficulty": "medium"
            },
            {
                "question_text": "Deadlock prevention can be achieved by denying which condition?",
                "options": {"A": "Mutual exclusion", "B": "Hold and wait", "C": "No preemption", "D": "All of these"},
                "correct_answer": "D",
                "subject": "Operating Systems",
                "topic": "Deadlocks",
                "difficulty": "hard"
            }
        ]
        
        # Generate questions by repeating and modifying the sample questions
        questions = []
        if include_questions:
            for i in range(total_questions):
                base_q = sample_questions[i % len(sample_questions)]
                questions.append({
                    "question_id": i + 1,
                    "question_text": f"Q{i+1}. {base_q['question_text']}",
                    "options": base_q["options"],
                    "correct_answer": base_q["correct_answer"],
                    "marks": 1 if i % 3 != 0 else 2,
                    "subject": base_q["subject"],
                    "topic": base_q["topic"],
                    "difficulty": base_q["difficulty"]
                })
        
        return {
            "id": test_id,
            "test_name": test_name,
            "total_questions": total_questions,
            "total_marks": total_marks,
            "duration_minutes": duration,
            "difficulty_level": "medium",
            "created_at": datetime.now(),
            "questions": questions
        }
    
    questions_data = []
    if include_questions:
        test_questions = db.query(
            MockTestQuestion,
            Question,
            Topic,
            Subject
        ).join(
            Question, MockTestQuestion.question_id == Question.id
        ).join(
            Topic, Question.topic_id == Topic.id
        ).join(
            Subject, Topic.subject_id == Subject.id
        ).filter(
            MockTestQuestion.test_id == test_id
        ).all()
        
        for mtq, q, t, s in test_questions:
            questions_data.append(QuestionInTest(
                question_id=q.id,
                question_text=q.question_text,
                options=q.options or {},
                correct_answer=q.correct_answer,
                marks=q.marks or 1,
                subject=s.name,
                topic=t.name,
                difficulty=q.difficulty or "medium"
            ))
    
    return MockTestResponse(
        id=test.id,
        test_name=test.test_name,
        total_questions=test.total_questions,
        total_marks=test.total_marks,
        duration_minutes=test.duration_minutes,
        difficulty_level=test.difficulty_level or "medium",
        created_at=test.created_at,
        questions=questions_data
    )


@router.post("/generate", response_model=MockTestResponse)
async def generate_mock_test(
    request: CreateMockTestRequest = Body(...),
    db: Session = Depends(get_db)
):
    """
    Generate a new mock test based on predictions and difficulty
    
    This endpoint will:
    1. Analyze predictions to determine topic distribution
    2. Select questions based on difficulty and weightage
    3. Create a GATE-compliant mock test
    """
    # For now, return a sample generated test
    # In production, this would call the MockTestGenerator ML model
    
    # Sample questions database
    sample_questions = [
        {
            "question_text": "What is the time complexity of binary search in a sorted array?",
            "options": {"A": "O(n)", "B": "O(log n)", "C": "O(n log n)", "D": "O(1)"},
            "correct_answer": "B",
            "subject": "Data Structures and Algorithms",
            "topic": "Searching Algorithms"
        },
        {
            "question_text": "Which scheduling algorithm can lead to starvation?",
            "options": {"A": "Round Robin", "B": "FCFS", "C": "Priority Scheduling", "D": "SJF"},
            "correct_answer": "C",
            "subject": "Operating Systems",
            "topic": "CPU Scheduling"
        },
        {
            "question_text": "What is the main advantage of B+ tree over B-tree?",
            "options": {"A": "Less height", "B": "Sequential access", "C": "More branching", "D": "Less space"},
            "correct_answer": "B",
            "subject": "Database Management Systems",
            "topic": "Indexing"
        },
        {
            "question_text": "In TCP, what is the purpose of the three-way handshake?",
            "options": {"A": "Error detection", "B": "Connection establishment", "C": "Flow control", "D": "Congestion control"},
            "correct_answer": "B",
            "subject": "Computer Networks",
            "topic": "Transport Layer"
        },
        {
            "question_text": "What is cache coherence problem in multiprocessor systems?",
            "options": {"A": "Cache size", "B": "Multiple copies", "C": "Cache speed", "D": "Cache mapping"},
            "correct_answer": "B",
            "subject": "Computer Organization",
            "topic": "Cache Memory"
        },
        {
            "question_text": "Which of the following is NOT a regular language?",
            "options": {"A": "a*b*", "B": "a^n b^n", "C": "(a|b)*", "D": "ab*a"},
            "correct_answer": "B",
            "subject": "Theory of Computation",
            "topic": "Regular Languages"
        },
        {
            "question_text": "The number of permutations of n distinct objects is:",
            "options": {"A": "n!", "B": "2^n", "C": "n^2", "D": "n(n-1)"},
            "correct_answer": "A",
            "subject": "Discrete Mathematics",
            "topic": "Combinatorics"
        },
        {
            "question_text": "In DBMS, what does ACID stand for?",
            "options": {"A": "Atomicity, Consistency, Isolation, Durability", "B": "Association, Coupling, Integration, Data", "C": "Application, Control, Interface, Design", "D": "None of these"},
            "correct_answer": "A",
            "subject": "Database Management Systems",
            "topic": "Transactions"
        },
        {
            "question_text": "What is the worst-case time complexity of QuickSort?",
            "options": {"A": "O(n log n)", "B": "O(n^2)", "C": "O(n)", "D": "O(log n)"},
            "correct_answer": "B",
            "subject": "Data Structures and Algorithms",
            "topic": "Sorting Algorithms"
        },
        {
            "question_text": "Deadlock prevention can be achieved by denying which condition?",
            "options": {"A": "Mutual exclusion", "B": "Hold and wait", "C": "No preemption", "D": "All of these"},
            "correct_answer": "D",
            "subject": "Operating Systems",
            "topic": "Deadlocks"
        }
    ]
    
    # Generate questions
    questions = []
    for i in range(request.total_questions):
        base_q = sample_questions[i % len(sample_questions)]
        questions.append({
            "question_id": i + 1,
            "question_text": f"Q{i+1}. {base_q['question_text']}",
            "options": base_q["options"],
            "correct_answer": base_q["correct_answer"],
            "marks": 1 if i % 3 != 0 else 2,
            "subject": base_q["subject"],
            "topic": base_q["topic"],
            "difficulty": request.difficulty_level
        })
    
    return {
        "id": 999,  # Temporary ID
        "test_name": request.test_name,
        "total_questions": request.total_questions,
        "total_marks": int(request.total_questions * 1.5),  # Mixed 1 and 2 mark questions
        "duration_minutes": 180,
        "difficulty_level": request.difficulty_level,
        "created_at": datetime.now(),
        "questions": questions
    }


@router.post("/submit")
async def submit_mock_test(
    submission: SubmitAnswersRequest = Body(...),
    db: Session = Depends(get_db)
):
    """
    Submit answers for a mock test and get results
    
    Returns:
    - Score and percentage
    - Subject-wise performance
    - Topic-wise analysis
    - Question-wise results
    """
    # Use the questions from the submission to ensure accurate results
    questions = submission.questions
    answers = submission.answers
    
    # Calculate results
    correct = 0
    incorrect = 0
    total_score = 0
    max_score = 0
    
    subject_wise = {}
    topic_wise = {}
    question_results = []
    
    for q in questions:
        max_score += q.marks
        
        # Convert question_id to string for comparison (as answers dict keys are strings)
        user_answer = answers.get(str(q.question_id))
        is_correct = user_answer == q.correct_answer if user_answer else False
        
        if is_correct:
            correct += 1
            total_score += q.marks
        elif user_answer:  # Answered but incorrect
            incorrect += 1
        
        # Subject-wise tracking
        if q.subject not in subject_wise:
            subject_wise[q.subject] = {"attempted": 0, "correct": 0, "total": 0, "score": 0, "max_score": 0}
        
        subject_wise[q.subject]["total"] += 1
        subject_wise[q.subject]["max_score"] += q.marks
        
        if user_answer:
            subject_wise[q.subject]["attempted"] += 1
            if is_correct:
                subject_wise[q.subject]["correct"] += 1
                subject_wise[q.subject]["score"] += q.marks
        
        # Topic-wise tracking
        if q.topic not in topic_wise:
            topic_wise[q.topic] = {"attempted": 0, "correct": 0, "total": 0}
        
        topic_wise[q.topic]["total"] += 1
        if user_answer:
            topic_wise[q.topic]["attempted"] += 1
            if is_correct:
                topic_wise[q.topic]["correct"] += 1
        
        # Question-wise results
        question_results.append({
            "question_id": q.question_id,
            "question_text": q.question_text,
            "subject": q.subject,
            "topic": q.topic,
            "marks": q.marks,
            "user_answer": user_answer,
            "correct_answer": q.correct_answer,
            "is_correct": is_correct,
            "is_attempted": user_answer is not None
        })
    
    # Calculate accuracy percentages
    for subject in subject_wise.values():
        if subject["attempted"] > 0:
            subject["accuracy"] = (subject["correct"] / subject["attempted"]) * 100
        else:
            subject["accuracy"] = 0
    
    for topic in topic_wise.values():
        if topic["attempted"] > 0:
            topic["accuracy"] = (topic["correct"] / topic["attempted"]) * 100
        else:
            topic["accuracy"] = 0
    
    # Generate recommendations
    recommendations = []
    weak_subjects = [subj for subj, data in subject_wise.items() if data["accuracy"] < 60 and data["attempted"] > 0]
    strong_subjects = [subj for subj, data in subject_wise.items() if data["accuracy"] >= 80 and data["attempted"] > 0]
    
    if weak_subjects:
        recommendations.append(f"Focus more on: {', '.join(weak_subjects[:3])}")
    if strong_subjects:
        recommendations.append(f"Strong performance in: {', '.join(strong_subjects[:2])}")
    
    unattempted = len(questions) - len(answers)
    if unattempted > 5:
        recommendations.append(f"Try to attempt all questions - {unattempted} questions were not attempted")
    
    return {
        "test_id": submission.test_id,
        "total_questions": len(questions),
        "attempted": len(answers),
        "correct": correct,
        "incorrect": incorrect,
        "unattempted": unattempted,
        "score": total_score,
        "max_score": max_score,
        "percentage": (total_score / max_score * 100) if max_score > 0 else 0,
        "subject_wise": subject_wise,
        "topic_wise": topic_wise,
        "question_results": question_results,
        "recommendations": recommendations
    }


@router.get("/analytics/performance")
async def get_performance_analytics(
    user_id: Optional[int] = Query(None),
    days: int = Query(30, ge=1, le=365),
    db: Session = Depends(get_db)
):
    """
    Get user performance analytics over time
    """
    return {
        "period": f"Last {days} days",
        "tests_taken": 8,
        "average_score": 68.5,
        "improvement": 12.3,
        "strong_subjects": ["DSA", "CN"],
        "weak_subjects": ["DBMS", "TOC"],
        "score_trend": [
            {"date": "2024-01-01", "score": 55},
            {"date": "2024-01-08", "score": 62},
            {"date": "2024-01-15", "score": 68},
            {"date": "2024-01-22", "score": 71}
        ]
    }
