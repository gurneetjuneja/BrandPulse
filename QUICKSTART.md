# BrandPulse - Quick Start Guide

Get BrandPulse running in 10 minutes with mock data, then add real API keys later.

## Step 1: Install Prerequisites (5 minutes)

### Install Node.js
- **Windows**: Download from https://nodejs.org/ (choose LTS version)
- **Mac**: `brew install node` or download from nodejs.org
- **Verify**: Open terminal/cmd and run `node -v` (should show v18 or higher)

### Install Python
- **Windows**: Download from https://python.org/downloads/ (check "Add to PATH" during install)
- **Mac**: `brew install python@3.10` or download from python.org
- **Verify**: Run `python --version` or `python3 --version` (should show 3.10+)

## Step 2: Clone and Setup (3 minutes)

```bash
# Clone the repository
git clone <your-repo-url>
cd brandpulse

# Backend setup
cd backend
python -m venv .venv

# Activate virtual environment
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# Windows (CMD):
.venv\Scripts\activate.bat
# Mac/Linux:
source .venv/bin/activate

# Install Python packages (this may take 2-3 minutes)
pip install -r requirements.txt

# The app will use mock data automatically - no API keys needed to start!
cd ..
```

## Step 3: Install Frontend (1 minute)

```bash
# From project root
npm install
```

## Step 4: Start the Application (1 minute)

### Terminal 1 - Backend:
```bash
cd backend
# Make sure venv is activated (you should see (.venv) in your prompt)
uvicorn app.main:app --reload

# You should see:
# INFO:     Uvicorn running on http://127.0.0.1:8000
# Starting NewsAPI poller...
# Starting Reddit poller...
```

### Terminal 2 - Frontend:
Open a NEW terminal window (keep the first one running):
```bash
# From project root
npm run dev

# You should see:
# VITE ready in X ms
# Local: http://localhost:5173/
```

## Step 5: Open the Dashboard

Open your browser and go to: **http://localhost:5173**

You should see:
- ✅ BrandPulse dashboard
- ✅ Stats showing total mentions
- ✅ Mock news and Reddit posts appearing
- ✅ Green "Live" indicator in the header

**Congratulations! BrandPulse is running!**

---

## What You're Seeing

The application is currently using **mock data** to demonstrate functionality:
- Simulated news articles about Zomato
- Simulated Reddit posts
- Real sentiment analysis on the mock data
- Real-time updates every 2 minutes

This is perfect for:
- Testing the application
- Understanding how it works
- Demonstrating to others
- Development

---

## Next Steps

### Option 1: Keep Using Mock Data
The app works great with mock data! You can:
- Use it for demonstrations
- Develop new features
- Test the UI
- No API keys needed

### Option 2: Add Real Data (Optional)

When you're ready for live data, follow these guides in order:

1. **Read [`API_SETUP_GUIDE.md`](./API_SETUP_GUIDE.md)**
   - Step-by-step instructions to get API keys
   - Takes ~15 minutes total
   - NewsAPI is easiest (5 minutes)
   - Reddit takes a bit longer (10 minutes)

2. **Configure Environment**
   - Edit `backend/.env` file
   - Add your API keys
   - Restart backend server

3. **See Live Data**
   - Real news articles will start appearing
   - Real Reddit posts will be fetched
   - Data updates every 2-3 minutes

---

## Common Issues & Solutions

### "Module not found" error
**Solution**: Make sure you activated the virtual environment
```bash
cd backend
# Windows:
.\.venv\Scripts\Activate.ps1
# Mac/Linux:
source .venv/bin/activate
```

### Backend won't start
**Solution**: Make sure port 8000 is not in use
```bash
# Check what's using port 8000
# Windows:
netstat -ano | findstr :8000
# Mac/Linux:
lsof -i :8000

# Kill the process or use a different port:
uvicorn app.main:app --reload --port 8001
```

