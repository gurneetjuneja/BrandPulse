# BrandPulse - Real-time Brand Mention & Reputation Tracker

![BrandPulse](https://img.shields.io/badge/Status-Active-success)
![License](https://img.shields.io/badge/License-MIT-blue)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![React](https://img.shields.io/badge/React-18.3-blue)

BrandPulse is a comprehensive, real-time brand monitoring and reputation tracking system built for the Zomato brand. It aggregates mentions from multiple sources (news, Reddit, social media), performs sentiment analysis, detects conversation spikes, and presents actionable insights through a professional dashboard.

## Features

### Core Functionality
- **Multi-Source Ingestion**: Automatically fetches mentions from NewsAPI, Reddit, RSS feeds, and optionally Twitter/X
- **Real-time Sentiment Analysis**: Classifies each mention as positive, neutral, or negative using NLP
- **Smart Clustering**: Groups similar mentions together using machine learning embeddings
- **Spike Detection**: Automatically detects unusual spikes in mention volume and creates alerts
- **Live Dashboard**: Real-time updates using Server-Sent Events (SSE)
- **Professional UI**: Clean, responsive interface with filtering and visualization

### Technical Highlights
- FastAPI backend with async processing
- React + TypeScript frontend with Tailwind CSS
- Supabase PostgreSQL database
- Sentence transformers for embeddings
- KMeans clustering for topic detection
- Mock data support for easy testing

## Architecture

```
┌─────────────────┐
│   Data Sources  │
│  NewsAPI        │
│  Reddit (PRAW)  │
│  RSS Feeds      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Ingestion     │
│   Workers       │
│  (Background)   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Processing    │
│  • Sentiment    │
│  • Embeddings   │
│  • Clustering   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Supabase DB   │
│   PostgreSQL    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   FastAPI       │
│   + SSE         │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  React Frontend │
│  (Dashboard)    │
└─────────────────┘
```

## Tech Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: Supabase (PostgreSQL)
- **NLP**:
  - sentence-transformers (embeddings)
  - TextBlob (sentiment analysis)
- **APIs**:
  - NewsAPI (news aggregation)
  - PRAW (Reddit)
  - httpx (HTTP client)
- **ML**: scikit-learn (clustering)

### Frontend
- **Framework**: React 18 + TypeScript
- **Styling**: Tailwind CSS
- **Icons**: Lucide React
- **Build Tool**: Vite
- **Real-time**: Server-Sent Events (SSE)

## Getting Started

### Prerequisites

- **Node.js** 18+ ([Download](https://nodejs.org/))
- **Python** 3.10+ ([Download](https://www.python.org/downloads/))
- **Git** ([Download](https://git-scm.com/))

### Installation

#### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd brandpulse
```

#### 2. Backend Setup

```bash
# Navigate to backend folder
cd backend

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.\.venv\Scripts\activate
# On Mac/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
cp .env.example .env
# Edit .env with your API keys (see API_SETUP_GUIDE.md)
```

#### 3. Frontend Setup

```bash
# Navigate to frontend folder (from project root)
cd ..  # if you're in backend/

# Install dependencies
npm install
```

### Configuration

#### API Keys (Optional)

The application works with mock data out of the box. For live data, obtain API keys:

1. **NewsAPI**: https://newsapi.org/ (free tier: 100 requests/day)
2. **Reddit API**: https://www.reddit.com/prefs/apps (create a "script" app)
3. **Twitter/X**: https://developer.twitter.com/ (optional, requires approval)

See [`API_SETUP_GUIDE.md`](./API_SETUP_GUIDE.md) for detailed, step-by-step instructions.

#### Environment Variables

Edit `backend/.env`:

```env
# Supabase (provided automatically)
SUPABASE_URL=your_supabase_url
SUPABASE_ANON_KEY=your_supabase_anon_key

# API Keys (get from API_SETUP_GUIDE.md)
NEWSAPI_KEY=your_newsapi_key
REDDIT_CLIENT_ID=your_reddit_client_id
REDDIT_CLIENT_SECRET=your_reddit_client_secret
REDDIT_USER_AGENT=brandpulse:v1.0 (by /u/yourusername)

# Optional
TWITTER_BEARER_TOKEN=your_twitter_token

# Configuration
BRAND_KEYWORDS=zomato,ZomatoIndia
SENTENCE_TRANSFORMER_MODEL=all-MiniLM-L6-v2
```

### Running the Application

#### Start Backend

```bash
cd backend
# Make sure virtual environment is activated
uvicorn app.main:app --reload --port 8000
```

Backend will be available at: http://localhost:8000

#### Start Frontend

In a new terminal:

```bash
npm run dev
```

Frontend will be available at: http://localhost:5173

### Accessing the Application

Open your browser and visit: **http://localhost:5173**

You should see the BrandPulse dashboard with live data streaming in!

## Usage

### Dashboard Features

1. **Stats Overview**: See total mentions and sentiment breakdown
2. **Live Feed**: Real-time stream of brand mentions from all sources
3. **Filtering**: Filter by source (News, Reddit) and sentiment (Positive, Negative, Neutral)
4. **Spike Alerts**: Get notified when unusual activity is detected

### API Endpoints

The backend exposes several REST endpoints:

- `GET /health` - Health check
- `GET /mentions?limit=50&source=newsapi&sentiment=positive` - Fetch mentions with filters
- `GET /stats` - Get sentiment statistics
- `GET /alerts` - Get spike alerts
- `GET /clusters` - Get topic clusters
- `GET /stream` - SSE endpoint for real-time updates
- `POST /trigger-clustering` - Manually trigger clustering job
- `POST /trigger-spike-detection` - Manually trigger spike detection

Example:
```bash
curl http://localhost:8000/stats
```

## Project Structure

```
brandpulse/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app entry point
│   │   ├── db.py                # Supabase client
│   │   ├── crud.py              # Database operations
│   │   ├── sse.py               # Server-Sent Events
│   │   ├── ingest/
│   │   │   ├── newsapi.py       # News ingestion
│   │   │   └── reddit.py        # Reddit ingestion
│   │   ├── processing/
│   │   │   ├── sentiment.py     # Sentiment analysis
│   │   │   └── embeddings.py    # Embedding generation
│   │   └── jobs/
│   │       ├── cluster_job.py   # Clustering job
│   │       └── spike_detector.py # Spike detection
│   ├── requirements.txt
│   └── .env.example
├── src/
│   ├── components/
│   │   ├── Dashboard.tsx        # Main dashboard
│   │   ├── StatsOverview.tsx    # Stats cards
│   │   ├── MentionsFeed.tsx     # Mentions feed
│   │   └── AlertsPanel.tsx      # Alerts sidebar
│   ├── hooks/
│   │   └── useSSE.ts            # SSE hook
│   ├── types.ts                 # TypeScript types
│   └── App.tsx                  # App entry point
├── API_SETUP_GUIDE.md
└── README.md
```

## How It Works

### 1. Data Ingestion
- Background workers poll NewsAPI and Reddit every 2-3 minutes
- Mock data is used if API keys aren't configured
- Each mention is deduplicated using external_id

### 2. Processing Pipeline
- **Sentiment Analysis**: TextBlob analyzes text polarity (-1 to +1)
- **Embeddings**: sentence-transformers converts text to 384-dim vectors
- **Storage**: Processed data saved to Supabase PostgreSQL

### 3. Analytics
- **Clustering**: KMeans groups similar mentions (runs every 10 min)
- **Spike Detection**: Statistical analysis detects volume anomalies (runs every 5 min)
- **Alerts**: Created when mentions spike above 2x mean or 3 standard deviations

### 4. Real-time Updates
- Server-Sent Events (SSE) push new mentions and alerts to frontend
- Frontend updates state without page refresh
- Filters applied client-side for instant response

## Development

### Running Tests

```bash
# Backend tests (if implemented)
cd backend
pytest

# Frontend type check
cd ..
npm run typecheck

# Linting
npm run lint
```

### Building for Production

```bash
# Build frontend
npm run build

# Backend runs with:
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Deployment

### Backend Deployment (Render/Railway)

1. Connect GitHub repository
2. Select backend folder
3. Set environment variables
4. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

### Frontend Deployment (Vercel)

1. Connect GitHub repository
2. Framework preset: Vite
3. Build command: `npm run build`
4. Output directory: `dist`
5. Set environment variable: `VITE_SUPABASE_URL`

## Troubleshooting

### Backend Issues

**"Module not found" errors**:
```bash
pip install -r requirements.txt
```

**Sentiment analysis errors**:
```bash
python -m textblob.download_corpora
```

**Database connection fails**:
- Check SUPABASE_URL and SUPABASE_ANON_KEY in .env
- Verify Supabase project is active

### Frontend Issues

**"Cannot connect to backend"**:
- Ensure backend is running on port 8000
- Check CORS settings in backend

**TypeScript errors**:
```bash
npm run typecheck
```

### No Live Data

This is normal if API keys aren't configured. The app uses mock data by default. To get live data:
1. Follow [`API_SETUP_GUIDE.md`](./API_SETUP_GUIDE.md)
2. Add API keys to `backend/.env`
3. Restart the backend server

## Performance Optimization

### Backend
- Background tasks run asynchronously
- Database queries are optimized with indexes
- Embeddings are cached once generated
- API calls are rate-limited

### Frontend
- React state updates are batched
- Lists use virtualization for large datasets
- SSE connection auto-reconnects on failure
- Memoization prevents unnecessary re-renders

## Future Enhancements

- [ ] Twitter/X streaming integration
- [ ] LLM-powered cluster summaries
- [ ] Email/Slack alert notifications
- [ ] Historical trend analysis
- [ ] Multi-brand support
- [ ] Export reports (PDF/CSV)
- [ ] Webhook integrations
- [ ] Advanced filtering (date ranges, keywords)
- [ ] Sentiment trend visualization
- [ ] User authentication

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.

## Acknowledgments

- Built for Zomato brand monitoring demonstration
- Uses open-source libraries and free-tier APIs
- Designed for hackathon/learning purposes

## Contact

For questions or issues, please open a GitHub issue or contact the maintainer.

---

**Note**: This is a demonstration project. For production use, implement proper authentication, rate limiting, error handling, and monitoring.
