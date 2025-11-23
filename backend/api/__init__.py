# API Routes Module

from .predictions import router as predictions_router
from .mock_tests import router as mock_tests_router
from .chatbot import router as chatbot_router
from .analytics import router as analytics_router
from .questions import router as questions_router

__all__ = [
    'predictions_router',
    'mock_tests_router',
    'chatbot_router',
    'analytics_router',
    'questions_router'
]
