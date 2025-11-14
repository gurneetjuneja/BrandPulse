import { useState, useEffect, useCallback } from 'react';
import Dashboard from './components/Dashboard';
import { Mention, Alert, Stats } from './types';
import { useSSE } from './hooks/useSSE';

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000';

function App() {
  const [mentions, setMentions] = useState<Mention[]>([]);
  const [alerts, setAlerts] = useState<Alert[]>([]);
  const [stats, setStats] = useState<Stats>({
    total: 0,
    sentiment_counts: { positive: 0, neutral: 0, negative: 0 }
  });
  const [loading, setLoading] = useState(true);

  const fetchData = useCallback(async () => {
    try {
      const [mentionsRes, statsRes, alertsRes] = await Promise.all([
        fetch(`${API_BASE}/mentions?limit=200`), // Increased limit to get all mentions
        fetch(`${API_BASE}/stats`),
        fetch(`${API_BASE}/alerts`)
      ]);

      if (mentionsRes.ok) {
        const data = await mentionsRes.json();
        // Merge with existing mentions to prevent data loss
        setMentions(prev => {
          const existingIds = new Set(prev.map(m => m.id));
          const newMentions = data.filter((m: Mention) => !existingIds.has(m.id));
          // Combine and sort by published_at descending
          const combined = [...prev, ...newMentions];
          // Remove duplicates by ID
          const unique = Array.from(new Map(combined.map(m => [m.id, m])).values());
          // Sort by published_at (most recent first)
          return unique.sort((a, b) => {
            const dateA = a.published_at ? new Date(a.published_at).getTime() : 0;
            const dateB = b.published_at ? new Date(b.published_at).getTime() : 0;
            return dateB - dateA;
          }).slice(0, 200); // Keep top 200
        });
      }

      if (statsRes.ok) {
        const data = await statsRes.json();
        setStats(data);
      }

      if (alertsRes.ok) {
        const data = await alertsRes.json();
        setAlerts(prev => {
          const existingIds = new Set(prev.map(a => a.id));
          const newAlerts = data.filter((a: Alert) => !existingIds.has(a.id));
          return [...prev, ...newAlerts].slice(0, 50);
        });
      }
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchData();
  }, [fetchData]);

  const handleSSEMessage = useCallback((data: any) => {
    if (data.type === 'mention') {
      setMentions(prev => {
        // Check if mention already exists
        const exists = prev.some(m => m.id === data.payload.id);
        if (exists) return prev;
        
        // Add new mention at the top
        return [data.payload, ...prev].slice(0, 200);
      });
      
      // Update stats
      setStats(prev => ({
        total: prev.total + 1,
        sentiment_counts: {
          ...prev.sentiment_counts,
          [data.payload.sentiment]: (prev.sentiment_counts[data.payload.sentiment as keyof typeof prev.sentiment_counts] || 0) + 1
        }
      }));
    } else if (data.type === 'alert') {
      setAlerts(prev => {
        // Check if alert already exists
        const exists = prev.some(a => a.id === data.payload.id);
        if (exists) return prev;
        
        return [data.payload, ...prev].slice(0, 50);
      });
    }
  }, []);

  useSSE(`${API_BASE}/stream`, handleSSEMessage);

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-slate-100">
      <header className="bg-white border-b border-gray-200 shadow-sm sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-gradient-to-br from-blue-600 to-blue-700 rounded-lg flex items-center justify-center">
                <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                </svg>
              </div>
              <div>
                <h1 className="text-2xl font-bold text-gray-900">BrandPulse</h1>
                <p className="text-sm text-gray-600">Zomato Brand Monitoring</p>
              </div>
            </div>
            <div className="flex items-center gap-4">
              <div className="flex items-center gap-2 px-3 py-1.5 bg-green-50 text-green-700 rounded-full text-sm font-medium">
                <span className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></span>
                Live
              </div>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {loading ? (
          <div className="flex items-center justify-center h-96">
            <div className="text-center">
              <div className="w-16 h-16 border-4 border-blue-600 border-t-transparent rounded-full animate-spin mx-auto"></div>
              <p className="mt-4 text-gray-600">Loading dashboard...</p>
            </div>
          </div>
        ) : (
          <Dashboard mentions={mentions} alerts={alerts} stats={stats} />
        )}
      </main>
    </div>
  );
}

export default App;
