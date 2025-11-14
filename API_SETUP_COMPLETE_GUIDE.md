# 🔑 Complete API Setup Guide for BrandPulse

## 📋 Table of Contents
1. [RSS Feeds (No API Key Needed)](#rss-feeds)
2. [Reddit API Setup](#reddit-api)
3. [YouTube Data API Setup](#youtube-api)
4. [Tumblr API Setup](#tumblr-api)
5. [Medium RSS Setup](#medium-rss)

---

## 📰 RSS Feeds (No API Key Needed)

### ✅ **What is RSS?**
**RSS (Really Simple Syndication)** is a web feed format that allows websites to publish frequently updated content. It's **completely free** and **doesn't require API keys**.

### ✅ **Already Active in Your Code!**
RSS feeds are **already implemented and active** in your project:
- File: `backend/app/ingest/rss.py`
- Status: ✅ **Active** (runs every 5 minutes)
- Sources: Google News, TechCrunch, Economic Times, etc.

### 📝 **How RSS Works:**
1. Websites publish RSS feeds (XML format)
2. Your app reads these feeds periodically
3. Extracts articles mentioning "Zomato"
4. Processes and displays them

### ✅ **No Setup Required!**
RSS feeds are **already working**. You'll see mentions from RSS sources automatically.

### 🔧 **To Add More RSS Feeds:**
Edit `backend/app/ingest/rss.py` and add more URLs to the `RSS_FEEDS` list:

```python
RSS_FEEDS = [
    "https://news.google.com/rss/search?q=zomato&hl=en&gl=IN&ceid=IN:en",
    "https://techcrunch.com/feed/",
    # Add more here
]
```

**Popular RSS Sources:**
- Google News: `https://news.google.com/rss/search?q=zomato&hl=en&gl=IN&ceid=IN:en`
- TechCrunch: `https://techcrunch.com/feed/`
- The Verge: `https://www.theverge.com/rss/index.xml`
- Economic Times: `https://economictimes.indiatimes.com/rssfeedsdefault.cms`

---

## 🔴 Reddit API Setup

### **Step 1: Create Reddit Account**
1. Go to: https://www.reddit.com/
2. Sign up or log in

### **Step 2: Create Reddit App**
1. Go to: https://www.reddit.com/prefs/apps
2. Scroll down to **"Developed Applications"** section
3. Click **"create another app..."** or **"create application"**
4. Fill in the form:
   - **Name:** `BrandPulse` (or any name)
   - **App type:** Select **"script"**
   - **Description:** `Brand mention tracker for hackathon project`
   - **About URL:** (leave blank or add your GitHub repo)
   - **Redirect URI:** `http://localhost:8000` (required but not used)
5. Click **"create app"**

### **Step 3: Get Your Credentials**
After creating the app, you'll see:
- **Client ID:** (under the app name, looks like: `abc123def456`)
- **Secret:** (click "edit" to reveal, looks like: `xyz789_secret_key`)

### **Step 4: Add to .env**
Open `backend/.env` and add:

```env
REDDIT_CLIENT_ID=your_client_id_here
REDDIT_CLIENT_SECRET=your_secret_here
REDDIT_USER_AGENT=BrandPulse/1.0 by YourUsername
```

**Important:** Replace `YourUsername` with your Reddit username!

### **Step 5: Restart Backend**
```powershell
# Stop backend (Ctrl+C)
# Then restart:
cd backend
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload --port 8000
```

### ✅ **Free Tier:**
- **100 queries per minute**
- **Perfect for non-commercial use**
- **Your hackathon project qualifies!**

---

## 📺 YouTube Data API Setup

### **Step 1: Create Google Cloud Account**
1. Go to: https://console.cloud.google.com/
2. Sign in with your Google account
3. Click **"Create Project"** or select existing project
4. Name it: `BrandPulse` (or any name)
5. Click **"Create"**

### **Step 2: Enable YouTube Data API v3**
1. In Google Cloud Console, go to **"APIs & Services"** → **"Library"**
2. Search for: **"YouTube Data API v3"**
3. Click on it
4. Click **"Enable"**

### **Step 3: Create API Key**
1. Go to **"APIs & Services"** → **"Credentials"**
2. Click **"Create Credentials"** → **"API Key"**
3. Copy the API key (looks like: `AIzaSyAbc123...`)

### **Step 4: Restrict API Key (Recommended)**
1. Click **"Restrict Key"**
2. Under **"API restrictions"**, select **"Restrict key"**
3. Choose **"YouTube Data API v3"**
4. Click **"Save"**

### **Step 5: Add to .env**
Open `backend/.env` and add:

```env
YOUTUBE_API_KEY=your_api_key_here
```

### **Step 6: Add YouTube Ingester (I'll create this)**
The YouTube ingester code will be created separately.

### ✅ **Free Tier:**
- **10,000 units per day**
- **1 search = 100 units**
- **~100 searches per day**

---

## 🎨 Tumblr API Setup

### **Step 1: Create Tumblr Account**
1. Go to: https://www.tumblr.com/
2. Sign up or log in

### **Step 2: Register Application**
1. Go to: https://www.tumblr.com/oauth/apps
2. Click **"Register application"**
3. Fill in:
   - **Application name:** `BrandPulse`
   - **Application website:** (your GitHub repo or `http://localhost:8000`)
   - **Application description:** `Brand mention tracker`
   - **Default callback URL:** `http://localhost:8000`
4. Click **"Register"**

### **Step 3: Get API Keys**
After registration, you'll see:
- **OAuth Consumer Key** (this is your API key)
- **Secret Key** (keep this secret)

### **Step 4: Add to .env**
Open `backend/.env` and add:

```env
TUMBLR_API_KEY=your_oauth_consumer_key_here
TUMBLR_SECRET_KEY=your_secret_key_here
```

### **Step 5: Restart Backend**
Restart your backend server.

### ✅ **Free Tier:**
- **Unlimited requests** (with rate limits)
- **Good for non-commercial use**

---

## 📝 Medium RSS Setup

### ✅ **No API Key Needed!**

Medium provides RSS feeds per tag. Just add the RSS URL to your feeds list.

### **Step 1: Find Medium RSS Feed**
Medium RSS feeds follow this format:
```
https://medium.com/feed/tag/zomato
```

Or for a specific user:
```
https://medium.com/feed/@username
```

### **Step 2: Add to RSS Feeds List**
Edit `backend/app/ingest/rss.py`:

```python
RSS_FEEDS = [
    # ... existing feeds ...
    "https://medium.com/feed/tag/zomato",
    "https://medium.com/feed/tag/food-delivery",
]
```

### **Step 3: Restart Backend**
The RSS poller will automatically pick up new feeds.

### ✅ **Completely Free!**
- No API key needed
- No rate limits
- Just add RSS URLs

---

## 📊 Summary

### **Already Working (No Setup):**
- ✅ **RSS Feeds** - Active, no API key needed
- ✅ **NewsAPI** - Already configured

### **Easy Setup (10 minutes):**
- ⏳ **Reddit API** - Free, just need to create app
- ⏳ **Medium RSS** - Just add RSS URL

### **Optional (30 minutes):**
- 📝 **YouTube API** - Free tier, requires Google Cloud setup
- 📝 **Tumblr API** - Free, requires app registration

---

## 🚀 Quick Start Checklist

1. ✅ **RSS Feeds** - Already active, no action needed
2. ⏳ **Reddit API** - Follow steps above (10 min)
3. ⏳ **Medium RSS** - Add RSS URL to `rss.py` (2 min)
4. 📝 **YouTube API** - Optional, follow steps above (30 min)
5. 📝 **Tumblr API** - Optional, follow steps above (15 min)

---

## ❓ FAQ

**Q: Do I need all APIs?**
A: **No!** RSS + NewsAPI + Reddit is perfect. Others are optional.

**Q: Are RSS feeds free?**
A: **Yes!** Completely free, no API keys needed.

**Q: Is Reddit API free?**
A: **Yes!** 100 queries/minute for non-commercial use.

**Q: Do I need YouTube API?**
A: **Optional.** Only if you want video mentions.

**Q: How do I know if RSS is working?**
A: Check backend logs for "Starting RSS poller..." and "Fetched and processed X RSS entries"

---

## 🎯 Recommended Setup

**Minimum (Perfect for Hackathon):**
- ✅ NewsAPI (already working)
- ✅ RSS Feeds (already active)
- ⏳ Reddit API (10 min setup)

**Enhanced (If Time Permits):**
- Everything above
- ⏳ Medium RSS (2 min)
- 📝 YouTube API (30 min)

**Total Cost: $0/month** ✅

---

Need help with any step? Let me know!

