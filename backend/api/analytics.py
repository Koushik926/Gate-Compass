from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime, timedelta
import sys
sys.path.append('..')
from database import get_db
from models.models import Question, Topic, Subject, TopicTrend, MockTest, ChatHistory

router = APIRouter()


# Pydantic models
class SubjectStats(BaseModel):
    subject: str
    total_questions: int
    avg_difficulty: float
    topics_covered: int
    weightage_percentage: float


class TopicDistribution(BaseModel):
    topic: str
    question_count: int
    percentage: float
    trend: str


class YearlyTrend(BaseModel):
    year: int
    total_questions: int
    difficulty_distribution: dict
    top_topics: List[str]


@router.get("/overview")
async def get_analytics_overview(
    db: Session = Depends(get_db)
):
    """
    Get overall analytics overview
    
    Returns:
    - Total statistics
    - Subject distribution
    - Recent trends
    """
    # Sample data for demonstration
    total_questions = db.query(func.count(Question.id)).scalar() or 0
    total_subjects = db.query(func.count(Subject.id)).scalar() or 11
    total_topics = db.query(func.count(Topic.id)).scalar() or 0
    
    if total_questions == 0:
        # Return sample data
        return {
            "total_stats": {
                "total_questions": 450,
                "total_subjects": 11,
                "total_topics": 85,
                "years_analyzed": 15,
                "last_updated": datetime.now().isoformat()
            },
            "subject_distribution": [
                {"subject": "Data Structures & Algorithms", "percentage": 22.5, "questions": 101},
                {"subject": "Operating Systems", "percentage": 18.3, "questions": 82},
                {"subject": "Database Management", "percentage": 15.7, "questions": 71},
                {"subject": "Computer Networks", "percentage": 14.2, "questions": 64},
                {"subject": "Computer Organization", "percentage": 12.8, "questions": 58},
                {"subject": "Others", "percentage": 16.5, "questions": 74}
            ],
            "difficulty_distribution": {
                "easy": 35,
                "medium": 45,
                "hard": 20
            },
            "recent_activity": {
                "mock_tests_generated": 12,
                "chat_queries": 156,
                "predictions_updated": "2 days ago"
            }
        }
    
    return {
        "total_stats": {
            "total_questions": total_questions,
            "total_subjects": total_subjects,
            "total_topics": total_topics,
            "last_updated": datetime.now().isoformat()
        }
    }


@router.get("/subjects", response_model=List[SubjectStats])
async def get_subject_analytics(
    year: Optional[int] = Query(None),
    db: Session = Depends(get_db)
):
    """
    Get detailed analytics for all subjects
    
    - **year**: Optional filter by specific year
    """
    # Sample data for demonstration
    return [
        SubjectStats(
            subject="Data Structures & Algorithms",
            total_questions=101,
            avg_difficulty=2.3,
            topics_covered=15,
            weightage_percentage=22.5
        ),
        SubjectStats(
            subject="Operating Systems",
            total_questions=82,
            avg_difficulty=2.4,
            topics_covered=12,
            weightage_percentage=18.3
        ),
        SubjectStats(
            subject="Database Management Systems",
            total_questions=71,
            avg_difficulty=2.2,
            topics_covered=10,
            weightage_percentage=15.7
        ),
        SubjectStats(
            subject="Computer Networks",
            total_questions=64,
            avg_difficulty=2.5,
            topics_covered=11,
            weightage_percentage=14.2
        ),
        SubjectStats(
            subject="Computer Organization",
            total_questions=58,
            avg_difficulty=2.1,
            topics_covered=9,
            weightage_percentage=12.8
        )
    ]


@router.get("/topics/distribution")
async def get_topic_distribution(
    subject: Optional[str] = Query(None),
    year: Optional[int] = Query(None),
    top_n: int = Query(20, ge=5, le=50),
    db: Session = Depends(get_db)
):
    """
    Get topic-wise question distribution
    
    - **subject**: Optional subject filter
    - **year**: Optional year filter
    - **top_n**: Number of top topics to return
    """
    return {
        "subject": subject or "All Subjects",
        "year": year or "All Years",
        "topics": [
            {
                "topic": "Trees and Graphs",
                "subject": "DSA",
                "question_count": 28,
                "percentage": 6.2,
                "trend": "increasing",
                "avg_marks": 1.8
            },
            {
                "topic": "Process Synchronization",
                "subject": "OS",
                "question_count": 22,
                "percentage": 4.9,
                "trend": "stable",
                "avg_marks": 2.0
            },
            {
                "topic": "Normalization and SQL",
                "subject": "DBMS",
                "question_count": 19,
                "percentage": 4.2,
                "trend": "decreasing",
                "avg_marks": 1.5
            },
            {
                "topic": "Sorting Algorithms",
                "subject": "DSA",
                "question_count": 18,
                "percentage": 4.0,
                "trend": "stable",
                "avg_marks": 1.6
            },
            {
                "topic": "Memory Management",
                "subject": "OS",
                "question_count": 17,
                "percentage": 3.8,
                "trend": "increasing",
                "avg_marks": 2.1
            }
        ]
    }