### Frontend shows "Cannot connect to API"
**Solution**: Make sure backend is running on port 8000
```bash
# Check backend is running:
curl http://localhost:8000/health
# Should return: {"status":"ok","service":"BrandPulse"}
```

### First-time model download
The first time you run the backend, it will download the sentence-transformers model (~100MB). This is normal and only happens once. You'll see:
```
Downloading model files...
```
Wait a few minutes - subsequent starts will be instant.

### Python/pip not found
**Solution**:
- Windows: Reinstall Python and check "Add to PATH"
- Mac: Use `python3` and `pip3` instead of `python` and `pip`

---

## Quick Commands Reference

### Start Backend
```bash
cd backend
# Activate venv first (see Step 2)
uvicorn app.main:app --reload
```

### Start Frontend
```bash
# From project root
npm run dev
```

### Stop Everything
- Press `Ctrl+C` in each terminal window

### View Backend Logs
The terminal running the backend shows:
- Ingestion activity (every 2-3 minutes)
- New mentions being processed
- Any errors

### View Frontend in Browser
- Main app: http://localhost:5173
- Backend API: http://localhost:8000
- API docs: http://localhost:8000/docs (FastAPI auto-generated docs)

---

## Testing the Features

### 1. Filter by Source
- Click "News" button - shows only NewsAPI mentions
- Click "Reddit" button - shows only Reddit posts
- Click "All Sources" - shows everything

### 2. Filter by Sentiment
- Click "Positive" - shows only positive mentions
- Click "Negative" - shows only negative mentions
- Click "All Sentiment" - shows everything

### 3. Watch Real-time Updates
- Keep the dashboard open
- Every 2-3 minutes, new mentions will appear at the top
- The stats will update automatically
- Look for the green "Live" indicator

### 4. Check Alerts
- The right sidebar shows spike alerts
- When mention volume is unusual, alerts appear here
- Click an alert to see related mentions

---

## Customization

### Change the Brand Being Monitored

Edit `backend/.env`:
```env
BRAND_KEYWORDS=nike,nikeshoes,nikesb
```
Then restart the backend.

### Adjust Polling Intervals

Edit `backend/app/main.py`:
```python
# Change from 120 to your desired seconds
loop.create_task(newsapi_poll_task(broadcaster, interval_seconds=120))
```

### Change the UI Theme

Edit `src/App.tsx` - change the gradient colors:
```tsx
className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-slate-100"
```

---

## Development Tips

### Hot Reload
Both backend and frontend support hot reload:
- Backend: Changes to `.py` files reload automatically (thanks to `--reload` flag)
- Frontend: Changes to `.tsx/.ts/.css` files reload automatically (Vite feature)

### Debug Mode
View detailed logs:
```bash
# Backend - add debug logging
uvicorn app.main:app --reload --log-level debug

# Frontend - open browser DevTools (F12)
# View Console tab for React/API logs
```

### API Documentation
FastAPI auto-generates interactive API docs:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

You can test all endpoints directly from the browser!

---

## What to Do Next

1. ✅ **Verify Everything Works** - Make sure you see mock data appearing
2. 📚 **Read the Full README** - Learn about architecture and features
3. 🔑 **Get API Keys** (optional) - Follow API_SETUP_GUIDE.md for live data
4. 🚀 **Deploy** (optional) - Use DEPLOYMENT_GUIDE.md to go live
5. 🎨 **Customize** - Modify UI colors, add features, etc.

---

## Getting Help

If you run into issues:

1. **Check the terminal output** - Both backend and frontend show helpful error messages
2. **Read the full README.md** - More detailed information
3. **Check the troubleshooting section** in API_SETUP_GUIDE.md
4. **Open an issue** on GitHub with:
   - What you were trying to do
   - Error message (copy from terminal)
   - Your OS (Windows/Mac/Linux)

---

## You're All Set!

You now have a fully functional brand monitoring system running on your machine.

**Enjoy exploring BrandPulse!** 🎉
