#!/usr/bin/env python3
"""
Setup Verification Script for GATE Compass

This script checks if your development environment is properly configured.
Run this before starting the application.

Usage:
    python verify_setup.py
"""

import sys
import os
from pathlib import Path


def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)


def print_success(text):
    """Print success message"""
    print(f"  ✓ {text}")


def print_error(text):
    """Print error message"""
    print(f"  ✗ {text}")


def print_warning(text):
    """Print warning message"""
    print(f"  ⚠ {text}")


def check_python_version():
    """Check Python version"""
    print_header("Checking Python Version")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 9:
        print_success(f"Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print_error(f"Python {version.major}.{version.minor}.{version.micro} (Need 3.9+)")
        return False


def check_dependencies():
    """Check if required Python packages are installed"""
    print_header("Checking Python Dependencies")
    
    required_packages = [
        "fastapi",
        "uvicorn",
        "sqlalchemy",
        "pydantic",
        "pydantic_settings",
    ]
    
    missing = []
    for package in required_packages:
        try:
            __import__(package)
            print_success(f"{package} installed")
        except ImportError:
            print_error(f"{package} NOT installed")
            missing.append(package)
    
    if missing:
        print_warning("Run: pip install -r requirements.txt")
        return False
    return True


def check_file_structure():
    """Check if required files and directories exist"""
    print_header("Checking File Structure")
    
    base_path = Path(__file__).parent
    
    required_paths = [
        ("backend/main.py", "file"),
        ("backend/database.py", "file"),
        ("backend/models/models.py", "file"),
        ("backend/api/__init__.py", "file"),
        ("backend/api/predictions.py", "file"),
        ("backend/api/mock_tests.py", "file"),
        ("backend/api/chatbot.py", "file"),
        ("backend/api/analytics.py", "file"),
        ("backend/init_db.py", "file"),
        ("backend/.env", "file"),
        ("backend/requirements.txt", "file"),
        ("data/raw/question_papers", "dir"),
        ("rag_chatbot/textbooks", "dir"),
        ("ml_models", "dir"),
    ]
    
    all_exist = True
    for path, path_type in required_paths:
        full_path = base_path / path
        if path_type == "file":
            if full_path.is_file():
                print_success(f"{path}")
            else:
                print_error(f"{path} NOT FOUND")
                all_exist = False
        else:  # directory
            if full_path.is_dir():
                print_success(f"{path}/")
            else:
                print_error(f"{path}/ NOT FOUND")
                all_exist = False
    
    return all_exist


def check_database():
    """Check if database can be initialized"""
    print_header("Checking Database")
    
    try:
        sys.path.insert(0, str(Path(__file__).parent))
        from backend.database import engine, Base
        
        # Try to connect
        with engine.connect() as conn:
            print_success("Database connection successful")
        
        # Check if tables exist
        from sqlalchemy import inspect
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        
        if tables:
            print_success(f"Found {len(tables)} tables in database")
            for table in tables:
                print(f"    • {table}")
        else:
            print_warning("No tables found. Run: python backend/init_db.py")
        
        return True
    except Exception as e:
        print_error(f"Database check failed: {str(e)}")
        print_warning("Make sure to run: python backend/init_db.py")
        return False


def check_sample_data():
    """Check if sample data exists"""
    print_header("Checking Sample Data")
    
    base_path = Path(__file__).parent
    
    # Check question papers
    question_papers = list((base_path / "data/raw/question_papers").glob("*.json"))
    if question_papers:
        print_success(f"Found {len(question_papers)} question paper files")
        for qp in question_papers:
            print(f"    • {qp.name}")
    else:
        print_warning("No question paper JSON files found")
    
    # Check textbooks
    textbooks = list((base_path / "rag_chatbot/textbooks").glob("*.md"))
    if textbooks:
        print_success(f"Found {len(textbooks)} textbook files")
        for tb in textbooks:
            print(f"    • {tb.name}")
    else:
        print_warning("No textbook markdown files found")
    
    return len(question_papers) > 0 or len(textbooks) > 0


def check_env_file():
    """Check environment configuration"""
    print_header("Checking Environment Configuration")
    
    env_path = Path(__file__).parent / "backend/.env"
    
    if env_path.exists():
        print_success(".env file exists")
        
        # Check critical variables
        with open(env_path) as f:
            content = f.read()
            
            if "DATABASE_URL" in content:
                print_success("DATABASE_URL configured")
            else:
                print_warning("DATABASE_URL not found in .env")
            
            if "OPENAI_API_KEY" in content:
                if "sk-your-key-here" not in content and "your-" not in content:
                    print_success("OPENAI_API_KEY configured")
                else:
                    print_warning("OPENAI_API_KEY needs to be set (required for production chatbot)")
            else:
                print_warning("OPENAI_API_KEY not found")
        
        return True
    else:
        print_error(".env file NOT found")
        print_warning("Copy backend/.env.example to backend/.env")
        return False


def check_node_setup():
    """Check if Node.js and frontend are set up"""
    print_header("Checking Frontend Setup")
    
    import subprocess
    
    try:
        # Check Node.js
        result = subprocess.run(
            ["node", "--version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            version = result.stdout.strip()
            print_success(f"Node.js {version}")
        else:
            print_error("Node.js not found")
            return False
    except FileNotFoundError:
        print_error("Node.js not installed")
        print_warning("Install from: https://nodejs.org/")
        return False
    except Exception as e:
        print_warning(f"Could not check Node.js: {e}")
    
    # Check if node_modules exists
    frontend_path = Path(__file__).parent / "frontend"
    if (frontend_path / "node_modules").exists():
        print_success("Frontend dependencies installed")
        return True
    else:
        print_warning("Frontend dependencies not installed")
        print_warning("Run: cd frontend && npm install")
        return False


def print_summary(results):
    """Print summary of checks"""
    print_header("Summary")
    
    total = len(results)
    passed = sum(results.values())
    
    if passed == total:
        print_success(f"All checks passed! ({passed}/{total})")
        print("\n🚀 You're ready to start the application!")
        print("\nNext steps:")
        print("  1. Start backend:  cd backend && uvicorn main:app --reload")
        print("  2. Start frontend: cd frontend && npm run dev")
        print("  3. Visit: http://localhost:8000/docs (API)")
        print("  4. Visit: http://localhost:3000 (App)")
    else:
        print_warning(f"Some checks failed ({passed}/{total} passed)")
        print("\nFailed checks:")
        for check, result in results.items():
            if not result:
                print(f"  ✗ {check}")
        print("\nPlease fix the issues above before running the application.")


def main():
    """Run all checks"""
    print("\n" + "=" * 60)
    print("  GATE Compass - Setup Verification")
    print("=" * 60)
    
    results = {
        "Python Version": check_python_version(),
        "Python Dependencies": check_dependencies(),
        "File Structure": check_file_structure(),
        "Database": check_database(),
        "Sample Data": check_sample_data(),
        "Environment Config": check_env_file(),
        "Frontend Setup": check_node_setup(),
    }
    
    print_summary(results)
    
    # Exit with appropriate code
    if all(results.values()):
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