@router.get("/trends/yearly")
async def get_yearly_trends(
    start_year: int = Query(2010),
    end_year: int = Query(2024),
    db: Session = Depends(get_db)
):
    """
    Get year-by-year trend analysis
    
    - **start_year**: Starting year for analysis
    - **end_year**: Ending year for analysis
    """
    return {
        "period": f"{start_year}-{end_year}",
        "yearly_data": [
            {
                "year": 2024,
                "total_questions": 65,
                "average_difficulty": 2.4,
                "new_topics": ["Cloud Computing Basics", "Machine Learning Intro"],
                "top_subjects": ["DSA", "OS", "DBMS"]
            },
            {
                "year": 2023,
                "total_questions": 65,
                "average_difficulty": 2.3,
                "new_topics": ["Blockchain Basics"],
                "top_subjects": ["DSA", "DBMS", "CN"]
            },
            {
                "year": 2022,
                "total_questions": 65,
                "average_difficulty": 2.5,
                "new_topics": [],
                "top_subjects": ["OS", "DSA", "CO"]
            }
        ],
        "overall_trends": {
            "difficulty_trend": "slightly increasing",
            "question_count_trend": "stable",
            "emerging_topics": ["ML Basics", "Cloud Computing", "Security Fundamentals"],
            "declining_topics": ["Assembly Programming", "Legacy Architecture"]
        }
    }


@router.get("/difficulty/analysis")
async def get_difficulty_analysis(
    subject: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """
    Analyze question difficulty patterns
    """
    return {
        "subject": subject or "All Subjects",
        "difficulty_breakdown": {
            "easy": {
                "count": 157,
                "percentage": 35,
                "avg_marks": 1.0,
                "success_rate": 82.5,
                "common_topics": ["Basic Syntax", "Simple Algorithms", "Definitions"]
            },
            "medium": {
                "count": 203,
                "percentage": 45,
                "avg_marks": 1.5,
                "success_rate": 58.3,
                "common_topics": ["Algorithm Analysis", "System Design", "Problem Solving"]
            },
            "hard": {
                "count": 90,
                "percentage": 20,
                "avg_marks": 2.0,
                "success_rate": 32.7,
                "common_topics": ["Advanced Algorithms", "Optimization", "Complex Systems"]
            }
        },
        "recommendations": [
            "Focus on medium-difficulty questions for balanced preparation",
            "Hard questions often test conceptual depth rather than memorization",
            "Easy questions are crucial for building confidence and speed"
        ]
    }


@router.get("/performance/benchmark")
async def get_performance_benchmark(
    db: Session = Depends(get_db)
):
    """
    Get performance benchmarks and percentile data
    """
    return {
        "overall_statistics": {
            "average_score": 62.5,
            "median_score": 65.0,
            "std_deviation": 15.3,
            "total_test_takers": 1250
        },
        "percentiles": {
            "90th": 82.0,
            "75th": 72.5,
            "50th": 65.0,
            "25th": 55.0,
            "10th": 45.0
        },
        "subject_benchmarks": [
            {
                "subject": "DSA",
                "average_score": 68.2,
                "top_scorers_avg": 89.5,
                "difficulty_rating": 2.4
            },
            {
                "subject": "OS",
                "average_score": 61.7,
                "top_scorers_avg": 85.3,
                "difficulty_rating": 2.6
            },
            {
                "subject": "DBMS",
                "average_score": 64.5,
                "top_scorers_avg": 87.8,
                "difficulty_rating": 2.2
            }
        ],
        "score_distribution": [
            {"range": "0-20", "count": 45},
            {"range": "21-40", "count": 128},
            {"range": "41-60", "count": 342},
            {"range": "61-80", "count": 521},
            {"range": "81-100", "count": 214}
        ]
    }


@router.get("/chatbot/stats")
async def get_chatbot_statistics(
    days: int = Query(30, ge=1, le=365),
    db: Session = Depends(get_db)
):
    """
    Get chatbot usage statistics
    """
    cutoff_date = datetime.now() - timedelta(days=days)
    
    total_queries = db.query(func.count(ChatHistory.id)).filter(
        ChatHistory.created_at >= cutoff_date
    ).scalar() or 0
    
    if total_queries == 0:
        # Return sample data
        return {
            "period": f"Last {days} days",
            "total_queries": 456,
            "unique_sessions": 89,
            "avg_queries_per_session": 5.1,
            "popular_topics": [
                {"topic": "Algorithm Analysis", "count": 78},
                {"topic": "Deadlock", "count": 65},
                {"topic": "Normalization", "count": 52},
                {"topic": "TCP/IP", "count": 48},
                {"topic": "Cache Memory", "count": 43}
            ],
            "query_distribution": {
                "DSA": 125,
                "OS": 98,
                "DBMS": 87,
                "CN": 76,
                "Others": 70
            },
            "avg_response_time": 2.3,
            "user_satisfaction": {
                "5_stars": 234,
                "4_stars": 156,
                "3_stars": 45,
                "2_stars": 15,
                "1_star": 6
            }
        }
    
    return {
        "period": f"Last {days} days",
        "total_queries": total_queries
    }


@router.get("/export")
async def export_analytics(
    format: str = Query("json", pattern="^(json|csv)$"),
    report_type: str = Query("overview", pattern="^(overview|detailed|custom)$"),
    db: Session = Depends(get_db)
):
    """
    Export analytics data in various formats
    
    - **format**: Export format (json or csv)
    - **report_type**: Type of report (overview, detailed, custom)
    """
    return {
        "message": "Export functionality coming soon",
        "format": format,
        "report_type": report_type,
        "download_url": "/api/v1/analytics/download/report_123.json"
    }
