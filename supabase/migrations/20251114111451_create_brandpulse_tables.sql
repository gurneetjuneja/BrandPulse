/*
  # BrandPulse Database Schema

  1. New Tables
    - `mentions`
      - `id` (uuid, primary key) - unique identifier
      - `external_id` (text) - external source ID (tweet ID, article URL hash, etc.)
      - `source` (text) - source of mention (newsapi, reddit, rss, x)
      - `text` (text) - content of the mention
      - `url` (text) - link to original mention
      - `author` (text) - author/username
      - `published_at` (timestamptz) - when mention was published
      - `sentiment` (text) - positive, neutral, or negative
      - `sentiment_score` (float) - sentiment confidence score
      - `embedding` (jsonb) - vector embedding for clustering
      - `cluster_id` (int) - assigned cluster number
      - `created_at` (timestamptz) - when record was created
    
    - `alerts`
      - `id` (uuid, primary key)
      - `brand` (text) - brand keyword that triggered alert
      - `start_time` (timestamptz) - when spike started
      - `metric` (text) - metric type (e.g., mentions/hour)
      - `value` (float) - metric value
      - `notes` (text) - alert details
      - `created_at` (timestamptz) - when alert was created

  2. Security
    - Enable RLS on both tables
    - Public read access for demo purposes (hackathon MVP)
    - In production, restrict to authenticated users

  3. Indexes
    - Index on source, sentiment, and published_at for fast queries
    - Index on external_id for deduplication
*/

-- Create mentions table
CREATE TABLE IF NOT EXISTS mentions (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  external_id text,
  source text NOT NULL,
  text text NOT NULL,
  url text,
  author text,
  published_at timestamptz DEFAULT now(),
  sentiment text,
  sentiment_score float,
  embedding jsonb,
  cluster_id int,
  created_at timestamptz DEFAULT now()
);

-- Create alerts table
CREATE TABLE IF NOT EXISTS alerts (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  brand text NOT NULL,
  start_time timestamptz DEFAULT now(),
  metric text NOT NULL,
  value float NOT NULL,
  notes text DEFAULT '',
  created_at timestamptz DEFAULT now()
);

-- Create indexes for performance
CREATE INDEX IF NOT EXISTS idx_mentions_source ON mentions(source);
CREATE INDEX IF NOT EXISTS idx_mentions_sentiment ON mentions(sentiment);
CREATE INDEX IF NOT EXISTS idx_mentions_published ON mentions(published_at DESC);
CREATE INDEX IF NOT EXISTS idx_mentions_external ON mentions(external_id);
CREATE INDEX IF NOT EXISTS idx_mentions_cluster ON mentions(cluster_id);
CREATE INDEX IF NOT EXISTS idx_alerts_brand ON alerts(brand);
CREATE INDEX IF NOT EXISTS idx_alerts_created ON alerts(created_at DESC);

-- Enable Row Level Security
ALTER TABLE mentions ENABLE ROW LEVEL SECURITY;
ALTER TABLE alerts ENABLE ROW LEVEL SECURITY;

-- Public read access for demo (hackathon MVP)
CREATE POLICY "Public read access for mentions"
  ON mentions FOR SELECT
  TO anon
  USING (true);

CREATE POLICY "Public insert access for mentions"
  ON mentions FOR INSERT
  TO anon
  WITH CHECK (true);

CREATE POLICY "Public read access for alerts"
  ON alerts FOR SELECT
  TO anon
  USING (true);

CREATE POLICY "Public insert access for alerts"
  ON alerts FOR INSERT
  TO anon
  WITH CHECK (true);