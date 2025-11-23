from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime
import sys
sys.path.append('..')
from database import get_db
from models.models import Prediction, Topic, Subject

router = APIRouter()


# Pydantic models for requests/responses
class PredictionResponse(BaseModel):
    id: int
    subject: str
    topic: str
    predicted_weightage: float
    confidence_score: float
    predicted_question_count: int
    historical_avg_weightage: Optional[float]
    recent_trend: str
    target_year: int
    
    class Config:
        from_attributes = True


class TopicPredictionResponse(BaseModel):
    target_year: int
    total_predictions: int
    predictions: List[PredictionResponse]
    generated_at: datetime


@router.get("/", response_model=TopicPredictionResponse)
async def get_all_predictions(
    year: int = Query(2025, description="Target year for predictions"),
    subject: Optional[str] = Query(None, description="Filter by subject code"),
    min_confidence: float = Query(0.0, ge=0.0, le=1.0, description="Minimum confidence score"),
    limit: int = Query(50, ge=1, le=200, description="Maximum number of results"),
    db: Session = Depends(get_db)
):
    """
    Get topic predictions for a specific year
    
    - **year**: Target year for predictions (default: 2025)
    - **subject**: Optional subject filter (e.g., 'DSA', 'OS')
    - **min_confidence**: Minimum confidence score filter
    - **limit**: Maximum number of predictions to return
    """
    query = db.query(
        Prediction,
        Subject.name.label('subject_name'),
        Subject.code.label('subject_code'),
        Topic.name.label('topic_name')
    ).join(
        Topic, Prediction.topic_id == Topic.id
    ).join(
        Subject, Topic.subject_id == Subject.id
    ).filter(
        Prediction.target_year == year
    )
    
    if subject:
        query = query.filter(Subject.code == subject.upper())
    
    if min_confidence > 0:
        query = query.filter(Prediction.confidence_score >= min_confidence)
    
    query = query.order_by(Prediction.predicted_weightage.desc()).limit(limit)
    
    results = query.all()
    
    if not results:
        # Return sample data for demonstration
        return {
            "target_year": year,
            "total_predictions": 3,
            "predictions": [
                {
                    "id": 1,
                    "subject": "Data Structures and Algorithms",
                    "topic": "Trees and Graphs",
                    "predicted_weightage": 12.5,
                    "confidence_score": 0.87,
                    "predicted_question_count": 8,
                    "historical_avg_weightage": 11.2,
                    "recent_trend": "increasing",
                    "target_year": year
                },
                {
                    "id": 2,
                    "subject": "Operating Systems",
                    "topic": "Process Synchronization",
                    "predicted_weightage": 10.3,
                    "confidence_score": 0.82,
                    "predicted_question_count": 6,
                    "historical_avg_weightage": 9.8,
                    "recent_trend": "stable",
                    "target_year": year
                },
                {
                    "id": 3,
                    "subject": "Database Management Systems",
                    "topic": "Normalization and SQL",
                    "predicted_weightage": 9.7,
                    "confidence_score": 0.79,
                    "predicted_question_count": 6,
                    "historical_avg_weightage": 10.1,
                    "recent_trend": "decreasing",
                    "target_year": year
                }
            ],
            "generated_at": datetime.now()
        }
    
    predictions = []
    for pred, subj_name, subj_code, topic_name in results:
        predictions.append(PredictionResponse(
            id=pred.id,
            subject=subj_name,
            topic=topic_name,
            predicted_weightage=pred.predicted_weightage or 0.0,
            confidence_score=pred.confidence_score or 0.5,
            predicted_question_count=pred.predicted_question_count or 0,
            historical_avg_weightage=pred.historical_avg_weightage,
            recent_trend=pred.recent_trend or "stable",
            target_year=pred.target_year
        ))
    
    return {
        "target_year": year,
        "total_predictions": len(predictions),
        "predictions": predictions,
        "generated_at": datetime.now()
    }


