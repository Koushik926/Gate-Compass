# Troubleshooting Guide

Common issues and solutions for GATE Compass.

## Table of Contents
1. [Backend Issues](#backend-issues)
2. [Frontend Issues](#frontend-issues)
3. [Database Issues](#database-issues)
4. [Dependency Issues](#dependency-issues)
5. [General Issues](#general-issues)

---

## Backend Issues

### Issue: "Module not found" errors

**Error**: `ModuleNotFoundError: No module named 'fastapi'` (or any other module)

**Solution**:
```bash
# Make sure virtual environment is activated
cd backend
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate  # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: Port 8000 already in use

**Error**: `[Errno 48] Address already in use`

**Solution**:
```bash
# Find process using port 8000
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Kill the process
kill -9 <PID>  # macOS/Linux
taskkill /PID <PID> /F  # Windows

# Or use a different port
uvicorn main:app --reload --port 8001
```

### Issue: Database connection errors

**Error**: `sqlalchemy.exc.OperationalError: unable to open database file`

**Solution**:
```bash
# Make sure you're in the backend directory
cd backend

# Remove old database and recreate
rm gate_compass.db
python init_db.py
```

### Issue: Import errors with local modules

**Error**: `ModuleNotFoundError: No module named 'database'`

**Solution**:
```bash
# Make sure you're running from the backend directory
cd backend
python main.py

# Or use:
python -m uvicorn main:app --reload
```

---

## Frontend Issues

### Issue: "Cannot find module 'react'"

**Error**: `Cannot find module 'react' or its corresponding type declarations`

**Solution**:
```bash
cd frontend

# Remove node_modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Or try:
npm install --legacy-peer-deps
```

### Issue: Port 3000/5173 already in use

**Error**: `Port 5173 is in use`

**Solution**:
```bash
# Kill process using the port
lsof -i :5173  # macOS/Linux
kill -9 <PID>

# Or specify different port
npm run dev -- --port 3001
```

### Issue: Blank white screen

**Solution**:
1. Check browser console for errors (F12)
2. Make sure backend is running on port 8000
3. Clear browser cache and reload (Ctrl+Shift+R)
4. Check CORS settings in backend

### Issue: API calls failing

**Error**: Network errors or 404 on API calls

**Solution**:
1. Verify backend is running: http://localhost:8000/docs
2. Check frontend is calling correct URL
3. Check browser console for CORS errors
4. Verify CORS_ORIGINS in backend/.env includes your frontend URL

---

## Database Issues

### Issue: Tables not created

**Solution**:
```bash
cd backend
source venv/bin/activate
python init_db.py
```

### Issue: Database locked

**Error**: `database is locked`

**Solution**:
```bash
# Stop all running processes
# Remove database and recreate
cd backend
rm gate_compass.db
python init_db.py
```

### Issue: Migration errors

**Solution**:
```bash
# For fresh start
cd backend
rm gate_compass.db
python init_db.py
```

---

## Dependency Issues

### Issue: pip install failing

**Error**: Various errors during `pip install`

**Solution**:
```bash
# Upgrade pip first
pip install --upgrade pip

# Try installing with verbose output
pip install -r requirements.txt -v

# If specific package fails, install it separately
pip install <package-name> --upgrade
```

### Issue: Python version mismatch

**Error**: `Python 3.9+ required`

**Solution**:
```bash
# Check Python version
python3 --version

# If too old, install newer Python
# Then create venv with specific version
python3.9 -m venv venv
```

### Issue: npm install failing

**Solution**:
```bash
cd frontend

# Clear npm cache
npm cache clean --force

# Remove node_modules
rm -rf node_modules package-lock.json

# Try legacy peer deps
npm install --legacy-peer-deps

# Or use specific Node version
nvm use 16  # if using nvm
npm install
```

---

## General Issues

### Issue: Virtual environment not activating

**Symptoms**: Commands not found, wrong Python version

**Solution**:
```bash
# Make sure you're in the right directory
cd backend

# Recreate virtual environment
rm -rf venv
python3 -m venv venv

# Activate properly
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate  # Windows

# Verify it worked
which python  # Should point to venv/bin/python
python --version
```

### Issue: File permissions

**Error**: `Permission denied`

**Solution**:
```bash
# Make scripts executable (macOS/Linux)
chmod +x start.sh
chmod +x verify_setup.py

# Or run with python
python verify_setup.py
```

### Issue: Environment variables not loading

**Solution**:
```bash
# Check .env file exists
cd backend
ls -la .env

# Verify format (no quotes, spaces around =)
# Correct: DATABASE_URL=sqlite:///./gate_compass.db
# Wrong: DATABASE_URL = "sqlite:///./gate_compass.db"

# Test loading
python -c "from database import settings; print(settings.DATABASE_URL)"
```

### Issue: Slow performance

**Solutions**:
1. Check if running in development mode (expected to be slower)
2. Reduce logging: Set `LOG_LEVEL=WARNING` in .env
3. Disable SQL echo: In database.py, set `echo=False`
4. Close other applications
5. Check CPU/memory usage

### Issue: API docs not showing

**Solution**:
```bash
# Make sure backend is running
curl http://localhost:8000/health

# Should return: {"status": "healthy", "service": "GATE Compass API"}

# Then visit:
http://localhost:8000/docs
```

---

## Verification Steps

After fixing issues, verify everything works:

```bash
# Run verification script
python verify_setup.py

# Should show all green checkmarks
```

Manual verification:
1. Backend health: http://localhost:8000/health
2. API docs: http://localhost:8000/docs
3. Frontend: http://localhost:3000 or http://localhost:5173
4. Try creating a prediction
5. Try chatbot with sample question

---

## Getting Help

If you're still stuck:

1. **Check logs**:
   - Backend logs: `logs/backend.log`
   - Frontend console: Browser DevTools (F12)

2. **Run verification**:
   ```bash
   python verify_setup.py
   ```

3. **Check versions**:
   ```bash
   python --version
   node --version
   pip list
   npm list --depth=0
   ```

4. **Fresh start**:
   ```bash
   # Backend
   cd backend
   rm -rf venv gate_compass.db
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   python init_db.py
   
   # Frontend
   cd frontend
   rm -rf node_modules package-lock.json
   npm install
   ```

---

## Known Limitations

1. **SQLite**: Single-writer limitation - use PostgreSQL for production
2. **OpenAI API**: Required for production RAG chatbot (costs money)
3. **Memory**: ML models may require 4GB+ RAM
4. **Browser**: Works best in Chrome/Firefox/Edge (latest versions)

---

## Platform-Specific Notes

### macOS
- Use `python3` instead of `python`
- May need Xcode command line tools: `xcode-select --install`
- May need to allow terminal in Security & Privacy settings

### Windows
- Use `python` instead of `python3`
- Use backslashes in paths: `venv\Scripts\activate`
- May need to enable script execution: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
- Some packages may need Visual C++ Build Tools

### Linux
- May need to install python3-venv: `sudo apt-get install python3-venv`
- May need build-essential: `sudo apt-get install build-essential`
- Node.js installation may vary by distribution

---

**Last Updated**: January 2024
