# 🚀 Get Started with BrandPulse NOW!

**Choose your path:**

## Path 1: Quick Demo (5 minutes)
**No API keys needed - uses mock data**

```bash
# 1. Install dependencies
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd ..
npm install

# 2. Start backend
cd backend
uvicorn app.main:app --reload
# Leave this running, open new terminal

# 3. Start frontend
npm run dev

# 4. Open browser
# Visit: http://localhost:5173
```

**✅ Done! You'll see a working dashboard with simulated Zomato mentions**

---

## Path 2: Full Setup with Live Data (25 minutes)

### Step 1: Get NewsAPI Key (5 minutes)

1. Go to: **https://newsapi.org/**
2. Click **"Get API Key"**
3. Fill in:
   - Email: `your@email.com`
   - Password: `create_one`
   - Name: `Your Name`
4. Click **"Submit"**
5. Check your email and verify
6. Log in to https://newsapi.org/
7. **Copy your API key** (looks like `a1b2c3d4e5f6...`)

### Step 2: Get Reddit API Credentials (10 minutes)

1. Go to: **https://www.reddit.com/**
2. Log in (or create account)
3. Go to: **https://www.reddit.com/prefs/apps**
4. Scroll down and click **"create another app..."**
5. Fill in:
   - **name**: `BrandPulse`
   - **type**: Select **"script"** ⚠️ (important!)
   - **description**: `Brand monitoring tool`
   - **redirect uri**: `http://localhost:8000`
6. Click **"create app"**
7. You'll see:
   ```
   BrandPulse
   personal use script
   [14 characters]     ← This is CLIENT_ID

   secret: [27 chars]  ← This is CLIENT_SECRET
   ```
8. **Copy both values**

### Step 3: Configure Backend (5 minutes)

```bash
cd backend
cp .env.example .env
```

Edit `backend/.env` and paste your keys:

```env
# Supabase (already configured automatically)
SUPABASE_URL=${SUPABASE_URL}
SUPABASE_ANON_KEY=${SUPABASE_ANON_KEY}

# Paste your NewsAPI key here
NEWSAPI_KEY=a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6

# Paste your Reddit credentials here
REDDIT_CLIENT_ID=AbCdEfGhIjKlMn
REDDIT_CLIENT_SECRET=OpQrStUvWxYz123456789AbCdEf
REDDIT_USER_AGENT=windows:brandpulse:v1.0 (by /u/yourusername)

# Leave these as-is
BRAND_KEYWORDS=zomato,ZomatoIndia
SENTENCE_TRANSFORMER_MODEL=all-MiniLM-L6-v2
```

### Step 4: Start Everything (5 minutes)

```bash
# Terminal 1 - Backend
cd backend
source .venv/bin/activate  # Windows: .\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload

# Terminal 2 - Frontend
npm run dev

# Browser
# Visit: http://localhost:5173
```

**✅ Done! You're now seeing REAL news and Reddit mentions about Zomato!**

---

## What You'll See

### Dashboard Overview
```
┌─────────────────────────────────────────────────────────┐
│ BrandPulse - Zomato Brand Monitoring          [🟢 Live] │
├─────────────────────────────────────────────────────────┤
│                                                           │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐        │
│  │   Total    │  │  Positive  │  │  Negative  │        │
│  │    157     │  │     89     │  │     31     │        │
│  └────────────┘  └────────────┘  └────────────┘        │
│                                                           │
│  ┌─────────────────────────┐  ┌────────────────┐       │
│  │ Live Mentions           │  │ Spike Alerts   │       │
│  │ ────────────────────────│  │ ──────────────│       │
│  │ 📰 NewsAPI             │  │ ⚠️ Spike!      │       │
│  │ Zomato launches...     │  │ 89 ment/hour   │       │
│  │ [Positive] 5m ago      │  │ 2.3x normal    │       │
│  │                         │  │                │       │
│  │ 🔴 Reddit              │  │ No alerts yet  │       │
│  │ Anyone else loving...  │  │                │       │
│  │ [Positive] 12m ago     │  │                │       │
│  └─────────────────────────┘  └────────────────┘       │
└─────────────────────────────────────────────────────────┘
```