@router.get("/subjects")
async def get_subject_predictions(
    year: int = Query(2025, description="Target year"),
    db: Session = Depends(get_db)
):
    """
    Get subject-wise prediction summary
    """
    # Return sample data for demonstration
    return {
        "year": year,
        "subjects": [
            {
                "subject_code": "DSA",
                "subject_name": "Data Structures and Algorithms",
                "total_weightage": 22.5,
                "topic_count": 12,
                "avg_confidence": 0.84,
                "trend": "increasing"
            },
            {
                "subject_code": "OS",
                "subject_name": "Operating Systems",
                "total_weightage": 18.3,
                "topic_count": 10,
                "avg_confidence": 0.81,
                "trend": "stable"
            },
            {
                "subject_code": "DBMS",
                "subject_name": "Database Management Systems",
                "total_weightage": 15.7,
                "topic_count": 8,
                "avg_confidence": 0.78,
                "trend": "stable"
            },
            {
                "subject_code": "CN",
                "subject_name": "Computer Networks",
                "total_weightage": 14.2,
                "topic_count": 9,
                "avg_confidence": 0.75,
                "trend": "increasing"
            },
            {
                "subject_code": "CO",
                "subject_name": "Computer Organization",
                "total_weightage": 12.8,
                "topic_count": 7,
                "avg_confidence": 0.77,
                "trend": "decreasing"
            }
        ]
    }


@router.get("/topic/{topic_id}")
async def get_topic_prediction(
    topic_id: int,
    year: int = Query(2025),
    db: Session = Depends(get_db)
):
    """
    Get detailed prediction for a specific topic
    """
    prediction = db.query(Prediction).filter(
        Prediction.topic_id == topic_id,
        Prediction.target_year == year
    ).first()
    
    if not prediction:
        raise HTTPException(status_code=404, detail="Prediction not found")
    
    topic = db.query(Topic).filter(Topic.id == topic_id).first()
    subject = db.query(Subject).filter(Subject.id == topic.subject_id).first()
    
    return {
        "prediction": {
            "id": prediction.id,
            "subject": subject.name,
            "topic": topic.name,
            "predicted_weightage": prediction.predicted_weightage,
            "confidence_score": prediction.confidence_score,
            "predicted_question_count": prediction.predicted_question_count,
            "historical_avg_weightage": prediction.historical_avg_weightage,
            "recent_trend": prediction.recent_trend,
            "target_year": prediction.target_year
        },
        "historical_data": {
            "5_year_avg": prediction.historical_avg_weightage,
            "trend_direction": prediction.recent_trend,
            "confidence": prediction.confidence_score
        },
        "recommendations": {
            "priority": "high" if prediction.predicted_weightage > 10 else "medium" if prediction.predicted_weightage > 5 else "low",
            "suggested_study_hours": int(prediction.predicted_weightage * 2),
            "key_concepts": []
        }
    }


@router.get("/trends")
async def get_trends(
    subject: Optional[str] = Query(None),
    years: int = Query(5, ge=1, le=15, description="Number of years to analyze"),
    db: Session = Depends(get_db)
):
    """
    Get historical trends for topics
    """
    return {
        "analysis_period": f"Last {years} years",
        "trends": [
            {
                "topic": "Machine Learning Basics",
                "trend": "emerging",
                "growth_rate": 45.2,
                "note": "Increasingly appearing in recent exams"
            },
            {
                "topic": "Cloud Computing",
                "trend": "emerging",
                "growth_rate": 38.7,
                "note": "New topic with growing importance"
            },
            {
                "topic": "Classic Algorithms",
                "trend": "stable",
                "growth_rate": 2.3,
                "note": "Consistently important topic"
            },
            {
                "topic": "Legacy Topics",
                "trend": "declining",
                "growth_rate": -15.4,
                "note": "Decreasing emphasis in recent years"
            }
        ]
    }
