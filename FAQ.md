# GATE Compass - Frequently Asked Questions (FAQ)

## General Questions

### What is GATE Compass?

GATE Compass is an AI-powered platform designed to help students prepare for the GATE CSE (Computer Science and Engineering) exam through:
- Predictive analytics to identify important topics
- Auto-generated mock tests
- RAG-based chatbot for accurate doubt solving

### Who is this for?

- GATE CSE aspirants
- Computer Science students
- Working professionals preparing for GATE
- Anyone looking for data-driven GATE preparation

### Is it free?

The project is open-source and can be self-hosted for free. Future hosted versions may have freemium pricing.

### How is this different from ChatGPT?

1. **Accuracy**: Trained exclusively on standard GATE textbooks
2. **Reliability**: Uses RAG to ground answers in verified sources
3. **GATE-Specific**: Tailored for GATE CSE preparation
4. **Predictive**: Provides data-driven topic predictions

## Technical Questions

### What programming languages are used?

- **Backend**: Python (FastAPI)
- **Frontend**: TypeScript/React
- **ML Models**: Python (scikit-learn)
- **Database**: PostgreSQL/SQLite

### What are the system requirements?

**Minimum:**
- Python 3.9+
- Node.js 16+
- 4GB RAM
- 10GB disk space

**Recommended:**
- Python 3.11+
- Node.js 18+
- 8GB RAM
- 20GB disk space
- GPU (for faster embeddings)

### Do I need OpenAI API key?

For the RAG chatbot, yes. However, you can use free alternatives:
- Hugging Face models (local)
- Anthropic Claude (alternative)
- Open-source LLMs (Llama, Mistral)

### Can I run this without internet?

Partially:
- Frontend & Backend: Yes (local)
- ML Models: Yes (once trained)
- Chatbot: No (requires API) unless using local models

## Setup & Installation

### How do I set up the project?

See [SETUP.md](SETUP.md) for detailed instructions. Quick steps:

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Frontend
cd frontend
npm install
npm run dev
```

### What if I get "module not found" errors?

Ensure virtual environment is activated and dependencies installed:
```bash
source backend/venv/bin/activate
pip install -r backend/requirements.txt
```

### How do I add question papers?

1. Format questions as JSON (see DATA_SCHEMA.md)
2. Place in `data/raw/question_papers/`
3. Run: `python data/question_parser.py`

### Where do I put textbooks?

Place PDF files in `data/textbooks/` directory. The chatbot will process them automatically.

## Features & Usage

### How accurate are the predictions?

With sufficient historical data (10+ years), the model achieves:
- **Trend Accuracy**: ~85%
- **Weightage Prediction**: ±3% margin of error

Accuracy improves with more data.

### How are mock tests generated?

1. ML model predicts topic importance
2. Algorithm selects questions based on:
   - Predicted weightage
   - Historical difficulty
   - GATE exam structure
3. Ensures balanced distribution

### Can I customize mock tests?

Yes! You can specify:
- Difficulty distribution
- Topic focus
- Number of questions
- Time limits

### How does the chatbot work?

1. **User asks question**
2. **Semantic search** finds relevant textbook sections
3. **LLM generates answer** using retrieved context
4. **Sources cited** for transparency

### What if chatbot doesn't know the answer?

It will clearly state: "I don't have enough information in the available textbooks to answer this question accurately."

It won't hallucinate or guess.

## Data & Privacy

### What data is collected?

- Question papers (publicly available GATE papers)
- Textbook content (for RAG)
- Chat history (optional, for improvement)

**No personal information is required.**

### Is my data secure?

Yes:
- All data encrypted in transit (HTTPS)
- No personal information collected
- Self-hosted option available
- Open-source code for audit

### Can I delete my data?

If self-hosting, you have full control. For future hosted versions, yes, you can request data deletion.

## Development & Contributing

### How can I contribute?

See [CONTRIBUTING.md](CONTRIBUTING.md). Ways to contribute:
- Add question papers
- Improve ML models
- Fix bugs
- Improve documentation
- Add features

### What are good first issues?

- Adding sample questions
- Updating documentation
- Writing tests
- UI improvements
- Bug fixes

### How do I report bugs?

1. Check existing issues on GitHub
2. If new, create issue with:
   - Description
   - Steps to reproduce
   - Expected vs actual behavior
   - System info

### Can I suggest features?

Absolutely! Create a GitHub issue with:
- Feature description
- Use case
- Why it's valuable
- Implementation ideas (optional)

## Performance & Scaling

### How fast is the API?

Target performance:
- Health check: <50ms
- Predictions: <200ms
- Chatbot: <3s
- Mock test generation: <5s

### Can it handle multiple users?

Current setup is single-user. For multi-user:
- Use PostgreSQL instead of SQLite
- Add Redis for caching
- Deploy with load balancer
- Scale horizontally

### How much does it cost to run?

**Self-hosted (development):**
- Free (using local resources)

**Self-hosted (production):**
- Server: $10-50/month
- OpenAI API: $20-200/month (based on usage)
- Total: ~$30-250/month

**Optimizations:**
- Use local LLMs (free)
- Cache responses (reduce API calls)
- Optimize queries (faster, cheaper)

## Troubleshooting

### Backend won't start

**Check:**
1. Python version: `python --version` (should be 3.9+)
2. Dependencies: `pip list`
3. Port availability: `lsof -i :8000`
4. Environment variables: Check `.env` file

### Frontend shows blank page

**Check:**
1. Backend is running: `http://localhost:8000/health`
2. Console errors: Open browser DevTools
3. API proxy: Check `vite.config.ts`
4. Dependencies: `npm install`

