# 🚀 How to Start BrandPulse Project

## Quick Start (2 PowerShell Windows)

### Window 1: Backend Server

```powershell
cd E:\college\work\BrandPulse\backend
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload --port 8000
```

**OR use the startup script:**
```powershell
cd E:\college\work\BrandPulse
.\start-backend.ps1
```

**You should see:**
- "Starting BrandPulse API..."
- "Starting NewsAPI poller..."
- "Starting Reddit poller..."
- "All background tasks started"
- "Uvicorn running on http://127.0.0.1:8000"

**Test:** Open http://localhost:8000/health in browser

---

### Window 2: Frontend Server

```powershell
cd E:\college\work\BrandPulse
npm run dev
```

**OR use the startup script:**
```powershell
cd E:\college\work\BrandPulse
.\start-frontend.ps1
```

**You should see:**
- "VITE v7.x.x ready in xxx ms"
- "➜ Local: http://localhost:5173"

**Open:** http://localhost:5173 in browser

---

## ✅ Verification Checklist

### Backend is Working:
- [ ] http://localhost:8000/health shows `{"status":"ok","service":"BrandPulse"}`
- [ ] Backend logs show "All background tasks started"
- [ ] No error messages in backend console

### Frontend is Working:
- [ ] Dashboard loads at http://localhost:5173
- [ ] Shows "Live" indicator (green dot)
- [ ] Stats cards are visible (may show 0 initially)

### Data Flow:
- [ ] Wait 2-3 minutes after backend starts
- [ ] Check backend logs - should see "Fetched X news articles"
- [ ] Frontend should start showing mentions
- [ ] Stats should update

---

## 🔧 Troubleshooting

### Backend won't start:
1. Check virtual environment is activated: `(.venv)` should appear in prompt
2. Install dependencies: `pip install -r requirements.txt`
3. Check .env file exists: `Test-Path backend\.env`
4. Check port 8000 is free: Try `--port 8001` if needed

### Frontend shows no data:
1. **Check backend is running** - Most common issue!
2. Open browser console (F12) - Check for connection errors
3. Verify API_BASE in App.tsx points to `http://localhost:8000`
4. Wait 2-3 minutes for initial data fetch

### No mentions appearing:
1. Check backend logs for "Fetched X news articles"
2. Check Supabase dashboard - verify mentions table has data
3. Verify NewsAPI key is correct in `.env`
4. Wait longer - ingestion runs every 2 minutes

---

## 📊 Expected Behavior

### First 2-3 minutes:
- Backend starts and begins polling
- Frontend connects and shows empty state
- No data yet (normal)

### After 2-3 minutes:
- Backend logs: "Fetched and processed X news articles"
- Frontend starts showing mentions
- Stats update with counts

### After 5 minutes:
- Multiple mentions should appear
- Sentiment breakdown visible
- Real-time updates via SSE

---

## 🎯 Current Status

✅ Environment variables configured
✅ Dependencies installed
✅ Backend code ready
✅ Frontend code ready
✅ Database tables created

**Next:** Start both servers and wait for data!

