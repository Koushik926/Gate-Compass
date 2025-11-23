#!/bin/bash

# GATE Compass - Quick Start Script
# This script helps you set up the project quickly

echo "=================================="
echo "  GATE Compass - Quick Start"
echo "=================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check Python
echo -e "${YELLOW}Checking Python installation...${NC}"
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo -e "${GREEN}✓ Found: $PYTHON_VERSION${NC}"
else
    echo -e "${RED}✗ Python 3 is required but not installed${NC}"
    exit 1
fi

# Check Node.js
echo -e "${YELLOW}Checking Node.js installation...${NC}"
if command -v node &> /dev/null; then
    NODE_VERSION=$(node --version)
    echo -e "${GREEN}✓ Found: Node.js $NODE_VERSION${NC}"
else
    echo -e "${RED}✗ Node.js is required but not installed${NC}"
    exit 1
fi

echo ""
echo "=================================="
echo "  Step 1: Backend Setup"
echo "=================================="
echo ""

# Backend setup
cd backend

echo -e "${YELLOW}Creating Python virtual environment...${NC}"
python3 -m venv venv

echo -e "${YELLOW}Activating virtual environment...${NC}"
source venv/bin/activate

echo -e "${YELLOW}Installing backend dependencies...${NC}"
pip install --upgrade pip
pip install -r requirements.txt

echo -e "${YELLOW}Setting up environment variables...${NC}"
if [ ! -f .env ]; then
    cp .env.example .env
    echo -e "${YELLOW}⚠ Please edit backend/.env and add your OpenAI API key${NC}"
fi

echo -e "${GREEN}✓ Backend setup complete${NC}"

cd ..

echo ""
echo "=================================="
echo "  Step 2: Frontend Setup"
echo "=================================="
echo ""

# Frontend setup
cd frontend

echo -e "${YELLOW}Installing frontend dependencies...${NC}"
npm install

echo -e "${GREEN}✓ Frontend setup complete${NC}"

cd ..

echo ""
echo "=================================="
echo "  Step 3: Data Preparation"
echo "=================================="
echo ""

# Create sample data
cd data

echo -e "${YELLOW}Creating sample data...${NC}"
python3 question_parser.py

echo -e "${GREEN}✓ Sample data created${NC}"

cd ..

echo ""
echo "=================================="
echo "  Setup Complete!"
echo "=================================="
echo ""
echo -e "${GREEN}Next steps:${NC}"
echo ""
echo "1. Configure your API keys in backend/.env:"
echo "   ${YELLOW}nano backend/.env${NC}"
echo ""
echo "2. Add GATE textbooks (PDFs) to:"
echo "   ${YELLOW}data/textbooks/${NC}"
echo ""
echo "3. Start the backend server:"
echo "   ${YELLOW}cd backend${NC}"
echo "   ${YELLOW}source venv/bin/activate${NC}"
echo "   ${YELLOW}uvicorn main:app --reload${NC}"
echo ""
echo "4. In a new terminal, start the frontend:"
echo "   ${YELLOW}cd frontend${NC}"
echo "   ${YELLOW}npm run dev${NC}"
echo ""
echo "5. Visit: ${GREEN}http://localhost:3000${NC}"
echo ""
echo "For detailed instructions, see SETUP.md"
echo ""
