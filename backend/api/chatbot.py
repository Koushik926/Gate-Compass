from fastapi import APIRouter, Depends, HTTPException, Body, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel, Field
from datetime import datetime
import sys
sys.path.append('..')
from database import get_db
from models.models import ChatHistory

router = APIRouter()


# Pydantic models
class ChatMessage(BaseModel):
    role: str  # "user" or "assistant"
    content: str
    timestamp: datetime = Field(default_factory=datetime.now)


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=5, max_length=2000)
    session_id: Optional[str] = None
    include_sources: bool = True
    subject_context: Optional[str] = None


class ChatResponse(BaseModel):
    answer: str
    sources: List[dict] = []
    session_id: str
    confidence: float
    related_topics: List[str] = []


class ChatHistoryResponse(BaseModel):
    id: int
    session_id: str
    question: str
    answer: str
    created_at: datetime
    
    class Config:
        from_attributes = True


@router.post("/ask", response_model=ChatResponse)
async def ask_question(
    request: ChatRequest = Body(...),
    db: Session = Depends(get_db)
):
    """
    Ask a question to the GATE preparation chatbot
    
    The chatbot uses RAG (Retrieval Augmented Generation) to:
    1. Search through standard textbook content
    2. Retrieve relevant context
    3. Generate accurate, citation-backed answers
    
    - **question**: Your question about GATE CSE topics
    - **session_id**: Optional session ID for conversation continuity
    - **include_sources**: Whether to include source references
    - **subject_context**: Optional subject filter (e.g., "DSA", "OS")
    """
    
    # For now, return a sample response
    # In production, this would call the GATEChatbot RAG system
    
    session_id = request.session_id or f"session_{datetime.now().timestamp()}"
    
    # Save to chat history
    chat_history = ChatHistory(
        session_id=session_id,
        user_query=request.question,
        bot_response="This is a sample answer. In production, this would use the RAG chatbot.",
        retrieved_sources=[],
        confidence_score=0.85
    )
    
    try:
        db.add(chat_history)
        db.commit()
    except Exception as e:
        # If database fails, still return response
        pass
    
    # Sample response based on question keywords
    if "complexity" in request.question.lower() or "time" in request.question.lower():
        answer = """
**Time Complexity Analysis:**

Time complexity describes how the runtime of an algorithm grows with input size. 

**Common Complexities:**
- **O(1)** - Constant time: Array access, hash table lookup
- **O(log n)** - Logarithmic: Binary search, balanced tree operations
- **O(n)** - Linear: Single loop through array
- **O(n log n)** - Linearithmic: Merge sort, quick sort (average)
- **O(n²)** - Quadratic: Nested loops, bubble sort
- **O(2ⁿ)** - Exponential: Recursive fibonacci, subset generation

**Analysis Methods:**
1. Count basic operations
2. Express as function of input size (n)
3. Keep fastest-growing term
4. Drop constants

**Example:** For a loop from 1 to n with O(1) operations inside:
- Total operations = n × 1 = n
- Time complexity = O(n)
"""
        sources = [
            {
                "title": "Introduction to Algorithms (CLRS)",
                "chapter": "3. Growth of Functions",
                "page": "43-52",
                "relevance": 0.95
            },
            {
                "title": "Data Structures and Algorithms - Cormen",
                "section": "Asymptotic Notation",
                "relevance": 0.88
            }
        ]
        related_topics = ["Big-O Notation", "Algorithm Analysis", "Space Complexity", "Recurrence Relations"]
    
    elif "deadlock" in request.question.lower():
        answer = """
**Deadlock in Operating Systems:**

A deadlock is a situation where a set of processes are blocked because each process is holding a resource and waiting for another resource held by another process.

**Four Necessary Conditions (Coffman Conditions):**
1. **Mutual Exclusion**: Resources cannot be shared
2. **Hold and Wait**: Process holds resources while waiting for others
3. **No Preemption**: Resources cannot be forcibly taken
4. **Circular Wait**: Circular chain of processes waiting for resources

**Prevention Strategies:**
- Break one of the four conditions
- Resource ordering (prevent circular wait)
- Require all resources at once (prevent hold and wait)

**Avoidance:**
- Banker's Algorithm: Ensure system stays in safe state
- Resource allocation graph

**Detection & Recovery:**
- Periodically check for cycles
- Kill processes or preempt resources if deadlock detected
"""
        sources = [
            {
                "title": "Operating System Concepts (Silberschatz)",
                "chapter": "7. Deadlocks",
                "page": "289-320",
                "relevance": 0.97
            }
        ]
        related_topics = ["Process Synchronization", "Banker's Algorithm", "Resource Allocation", "Semaphores"]
    
    elif "normal" in request.question.lower() and "form" in request.question.lower():
        answer = """
**Database Normalization:**

Normalization is the process of organizing database schema to minimize redundancy and dependency.

**Normal Forms:**

**1NF (First Normal Form):**
- Each cell contains atomic (indivisible) values
- Each column has unique name
- No repeating groups

**2NF (Second Normal Form):**
- Must be in 1NF
- No partial dependencies (all non-key attributes fully dependent on primary key)

**3NF (Third Normal Form):**
- Must be in 2NF
- No transitive dependencies (non-key attributes don't depend on other non-key attributes)

**BCNF (Boyce-Codd Normal Form):**
- Stricter version of 3NF
- Every determinant must be a candidate key

**Example:**
```
Unnormalized: [StudentID, StudentName, Course1, Course2, Course3]
1NF: [StudentID, StudentName, Course]
2NF/3NF: [Students: (StudentID, StudentName)] + [Enrollments: (StudentID, CourseID)]
```
"""
        sources = [
            {
                "title": "Database System Concepts (Korth)",
                "chapter": "8. Database Design",
                "page": "355-385",
                "relevance": 0.93
            }
        ]
        related_topics = ["Functional Dependencies", "Keys", "Decomposition", "BCNF"]
    
    else:
        answer = f"""
I understand you're asking about: "{request.question}"

Based on GATE CSE syllabus, here's a structured answer:

**Key Concepts:**
This topic is part of {request.subject_context or 'core Computer Science'} curriculum.

**Important Points:**
1. Understand the fundamental definitions
2. Practice previous year GATE questions
3. Focus on problem-solving techniques
4. Review standard textbook chapters

**For GATE Preparation:**
- Expected weightage: 2-3 questions
- Difficulty level: Medium to High
- Related concepts you should study together

Would you like me to elaborate on any specific aspect?
"""
        sources = [
            {
                "title": "Standard Reference Textbook",
                "section": "Relevant Chapter",
                "relevance": 0.75
            }
        ]
        related_topics = ["Related Topic 1", "Related Topic 2", "Practice Questions"]
    
    return ChatResponse(
        answer=answer.strip(),
        sources=sources if request.include_sources else [],
        session_id=session_id,
        confidence=0.85,
        related_topics=related_topics
    )


