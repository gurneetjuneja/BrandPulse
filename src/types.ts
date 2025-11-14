export interface Mention {
  id: string;
  external_id?: string;
  source: string;
  text: string;
  url?: string;
  author?: string;
  published_at: string;
  sentiment: 'positive' | 'neutral' | 'negative';
  sentiment_score?: number;
  cluster_id?: number;
  created_at: string;
}

export interface Alert {
  id: string;
  brand: string;
  start_time: string;
  metric: string;
  value: number;
  notes: string;
  created_at: string;
}

export interface Stats {
  total: number;
  sentiment_counts: {
    positive: number;
    neutral: number;
    negative: number;
  };
}

export interface Cluster {
  cluster_id: number;
  count: number;
  sample_texts: string[];
}
