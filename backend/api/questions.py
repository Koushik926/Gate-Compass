from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from datetime import datetime
import sys
sys.path.append('..')
from database import get_db
from models.models import Question, Topic, Subject

router = APIRouter()


# Pydantic models
class QuestionResponse(BaseModel):
    id: int
    question_text: str
    options: dict
    correct_answer: str
    explanation: str
    marks: int
    difficulty: str
    year: int
    subject: str
    topic: str
    
    class Config:
        from_attributes = True


@router.get("/", response_model=List[QuestionResponse])
async def get_questions(
    skip: int = 0,
    limit: int = 20,
    subject: str = None,
    topic: str = None,
    year: int = None,
    difficulty: str = None,
    db: Session = Depends(get_db)
):
    """
    Get a list of questions with optional filters
    """
    query = db.query(
        Question,
        Subject.name.label('subject_name'),
        Topic.name.label('topic_name')
    ).join(
        Topic, Question.topic_id == Topic.id
    ).join(
        Subject, Topic.subject_id == Subject.id
    )
    
    if subject:
        query = query.filter(Subject.code == subject.upper())
    if topic:
        query = query.filter(Topic.name.ilike(f"%{topic}%"))
    if year:
        query = query.filter(Question.year == year)
    if difficulty:
        query = query.filter(Question.difficulty == difficulty)
    
    results = query.offset(skip).limit(limit).all()
    
    if not results:
        return []
    
    questions = []
    for q, subj_name, topic_name in results:
        questions.append(QuestionResponse(
            id=q.id,
            question_text=q.question_text,
            options=q.options or {},
            correct_answer=q.correct_answer,
            explanation=q.explanation or "",
            marks=q.marks or 1,
            difficulty=q.difficulty or "medium",
            year=q.year or 2024,
            subject=subj_name,
            topic=topic_name
        ))
    
    return questions


@router.get("/{question_id}", response_model=QuestionResponse)
async def get_question(
    question_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a specific question by ID
    """
    result = db.query(
        Question,
        Subject.name.label('subject_name'),
        Topic.name.label('topic_name')
    ).join(
        Topic, Question.topic_id == Topic.id
    ).join(
        Subject, Topic.subject_id == Subject.id
    ).filter(
        Question.id == question_id
    ).first()
    
    if not result:
        raise HTTPException(status_code=404, detail="Question not found")
    
    q, subj_name, topic_name = result
    
    return QuestionResponse(
        id=q.id,
        question_text=q.question_text,
        options=q.options or {},
        correct_answer=q.correct_answer,
        explanation=q.explanation or "",
        marks=q.marks or 1,
        difficulty=q.difficulty or "medium",
        year=q.year or 2024,
        subject=subj_name,
        topic=topic_name
    )