@router.get("/history", response_model=List[ChatHistoryResponse])
async def get_chat_history(
    session_id: Optional[str] = Query(None),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """
    Get chat history for a session or all sessions
    
    - **session_id**: Optional filter by session
    - **limit**: Maximum number of messages to return
    """
    query = db.query(ChatHistory)
    
    if session_id:
        query = query.filter(ChatHistory.session_id == session_id)
    
    history = query.order_by(ChatHistory.created_at.desc()).limit(limit).all()
    
    if not history:
        return []
    
    return [
        ChatHistoryResponse(
            id=h.id,
            session_id=h.session_id,
            question=h.question,
            answer=h.answer,
            created_at=h.created_at
        )
        for h in history
    ]


@router.delete("/history/{session_id}")
async def delete_chat_history(
    session_id: str,
    db: Session = Depends(get_db)
):
    """
    Delete chat history for a specific session
    """
    deleted = db.query(ChatHistory).filter(
        ChatHistory.session_id == session_id
    ).delete()
    
    db.commit()
    
    return {
        "message": f"Deleted {deleted} messages from session {session_id}",
        "deleted_count": deleted
    }


@router.post("/feedback")
async def submit_feedback(
    chat_id: int = Body(...),
    rating: int = Body(..., ge=1, le=5),
    feedback_text: Optional[str] = Body(None),
    db: Session = Depends(get_db)
):
    """
    Submit feedback for a chatbot response
    
    - **chat_id**: ID of the chat message
    - **rating**: Rating from 1-5
    - **feedback_text**: Optional detailed feedback
    """
    chat = db.query(ChatHistory).filter(ChatHistory.id == chat_id).first()
    
    if not chat:
        raise HTTPException(status_code=404, detail="Chat message not found")
    
    # Update metadata with feedback
    metadata = chat.metadata or {}
    metadata["rating"] = rating
    metadata["feedback"] = feedback_text
    metadata["feedback_timestamp"] = datetime.now().isoformat()
    
    chat.metadata = metadata
    
    try:
        db.commit()
        return {
            "message": "Feedback submitted successfully",
            "chat_id": chat_id,
            "rating": rating
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to save feedback")


@router.get("/suggestions")
async def get_question_suggestions(
    topic: Optional[str] = Query(None),
    difficulty: Optional[str] = Query(None)
):
    """
    Get suggested questions to ask the chatbot
    """
    suggestions = [
        {
            "category": "Algorithms",
            "questions": [
                "Explain the difference between BFS and DFS",
                "How does Dijkstra's algorithm work?",
                "What is dynamic programming with examples?",
                "Explain time complexity of merge sort"
            ]
        },
        {
            "category": "Operating Systems",
            "questions": [
                "What are the conditions for deadlock?",
                "Explain paging vs segmentation",
                "How does the banker's algorithm work?",
                "What is thrashing in virtual memory?"
            ]
        },
        {
            "category": "Database Systems",
            "questions": [
                "Explain database normalization with examples",
                "What is ACID in database transactions?",
                "Difference between B-tree and B+ tree",
                "How does indexing improve query performance?"
            ]
        },
        {
            "category": "Computer Networks",
            "questions": [
                "Explain TCP 3-way handshake",
                "What is the difference between TCP and UDP?",
                "How does DNS resolution work?",
                "Explain IP addressing and subnetting"
            ]
        }
    ]
    
    if topic:
        suggestions = [s for s in suggestions if topic.lower() in s["category"].lower()]
    
    return {"suggestions": suggestions}