### Features You Can Try

1. **Filter by Source**
   - Click "News" → See only news articles
   - Click "Reddit" → See only Reddit posts
   - Click "All" → See everything

2. **Filter by Sentiment**
   - Click "Positive" → See positive mentions only
   - Click "Negative" → See negative mentions only
   - Click "All Sentiment" → See everything

3. **Real-time Updates**
   - Keep dashboard open
   - New mentions appear every 2-3 minutes
   - Stats update automatically
   - Green "Live" indicator confirms connection

4. **Spike Alerts**
   - Right sidebar shows unusual activity
   - Alerts appear when mentions spike
   - Click to see related mentions

---

## Troubleshooting

### ❌ "Module not found" Error
**Fix**: Activate virtual environment first
```bash
cd backend
source .venv/bin/activate  # Windows: .\.venv\Scripts\Activate.ps1
```

### ❌ Backend Won't Start
**Fix**: Check if port 8000 is in use
```bash
# Try a different port:
uvicorn app.main:app --reload --port 8001
```

### ❌ Frontend Shows "Cannot connect to API"
**Fix**: Make sure backend is running
```bash
# Test backend:
curl http://localhost:8000/health
# Should return: {"status":"ok"}
```

### ❌ No Live Data Appearing
**Fix**: Check your API keys in `backend/.env`
- Make sure no extra spaces
- No quotes around values
- Correct format for Reddit user agent

### ❌ First Run Takes Forever
**Normal!** The first run downloads the NLP model (~100MB).
Wait 3-5 minutes. Subsequent runs will be instant.

---

## Quick Reference

### Start Backend
```bash
cd backend
source .venv/bin/activate
uvicorn app.main:app --reload
```

### Start Frontend
```bash
npm run dev
```

### View Logs
- Backend logs appear in Terminal 1
- Frontend logs in Terminal 2
- Browser console (F12) shows React logs

### Stop Everything
- Press `Ctrl+C` in each terminal

### Check Backend Health
```bash
curl http://localhost:8000/health
```

### View API Documentation
Open: **http://localhost:8000/docs**

---

## Next Steps

### ✅ Once Running

1. **Explore the Dashboard**
   - Try all the filters
   - Watch real-time updates
   - Check the alerts panel

2. **Read the Docs**
   - `README.md` - Full documentation
   - `API_SETUP_GUIDE.md` - Detailed API instructions
   - `DEPLOYMENT_GUIDE.md` - Deploy to production

3. **Customize**
   - Change the brand in `backend/.env`
   - Adjust polling intervals
   - Modify UI colors

4. **Deploy** (Optional)
   - Follow `DEPLOYMENT_GUIDE.md`
   - Deploy to Vercel + Railway
   - Share your live URL!

---

## Still Stuck?

### Check These First
1. ✅ Python 3.10+ installed? (`python --version`)
2. ✅ Node.js 18+ installed? (`node -v`)
3. ✅ Virtual environment activated? (see `(.venv)` in terminal)
4. ✅ In correct directory? (`ls` should show `backend/` and `src/`)
5. ✅ All dependencies installed? (ran `pip install` and `npm install`)

### Get Help
- Read error messages carefully
- Check terminal output for hints
- Review `QUICKSTART.md` for detailed steps
- Open GitHub issue with error details

---

## 🎉 You're Ready!

You now have BrandPulse running and monitoring Zomato in real-time!

**Happy monitoring!** 🚀

---

## Quick Links

- 📖 **Full Documentation**: `README.md`
- 🔑 **API Setup Guide**: `API_SETUP_GUIDE.md`
- 🚀 **Deployment**: `DEPLOYMENT_GUIDE.md`
- 📋 **Project Summary**: `PROJECT_SUMMARY.md`
- ⚡ **Quick Start**: `QUICKSTART.md`
