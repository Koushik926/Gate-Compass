# Contributing to GATE Compass

Thank you for your interest in contributing to GATE Compass! This document provides guidelines for contributing to the project.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them learn
- Focus on constructive feedback
- Respect different viewpoints and experiences

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in Issues
2. If not, create a new issue with:
   - Clear, descriptive title
   - Steps to reproduce
   - Expected vs actual behavior
   - Screenshots if applicable
   - Environment details (OS, Python version, etc.)

### Suggesting Features

1. Check existing feature requests
2. Create a new issue with:
   - Clear description of the feature
   - Use cases and benefits
   - Possible implementation approach
   - Mockups or examples if applicable

### Code Contributions

#### Setup Development Environment

1. Fork the repository
2. Clone your fork
3. Follow SETUP.md for local setup
4. Create a new branch: `git checkout -b feature/your-feature-name`

#### Code Style

**Python:**
- Follow PEP 8
- Use type hints
- Write docstrings for functions and classes
- Maximum line length: 100 characters

**TypeScript/React:**
- Follow Airbnb style guide
- Use functional components with hooks
- Use TypeScript for type safety
- Write meaningful component names

#### Testing

- Write unit tests for new features
- Ensure all tests pass: `pytest` (backend), `npm test` (frontend)
- Aim for >80% code coverage

#### Commit Messages

Format:
```
type(scope): brief description

Detailed description if needed

Fixes #issue_number
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting, missing semicolons, etc.
- `refactor`: Code restructuring
- `test`: Adding tests
- `chore`: Maintenance tasks

Example:
```
feat(chatbot): add source citation in responses

- Added metadata extraction from retrieved documents
- Display source textbook and page number
- Improved answer confidence scoring

Fixes #42
```

#### Pull Request Process

1. Update documentation if needed
2. Add tests for new functionality
3. Ensure all tests pass
4. Update CHANGELOG.md
5. Submit PR with clear description:
   - What changed
   - Why it changed
   - How to test it
   - Screenshots if UI changes

6. Request review from maintainers
7. Address review feedback
8. Once approved, maintainers will merge

### Documentation

- Keep README.md up to date
- Update SETUP.md for setup changes
- Add inline comments for complex logic
- Write clear API documentation

### Data Contributions

#### Question Papers
- Ensure proper formatting (JSON structure)
- Include complete metadata (year, subject, topic)
- Verify accuracy of answers
- Add explanations where possible

#### Textbooks
- Ensure you have rights to share
- Use high-quality PDFs
- Include proper metadata

## Development Workflow

1. **Pick an issue** or create one
2. **Comment** that you're working on it
3. **Create a branch** from `main`
4. **Write code** following guidelines
5. **Test thoroughly**
6. **Submit PR** with description
7. **Address feedback**
8. **Celebrate** when merged! 🎉

## Project Structure

```
backend/          # FastAPI backend
  api/           # API routes
  models/        # Database models
  services/      # Business logic
  utils/         # Utility functions
  
frontend/        # React frontend
  src/
    components/  # Reusable components
    pages/       # Page components
    services/    # API services
    
ml_models/       # Machine learning
  trend_analysis.py
  mock_test_generator.py
  
rag_chatbot/     # RAG chatbot
  chatbot.py
  
data/            # Data storage
```

## Areas for Contribution

### High Priority
- [ ] More question papers (2010-2024)
- [ ] Textbook corpus expansion
- [ ] Model accuracy improvement
- [ ] UI/UX enhancements
- [ ] Test coverage increase

### Medium Priority
- [ ] Additional features (user profiles, progress tracking)
- [ ] Performance optimization
- [ ] Mobile responsiveness
- [ ] Documentation improvements

### Good First Issues
- [ ] Add sample test cases
- [ ] Improve error messages
- [ ] Update documentation
- [ ] Fix UI bugs
- [ ] Add validation

## Questions?

- Open an issue for questions
- Join discussions in existing issues
- Contact maintainers

## Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Mentioned in release notes
- Credited in documentation

Thank you for contributing to GATE Compass! 🚀
