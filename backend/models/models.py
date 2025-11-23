from sqlalchemy import Column, Integer, String, DateTime, Float, Text, ForeignKey, Enum, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from database import Base


class DifficultyLevel(enum.Enum):
    """Question difficulty levels"""
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class Subject(Base):
    """Subject model"""
    __tablename__ = "subjects"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False, index=True)
    code = Column(String(20), unique=True, nullable=False)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    topics = relationship("Topic", back_populates="subject")
    questions = relationship("Question", back_populates="subject")


class Topic(Base):
    """Topic model"""
    __tablename__ = "topics"
    
    id = Column(Integer, primary_key=True, index=True)
    subject_id = Column(Integer, ForeignKey("subjects.id"), nullable=False)
    name = Column(String(200), nullable=False, index=True)
    subtopic = Column(String(200))
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    subject = relationship("Subject", back_populates="topics")
    questions = relationship("Question", back_populates="topic")


class Question(Base):
    """Question model - stores past year GATE questions"""
    __tablename__ = "questions"
    
    id = Column(Integer, primary_key=True, index=True)
    year = Column(Integer, nullable=False, index=True)
    question_number = Column(String(20))
    subject_id = Column(Integer, ForeignKey("subjects.id"), nullable=False)
    topic_id = Column(Integer, ForeignKey("topics.id"), nullable=False)
    
    question_text = Column(Text, nullable=False)
    options = Column(JSON)  # Store as JSON: {"A": "...", "B": "...", ...}
    correct_answer = Column(String(10))
    explanation = Column(Text)
    
    marks = Column(Float, default=1.0)
    negative_marks = Column(Float, default=0.33)
    difficulty = Column(Enum(DifficultyLevel), default=DifficultyLevel.MEDIUM)
    
    # Metadata
    question_type = Column(String(50))  # MCQ, NAT, MSQ
    image_url = Column(String(500))
    reference = Column(Text)  # Reference to textbook chapter/page
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    subject = relationship("Subject", back_populates="questions")
    topic = relationship("Topic", back_populates="questions")


class TopicTrend(Base):
    """Topic trend analysis results"""
    __tablename__ = "topic_trends"
    
    id = Column(Integer, primary_key=True, index=True)
    topic_id = Column(Integer, ForeignKey("topics.id"), nullable=False)
    year = Column(Integer, nullable=False, index=True)
    
    question_count = Column(Integer, default=0)
    total_marks = Column(Float, default=0.0)
    weightage_percentage = Column(Float, default=0.0)
    
    avg_difficulty = Column(Float)
    trend_score = Column(Float)  # ML-predicted importance score
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Prediction(Base):
    """Predictions for upcoming exam"""
    __tablename__ = "predictions"
    
    id = Column(Integer, primary_key=True, index=True)
    topic_id = Column(Integer, ForeignKey("topics.id"), nullable=False)
    target_year = Column(Integer, nullable=False, index=True)
    
    predicted_weightage = Column(Float)
    confidence_score = Column(Float)
    predicted_question_count = Column(Integer)
    
    historical_avg_weightage = Column(Float)
    recent_trend = Column(String(50))  # increasing, decreasing, stable
    
    model_version = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)


class MockTest(Base):
    """Generated mock tests"""
    __tablename__ = "mock_tests"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    
    total_marks = Column(Float, default=100.0)
    duration_minutes = Column(Integer, default=180)
    
    question_distribution = Column(JSON)  # Topic-wise question distribution
    difficulty_distribution = Column(JSON)
    
    is_published = Column(Integer, default=0)  # SQLite doesn't have Boolean
    created_by = Column(String(100))
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class MockTestQuestion(Base):
    """Questions in a mock test"""
    __tablename__ = "mock_test_questions"
    
    id = Column(Integer, primary_key=True, index=True)
    mock_test_id = Column(Integer, ForeignKey("mock_tests.id"), nullable=False)
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)
    
    question_order = Column(Integer, nullable=False)
    section = Column(String(50))  # General Aptitude, Technical, etc.
    
    created_at = Column(DateTime, default=datetime.utcnow)


class ChatHistory(Base):
    """Chat history for RAG chatbot"""
    __tablename__ = "chat_history"
    
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String(100), nullable=False, index=True)
    
    user_query = Column(Text, nullable=False)
    bot_response = Column(Text, nullable=False)
    
    retrieved_sources = Column(JSON)  # List of source documents used
    confidence_score = Column(Float)
    
    created_at = Column(DateTime, default=datetime.utcnow)
