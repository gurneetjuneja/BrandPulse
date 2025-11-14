# BrandPulse - Complete Project Setup Instructions

## 📋 Table of Contents
1. [Project Overview](#project-overview)
2. [Current Project Structure](#current-project-structure)
3. [APIs Required - Detailed Instructions](#apis-required---detailed-instructions)
4. [Database Information](#database-information)
5. [What I Need From You](#what-i-need-from-you)
6. [Hosting to Vercel (WordCell)](#hosting-to-vercel-wordcell)
7. [GitHub Repository Setup](#github-repository-setup)
8. [Complete Setup Checklist](#complete-setup-checklist)

---

## 🎯 Project Overview

**BrandPulse** is a real-time Brand Mention & Reputation Tracker built for monitoring brand mentions across multiple online platforms. The system:

- ✅ Aggregates mentions from NewsAPI, Reddit, and RSS feeds
- ✅ Performs real-time sentiment analysis (positive/neutral/negative)
- ✅ Clusters similar mentions using ML embeddings
- ✅ Detects unusual spikes in mention volume
- ✅ Presents insights in a professional dashboard with real-time updates

**Tech Stack:**
- **Backend**: FastAPI (Python) with async processing
- **Frontend**: React + TypeScript + Tailwind CSS
- **Database**: Supabase (PostgreSQL)
- **Real-time**: Server-Sent Events (SSE)
- **NLP**: sentence-transformers for embeddings, TextBlob for sentiment

---

## 📁 Current Project Structure

```
BrandPulse/
├── backend/                    # Python FastAPI backend
│   ├── app/
│   │   ├── main.py            # FastAPI application entry point
│   │   ├── db.py              # Supabase database client
│   │   ├── crud.py            # Database operations
│   │   ├── sse.py             # Server-Sent Events for real-time
│   │   ├── ingest/            # Data ingestion modules
│   │   │   ├── newsapi.py     # NewsAPI integration
│   │   │   └── reddit.py      # Reddit API integration (PRAW)
│   │   ├── processing/        # NLP processing
│   │   │   ├── sentiment.py   # Sentiment analysis
│   │   │   └── embeddings.py  # Text embeddings generation
│   │   └── jobs/              # Background jobs
│   │       ├── cluster_job.py      # Topic clustering
│   │       └── spike_detector.py   # Spike detection
│   └── requirements.txt       # Python dependencies
│
├── src/                        # React frontend (TypeScript)
│   ├── components/
│   │   ├── Dashboard.tsx      # Main dashboard
│   │   ├── StatsOverview.tsx  # Statistics cards
│   │   ├── MentionsFeed.tsx   # Mentions list
│   │   └── AlertsPanel.tsx    # Alerts sidebar
│   ├── hooks/
│   │   └── useSSE.ts          # SSE hook for real-time
│   ├── App.tsx                # App entry point
│   └── main.tsx               # React entry point
│
├── supabase/                   # Database migrations
│   └── migrations/
│       └── 20251114111451_create_brandpulse_tables.sql
│
├── package.json               # Frontend dependencies
├── vite.config.ts             # Vite configuration
├── tailwind.config.js         # Tailwind CSS config
└── [Documentation files]
```

**✅ Project files have been moved from `project/` folder to root `BrandPulse/` folder**

---

## 🔑 APIs Required - Detailed Instructions

### 1. NewsAPI (Required for Live News Data)

**What it does:** Fetches news articles and blog posts mentioning your brand from thousands of sources.

**How to get it (Baby Steps):**

1. **Go to NewsAPI website**
   - Open: https://newsapi.org/
   - Click the **"Get API Key"** button (top right)

2. **Create Free Account**
   - Enter your email address
   - Choose a password
   - Enter your name
   - Click **"Create Account"**

3. **Verify Email**
   - Check your email inbox
   - Click the verification link

4. **Get Your API Key**
   - Log in to https://newsapi.org/
   - Your API key will be displayed on the dashboard
   - It looks like: `a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6`
   - **Copy this key** - you'll need it later

**Free Tier Limits:**
- ✅ 100 requests per day
- ✅ 1 request per second
- ✅ Perfect for development and demo

**What to tell me:** Just provide the API key when you have it.

---

### 2. Reddit API (Required for Reddit Mentions)

**What it does:** Searches Reddit posts and comments for brand mentions.

**How to get it (Baby Steps):**

1. **Log in to Reddit**
   - Go to: https://www.reddit.com/
   - Log in with your Reddit account (or create one if needed)

2. **Go to App Preferences**
   - Visit: https://www.reddit.com/prefs/apps
   - Scroll to the bottom

3. **Create New Application**
   - Click **"create another app..."** or **"are you a developer? create an app..."**

4. **Fill Application Details**
   - **Name**: `BrandPulse Monitor` (or any name)
   - **App type**: Select **"script"** (IMPORTANT!)
   - **Description**: Optional (e.g., "Brand mention tracker")
   - **About URL**: Leave blank or any URL
   - **Redirect URI**: Enter `http://localhost:8000` (required field)
   - Click **"create app"**

5. **Get Your Credentials**
   After creating, you'll see:
   ```
   BrandPulse Monitor
   personal use script
   [14 character string]          ← This is CLIENT_ID
   
   secret: [27 character string]  ← This is CLIENT_SECRET
   ```

6. **Create User Agent String**
   - Format: `platform:app_name:version (by /u/your_reddit_username)`
   - Example: `windows:brandpulse:v1.0 (by /u/johndoe)`
   - Replace `johndoe` with your Reddit username

**What to tell me:**
- CLIENT_ID (14 characters)
- CLIENT_SECRET (27 characters)
- Your Reddit username (for user agent)

**Free Tier:** ✅ Unlimited usage for personal projects

---

### 3. Twitter/X API (Optional - Skip for Now)

**Status:** Twitter/X API now requires paid access ($100/month for basic tier) and approval can take days.

**Recommendation:** **Skip this for now**. The app works perfectly with just NewsAPI and Reddit. You can add Twitter later if needed.

**If you want to try later:**
- Visit: https://developer.twitter.com/
- Apply for developer access
- Wait for approval (can take days)
- Get Bearer Token

---

### 4. Supabase (Database - Already Configured)

**What it does:** Provides PostgreSQL database for storing mentions, alerts, and analytics.

**Status:** ✅ **Already set up in the project!**

The project uses Supabase which provides:
- Free PostgreSQL database (500MB)
- Free tier is sufficient for development
- Already configured in `backend/app/db.py`

**What I need from you:**
- Supabase project URL
- Supabase anonymous key

**How to get it (if not already set up):**

1. **Go to Supabase**
   - Visit: https://supabase.com/
   - Click **"Start your project"** (free)

2. **Create Account**
   - Sign up with GitHub (easiest)

3. **Create New Project**
   - Click **"New Project"**
   - Enter project name: `brandpulse`
   - Choose a database password (save it!)
   - Select region closest to you
   - Click **"Create new project"**
   - Wait 2-3 minutes for setup

4. **Get Your Credentials**
   - Go to **Settings** → **API**
   - Copy:
     - **Project URL** (looks like: `https://xxxxx.supabase.co`)
     - **anon/public key** (long string starting with `eyJ...`)

5. **Run Database Migration**
   - Go to **SQL Editor** in Supabase dashboard
   - Copy contents of `supabase/migrations/20251114111451_create_brandpulse_tables.sql`
   - Paste and click **"Run"**

**What to tell me:**
- SUPABASE_URL
- SUPABASE_ANON_KEY

---

## 💾 Database Information

### Current Database: Supabase (PostgreSQL)

**✅ We are using Supabase - This is PERFECT for this project!**

**Why Supabase is great:**
- ✅ Free tier: 500MB database, 2GB bandwidth
- ✅ PostgreSQL (industry standard)
- ✅ Built-in Row Level Security (RLS)
- ✅ Real-time subscriptions (if needed later)
- ✅ Easy to scale
- ✅ Free tier sufficient for hackathon/demo

**Database Schema:**
- **`mentions` table**: Stores all brand mentions with sentiment, embeddings, cluster IDs
- **`alerts` table**: Stores spike detection alerts

**Migration file location:** `supabase/migrations/20251114111451_create_brandpulse_tables.sql`

**Are we okay with this database?**
✅ **YES!** Supabase is perfect for this project because:
1. It's free for development
2. PostgreSQL is robust and scalable
3. Already integrated in the code
4. Easy to deploy and maintain
5. Professional choice for production apps

**No changes needed** - the database setup is already optimal!

---

## 📝 What I Need From You

To make the project fully functional, I need these values:

### Required Information:

1. **NewsAPI Key**
   - Get from: https://newsapi.org/
   - Format: `a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6`
   - **Where to put it:** `backend/.env` file as `NEWSAPI_KEY=your_key_here`

2. **Reddit Credentials**
   - CLIENT_ID: 14-character string
   - CLIENT_SECRET: 27-character string
   - Your Reddit username
   - **Where to put it:** `backend/.env` file

3. **Supabase Credentials** (if not already set up)
   - SUPABASE_URL: `https://xxxxx.supabase.co`
   - SUPABASE_ANON_KEY: Long string starting with `eyJ...`
   - **Where to put it:** `backend/.env` file

### Optional Information:

4. **Brand Keywords** (currently set to "zomato")
   - Default: `zomato,ZomatoIndia`
   - You can change this to monitor any brand
   - **Where to put it:** `backend/.env` file as `BRAND_KEYWORDS=brand1,brand2`

---

## 🚀 Hosting to Vercel (WordCell)

**Note:** You mentioned "WordCell" - I believe you mean **Vercel** (the popular hosting platform). Vercel is perfect for React apps!

### Step-by-Step: Deploy Frontend to Vercel

#### Prerequisites:
- ✅ GitHub account
- ✅ Code pushed to GitHub repository
- ✅ Vercel account (free)

#### Steps:

1. **Push Code to GitHub** (we'll do this later)
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/yourusername/brandpulse.git
   git push -u origin main
   ```

2. **Sign Up for Vercel**
   - Go to: https://vercel.com/
   - Click **"Sign Up"**
   - Choose **"Continue with GitHub"**
   - Authorize Vercel to access your GitHub

3. **Import Project**
   - Click **"Add New..."** → **"Project"**
   - Select your `brandpulse` repository
   - Vercel will auto-detect it's a Vite project

4. **Configure Project**
   - **Framework Preset**: Vite (auto-detected)
   - **Root Directory**: Leave as root (`.`)
   - **Build Command**: `npm run build` (auto-detected)
   - **Output Directory**: `dist` (auto-detected)
   - **Install Command**: `npm install` (auto-detected)

5. **Add Environment Variables**
   - Click **"Environment Variables"**
   - Add:
     ```
     Name: VITE_API_URL
     Value: https://your-backend-url.railway.app
     ```
   - (You'll get the backend URL after deploying backend)

6. **Deploy**
   - Click **"Deploy"**
   - Wait 2-3 minutes
   - You'll get a URL like: `https://brandpulse.vercel.app`

7. **Test Deployment**
   - Visit your Vercel URL
   - Dashboard should load and show data

### Deploy Backend to Railway (Recommended) or Render

**Why Railway?**
- ✅ Free $5/month credit
- ✅ Automatic deployments from GitHub
- ✅ Easy environment variable setup
- ✅ Built-in PostgreSQL (optional)

#### Steps:

1. **Sign Up for Railway**
   - Go to: https://railway.app/
   - Click **"Login"** → **"Login with GitHub"**

2. **Create New Project**
   - Click **"New Project"**
   - Select **"Deploy from GitHub repo"**
   - Select your `brandpulse` repository

3. **Configure Backend Service**
   - Railway will detect your backend folder
   - Click on the service
   - Go to **"Settings"** → **"Deploy"**
   - Set **Root Directory**: `backend`

4. **Set Start Command**
   - In **Settings** → **Deploy**
   - Set start command:
     ```
     uvicorn app.main:app --host 0.0.0.0 --port $PORT
     ```

5. **Add Environment Variables**
   - Go to **"Variables"** tab
   - Add all variables from your `backend/.env`:
     ```
     SUPABASE_URL=your_supabase_url
     SUPABASE_ANON_KEY=your_supabase_key
     NEWSAPI_KEY=your_newsapi_key
     REDDIT_CLIENT_ID=your_reddit_client_id
     REDDIT_CLIENT_SECRET=your_reddit_secret
     REDDIT_USER_AGENT=windows:brandpulse:v1.0 (by /u/yourusername)
     BRAND_KEYWORDS=zomato,ZomatoIndia
     PORT=8000
     ```

6. **Deploy**
   - Railway will automatically build and deploy
   - You'll get a URL like: `https://brandpulse-api.up.railway.app`
   - **Copy this URL** - you'll need it for frontend `VITE_API_URL`

7. **Update Frontend Environment Variable**
   - Go back to Vercel
   - Update `VITE_API_URL` with your Railway backend URL
   - Redeploy frontend

---

## 🔗 GitHub Repository Setup

**We'll do this later**, but here's what we'll do:

### Steps (When Ready):

1. **Create GitHub Repository**
   - Go to: https://github.com/new
   - Repository name: `brandpulse` (or your choice)
   - Make it **Public** (for hackathon submission)
   - Click **"Create repository"**

2. **Initialize Git Locally**
   ```bash
   cd E:\college\work\BrandPulse
   git init
   git add .
   git commit -m "Initial commit: BrandPulse brand monitoring system"
   ```

3. **Connect to GitHub**
   ```bash
   git remote add origin https://github.com/yourusername/brandpulse.git
   git branch -M main
   git push -u origin main
   ```

4. **Create .gitignore**
   - I'll create this file to exclude:
     - `node_modules/`
     - `.venv/`
     - `.env` files
     - `__pycache__/`
     - `dist/`

---

## ✅ Complete Setup Checklist

### Phase 1: Local Development Setup

- [ ] **Install Prerequisites**
  - [ ] Node.js 18+ installed
  - [ ] Python 3.10+ installed
  - [ ] Git installed

- [ ] **Backend Setup**
  - [ ] Navigate to `backend/` folder
  - [ ] Create virtual environment: `python -m venv .venv`
  - [ ] Activate venv: `.\.venv\Scripts\Activate.ps1` (Windows)
  - [ ] Install dependencies: `pip install -r requirements.txt`
  - [ ] Create `backend/.env` file
  - [ ] Add all environment variables to `.env`

- [ ] **Frontend Setup**
  - [ ] Navigate to root folder
  - [ ] Install dependencies: `npm install`
  - [ ] Test build: `npm run build`

- [ ] **Database Setup**
  - [ ] Create Supabase project (if not done)
  - [ ] Run migration SQL in Supabase SQL Editor
  - [ ] Verify tables created: `mentions` and `alerts`

- [ ] **Get API Keys**
  - [ ] NewsAPI key obtained
  - [ ] Reddit credentials obtained
  - [ ] All keys added to `backend/.env`

- [ ] **Test Locally**
  - [ ] Start backend: `uvicorn app.main:app --reload --port 8000`
  - [ ] Start frontend: `npm run dev`
  - [ ] Visit: http://localhost:5173
  - [ ] Verify dashboard loads and shows data

### Phase 2: Deployment

- [ ] **Backend Deployment**
  - [ ] Create Railway account
  - [ ] Connect GitHub repository
  - [ ] Configure backend service
  - [ ] Add environment variables
  - [ ] Deploy and get backend URL

- [ ] **Frontend Deployment**
  - [ ] Create Vercel account
  - [ ] Connect GitHub repository
  - [ ] Configure Vite project
  - [ ] Add `VITE_API_URL` environment variable
  - [ ] Deploy and get frontend URL

- [ ] **Verify Deployment**
  - [ ] Test backend health: `curl https://your-backend.railway.app/health`
  - [ ] Test frontend: Visit Vercel URL
  - [ ] Verify real-time updates work
  - [ ] Check data is being ingested

### Phase 3: GitHub & Documentation

- [ ] **GitHub Setup**
  - [ ] Create repository on GitHub
  - [ ] Initialize git locally
  - [ ] Create `.gitignore` file
  - [ ] Push code to GitHub
  - [ ] Update README with deployment URLs

- [ ] **Final Documentation**
  - [ ] Update README.md with live demo links
  - [ ] Add screenshots (optional)
  - [ ] Document any customizations

---

## 🆘 Troubleshooting

### Backend Issues

**"Module not found" errors:**
```bash
cd backend
pip install -r requirements.txt
```

**"Database connection failed":**
- Check `SUPABASE_URL` and `SUPABASE_ANON_KEY` in `.env`
- Verify Supabase project is active

**"NewsAPI error":**
- Verify API key is correct
- Check you haven't exceeded 100 requests/day limit

### Frontend Issues

**"Cannot connect to API":**
- Check backend is running on port 8000
- Verify `VITE_API_URL` is set correctly
- Check CORS settings in backend

**"Build failed":**
```bash
npm install
npm run build
```

### Database Issues

**"Table not found":**
- Run migration SQL in Supabase SQL Editor
- Check tables exist in Supabase dashboard

---

## 📞 Next Steps

**Once you provide the API keys and Supabase credentials, I will:**

1. ✅ Create `backend/.env` file with all your credentials
2. ✅ Test the backend connection
3. ✅ Verify frontend can connect to backend
4. ✅ Set up GitHub repository (when ready)
5. ✅ Help with deployment to Vercel and Railway
6. ✅ Create `.gitignore` file
7. ✅ Finalize project structure

**What to send me:**
- NewsAPI key
- Reddit CLIENT_ID, CLIENT_SECRET, and your username
- Supabase URL and ANON_KEY (if not already set up)
- Any brand keywords you want to monitor (default: zomato)

---

## 📚 Additional Resources

- **NewsAPI Docs**: https://newsapi.org/docs
- **Reddit PRAW Docs**: https://praw.readthedocs.io/
- **Supabase Docs**: https://supabase.com/docs
- **Vercel Docs**: https://vercel.com/docs
- **Railway Docs**: https://docs.railway.app/

---

**Ready to proceed?** Just provide the API keys and credentials, and I'll configure everything for you! 🚀