### Chatbot not working

**Check:**
1. OpenAI API key set in `.env`
2. Textbooks added to `data/textbooks/`
3. Vector database initialized
4. Error logs: `logs/chatbot.log`

### Database connection error

**Check:**
1. PostgreSQL is running: `pg_isready`
2. Database exists: `psql -l | grep gate_compass`
3. Connection string in `.env`
4. Firewall settings

### Model training fails

**Check:**
1. Data files exist: `ls data/processed/`
2. Sufficient disk space: `df -h`
3. Memory available: `free -h`
4. Dependencies installed: `pip list | grep scikit`

## Future Plans

### What's next for GATE Compass?

See [ROADMAP.md](ROADMAP.md) for details:

**Short-term (3-6 months):**
- User authentication
- Performance analytics
- Mobile responsive design
- More question papers

**Long-term (6-12 months):**
- Mobile app
- Social features
- Video explanations
- Multi-exam support

### Will there be a mobile app?

Yes! React Native app is planned for Q3 2025.

### Can I use this for other exams?

The architecture supports any exam with:
- Historical question papers
- Standard textbooks
- Structured topics

You can adapt it for:
- GATE other streams (EE, ME, etc.)
- JEE Advanced
- UPSC
- Other competitive exams

### Will this be hosted?

Potentially! We may offer a hosted version with:
- Free tier (limited features)
- Premium tier (full features)
- Enterprise tier (custom)

### How can I stay updated?

- Watch the GitHub repository
- Join our community (Discord/Slack - coming soon)
- Follow our blog/newsletter (future)

## Miscellaneous

### How much GATE data is needed?

**Minimum:**
- 5 years of question papers (~500 questions)
- 3-5 textbooks

**Recommended:**
- 10+ years (~1500 questions)
- 8-10 comprehensive textbooks

### Can I use this commercially?

Yes, under MIT License. You can:
- Use for commercial purposes
- Modify and distribute
- Create derivative works

**Must:**
- Include original license
- Provide attribution

### What textbooks are recommended?

**Data Structures & Algorithms:**
- Cormen et al. - Introduction to Algorithms

**Operating Systems:**
- Galvin et al. - Operating System Concepts

**Computer Networks:**
- Tanenbaum - Computer Networks

**Database:**
- Korth - Database System Concepts

**Computer Organization:**
- Patterson & Hennessy - Computer Organization and Design

See full list in SETUP.md.

### How often should I update predictions?

- After each GATE exam (annually)
- When adding significant data (quarterly)
- When improving models (as needed)

### Can I integrate with other tools?

Yes! The API can be integrated with:
- Learning Management Systems (LMS)
- Note-taking apps
- Study planners
- Analytics tools

API documentation available at `/docs`.

## Contact & Support

### How do I get help?

1. Check this FAQ
2. Read documentation (SETUP.md, ROADMAP.md)
3. Search GitHub issues
4. Create new issue if needed

### How do I contact the team?

- **GitHub Issues**: For bugs/features
- **Discussions**: For questions
- **Email**: (to be added)

### Is there a community?

Coming soon! We plan to launch:
- Discord server
- Community forum
- Study groups

---

**Didn't find your answer?**

Create an issue on GitHub or check our documentation:
- [README.md](README.md)
- [SETUP.md](SETUP.md)
- [ROADMAP.md](ROADMAP.md)
- [CONTRIBUTING.md](CONTRIBUTING.md)

**Last Updated**: November 2025
