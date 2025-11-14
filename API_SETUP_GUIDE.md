# BrandPulse API Setup Guide

This guide provides baby-step instructions for obtaining all the API keys you need to make BrandPulse fully functional.

## Table of Contents
1. [NewsAPI Setup](#1-newsapi-setup)
2. [Reddit API Setup](#2-reddit-api-setup)
3. [Twitter/X API Setup (Optional)](#3-twitterx-api-setup-optional)
4. [Environment Configuration](#4-environment-configuration)

---

## 1. NewsAPI Setup

NewsAPI provides access to news articles and blog posts from thousands of sources.

### Step-by-Step Instructions:

1. **Go to NewsAPI Website**
   - Open your browser and visit: https://newsapi.org/

2. **Click "Get API Key"**
   - On the homepage, click the "Get API Key" button (usually in the top right corner)

3. **Register for a Free Account**
   - Fill in the registration form:
     - Your email address
     - Choose a password
     - Your first and last name
   - Click "Submit"

4. **Verify Your Email**
   - Check your email inbox for a verification email from NewsAPI
   - Click the verification link in the email

5. **Get Your API Key**
   - Once verified, log in to https://newsapi.org/
   - Your API key will be displayed on your dashboard
   - It looks like: `a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6`

6. **Copy Your API Key**
   - Click the copy button or manually select and copy the key
   - Save it temporarily in a notepad

### Free Tier Limits:
- 100 requests per day
- 1 request per second
- Perfect for development and testing

---

## 2. Reddit API Setup

Reddit API allows you to search and fetch posts and comments from Reddit.

### Step-by-Step Instructions:

1. **Log in to Reddit**
   - Go to: https://www.reddit.com/
   - Log in with your Reddit account (or create one if you don't have it)

2. **Navigate to App Preferences**
   - Go to: https://www.reddit.com/prefs/apps
   - Scroll to the bottom of the page

3. **Create a New Application**
   - Click "create another app..." or "are you a developer? create an app..." button

4. **Fill in the Application Details**
   - **Name**: Enter `BrandPulse Monitor` (or any name you prefer)
   - **App type**: Select **"script"** (this is important!)
   - **Description**: Optional, you can leave it blank or write "Brand mention tracker"
   - **About URL**: Leave blank or enter any URL
   - **Redirect URI**: Enter `http://localhost:8000` (required, even though we won't use it)
   - Click "create app"

5. **Get Your Credentials**
   After creating the app, you'll see:

   ```
   BrandPulse Monitor
   personal use script
   [14 character string]          ← This is your CLIENT_ID

   secret: [27 character string]  ← This is your CLIENT_SECRET
   ```

6. **Copy Your Credentials**
   - **CLIENT_ID**: The string under "personal use script" (14 characters)
   - **CLIENT_SECRET**: The string after "secret:" (27 characters)
   - Save both in a notepad

7. **Create Your User Agent String**
   - Format: `platform:app_name:version (by /u/your_reddit_username)`
   - Example: `windows:brandpulse:v1.0 (by /u/johndoe)`
   - You'll use this as `REDDIT_USER_AGENT`

### Important Notes:
- Keep your CLIENT_SECRET private
- The "script" type is correct for personal use
- No rate limit worries for moderate usage

---

## 3. Twitter/X API Setup (Optional)

Twitter/X API is optional but provides high-quality social media mentions.

### Important Note:
Twitter/X API access has become more restricted and may require payment. As of 2024:
- Free tier is very limited
- Basic tier costs $100/month
- You may want to skip this for initial development

### If You Want to Try:

1. **Go to Twitter Developer Portal**
   - Visit: https://developer.twitter.com/

2. **Apply for Developer Access**
   - Click "Sign up" or "Apply for access"
   - Log in with your Twitter/X account

3. **Fill Out the Application**
   - Describe your use case: "Building a brand monitoring tool for academic/learning purposes"
   - Explain you'll search for brand mentions and perform sentiment analysis
   - Be honest and detailed

4. **Wait for Approval**
   - Can take from a few hours to several days
   - You'll receive an email notification

5. **Get Your Bearer Token**
   - Once approved, create a new app in the developer portal
   - Navigate to "Keys and tokens"
   - Generate and copy your "Bearer Token"

### Recommendation:
**Skip Twitter/X for now**. The application works perfectly with just NewsAPI and Reddit. You can always add Twitter later if needed.

---

## 4. Environment Configuration

Once you have your API keys, configure them in your project.

### Step-by-Step:

1. **Navigate to Backend Folder**
   ```bash
   cd backend
   ```

2. **Copy the Example Environment File**
   ```bash
   cp .env.example .env
   ```

3. **Open the .env File**
   - Windows: Open with Notepad
   - Mac/Linux: Use any text editor

4. **Fill in Your API Keys**

   Replace the placeholder values with your actual keys:

   ```env
   # Supabase Configuration (automatically provided by the system)
   SUPABASE_URL=your_supabase_url
   SUPABASE_ANON_KEY=your_supabase_anon_key

   # NewsAPI - Paste your key here
   NEWSAPI_KEY=a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6

   # Reddit API - Paste your credentials here
   REDDIT_CLIENT_ID=AbCdEfGhIjKlMn
   REDDIT_CLIENT_SECRET=OpQrStUvWxYz123456789AbCdEf
   REDDIT_USER_AGENT=windows:brandpulse:v1.0 (by /u/yourusername)

   # Twitter/X API (optional - leave blank if not using)
   TWITTER_BEARER_TOKEN=

   # Processing Configuration (leave as is)
   SENTENCE_TRANSFORMER_MODEL=all-MiniLM-L6-v2
   BRAND_KEYWORDS=zomato,ZomatoIndia,zomato_reviews

   # Server Configuration (leave as is)
   PORT=8000
   ```

5. **Save the File**
   - Make sure there are no extra spaces
   - Don't use quotes around the values
   - Save and close the file

6. **Verify Configuration**
   ```bash
   # The application will validate your keys when it starts
   # You'll see error messages if something is wrong
   ```

---

## What Happens Without API Keys?

The application is designed to work even without API keys:

- **Without NewsAPI**: The app uses mock news data for demonstration
- **Without Reddit API**: The app uses mock Reddit posts for demonstration
- **Without Twitter API**: The app simply doesn't fetch Twitter mentions (not required)

This means you can run and test the application immediately, then add real API keys later to get live data.

---

## Troubleshooting

### NewsAPI Issues:
- **Error: "Invalid API key"**: Double-check you copied the entire key
- **Error: "Rate limit exceeded"**: You've used your 100 daily requests (wait 24 hours or upgrade)
- **Solution**: Verify your key at https://newsapi.org/account

### Reddit Issues:
- **Error: "Invalid credentials"**: Make sure you selected "script" as app type
- **Error: "401 Unauthorized"**: Check that CLIENT_ID and CLIENT_SECRET are correct
- **Solution**: Delete and recreate the Reddit app if needed

### General Issues:
- Make sure there are no spaces before or after your API keys in the `.env` file
- Ensure the `.env` file is in the `backend/` folder, not the project root
- Restart the backend server after changing the `.env` file

---

## Testing Your Setup

1. **Start the Backend Server**
   ```bash
   cd backend
   python -m venv .venv
   # Windows:
   .\.venv\Scripts\activate
   # Mac/Linux:
   source .venv/bin/activate

   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```

2. **Check the Logs**
   - You should see messages like "Starting NewsAPI poller..." and "Starting Reddit poller..."
   - If you see "using mock data", it means that API key isn't configured (which is okay for testing)

3. **Visit the Dashboard**
   - Open http://localhost:5173 in your browser
   - You should see mentions appearing (either real or mock data)

---

## Need Help?

If you encounter any issues:

1. Check the server logs in your terminal
2. Verify your API keys are correct
3. Make sure the `.env` file is properly formatted
4. Try using mock data first (don't configure any API keys) to verify the application works

The application is designed to be forgiving - it will work with partial or no API configuration, so you can set things up gradually.
