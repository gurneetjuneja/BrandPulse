# ✅ BrandPulse - Complete Setup & Run Guide

## 🎯 Everything is Ready!

I've verified:
- ✅ Backend dependencies installed
- ✅ Frontend dependencies installed  
- ✅ Environment variables configured (.env file exists)
- ✅ Database tables created in Supabase
- ✅ All code files in place
- ✅ Backend imports successfully

---

## 🚀 START THE PROJECT NOW

### **Step 1: Start Backend** (PowerShell Window 1)

Open a **NEW PowerShell window** and run:

```powershell
cd E:\college\work\BrandPulse\backend
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload --port 8000
```

**What you should see:**
```
Starting BrandPulse API...
Starting NewsAPI poller...
Starting Reddit poller...
All background tasks started
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

**✅ Test:** Open http://localhost:8000/health in browser
- Should show: `{"status":"ok","service":"BrandPulse"}`

**Keep this window open!** Backend must keep running.

---

### **Step 2: Start Frontend** (PowerShell Window 2)

Open **ANOTHER NEW PowerShell window** and run:

```powershell
cd E:\college\work\BrandPulse
npm run dev
```

**What you should see:**
```
  VITE v7.x.x  ready in xxx ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

**✅ Open:** http://localhost:5173 in your browser

**Keep this window open too!**

---

## 📊 What to Expect

### **Immediately:**
- Dashboard loads with header "BrandPulse"
- Shows "Live" indicator (green dot)
- Stats show 0 (normal - no data yet)
- "No mentions found" message

### **After 2-3 minutes:**
- Backend logs: `"Fetched and processed X news articles"`
- Frontend starts showing mentions
- Stats update with counts
- Real-time updates appear

### **After 5 minutes:**
- Multiple mentions visible
- Sentiment breakdown populated
- Alerts may appear if spikes detected

---

## 🔍 Troubleshooting

### **Backend won't start:**

**Error: "uvicorn not recognized"**
```powershell
# Make sure virtual environment is activated
.\.venv\Scripts\Activate.ps1

# Install uvicorn if missing
pip install uvicorn[standard]
```

**Error: "Port 8000 already in use"**
```powershell
# Use a different port
uvicorn app.main:app --reload --port 8001
# Then update frontend API_BASE to http://localhost:8001
```

**Error: "Module not found"**
```powershell
pip install -r requirements.txt
```

**Error: "SUPABASE_URL not set"**
- Check `backend/.env` file exists
- Verify it has SUPABASE_URL and SUPABASE_ANON_KEY

---

### **Frontend shows no data:**

**1. Check Backend is Running:**
- Open http://localhost:8000/health
- Should return JSON, not "connection refused"

**2. Check Browser Console (F12):**
- Look for errors like "Failed to fetch"
- Check Network tab - are API calls failing?

**3. Verify API Connection:**
- Frontend tries to connect to `http://localhost:8000`
- Make sure backend is on port 8000

**4. Wait for Data:**
- Data ingestion runs every 2 minutes
- First fetch happens 2 minutes after backend starts
- Be patient!

---

### **No mentions appearing after 5 minutes:**

**1. Check Backend Logs:**
- Should see: "Fetched and processed X news articles"
- If you see errors, check NewsAPI key

**2. Check Supabase:**
- Go to https://app.supabase.com/
- Select your project
- Go to Table Editor → `mentions` table
- Should have rows if data is being saved

**3. Check NewsAPI Key:**
- Verify key in `backend/.env` is correct
- Check you haven't exceeded 100 requests/day limit

---

## 🎯 Quick Verification Commands

### **Test Backend:**
```powershell
# In backend folder with venv activated
python -c "from app.main import app; print('✓ Backend OK')"
```

### **Test API Endpoints:**
- http://localhost:8000/health → Should return JSON
- http://localhost:8000/stats → Should return stats
- http://localhost:8000/mentions → Should return mentions array

### **Test Frontend Connection:**
- Open browser console (F12)
- Check Network tab
- Look for calls to `localhost:8000`
- Should be status 200 (not 404 or failed)

---

## 📝 Current Configuration

**Backend:**
- Port: 8000
- API: http://localhost:8000
- Database: Supabase (configured)
- NewsAPI: Configured
- Reddit: Using mock data (no API key needed)

**Frontend:**
- Port: 5173 (or 5174 if 5173 taken)
- URL: http://localhost:5173
- API Base: http://localhost:8000

---

## ✅ Success Indicators

**Backend is working if:**
- ✅ http://localhost:8000/health returns JSON
- ✅ Logs show "All background tasks started"
- ✅ Logs show "Fetched X articles" every 2 minutes

**Frontend is working if:**
- ✅ Dashboard loads without errors
- ✅ Shows "Live" indicator
- ✅ Browser console has no connection errors

**Data is flowing if:**
- ✅ Mentions appear in dashboard
- ✅ Stats show non-zero counts
- ✅ New mentions appear in real-time

---

## 🚨 If Nothing Works

1. **Restart both servers** (Ctrl+C and start again)
2. **Clear browser cache** (Ctrl+Shift+Delete)
3. **Check firewall** - Windows Firewall might block connections
4. **Try different ports** - Use 8001 for backend, update frontend

---

## 📞 Next Steps After It Works

Once you see data:
1. ✅ Test filtering (source, sentiment)
2. ✅ Wait for alerts (spike detection)
3. ✅ Check clusters (after 10 minutes)
4. ✅ Prepare for deployment

---

**🎉 You're all set! Start both servers and the project will work!**

