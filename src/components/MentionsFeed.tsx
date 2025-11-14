import { useState } from 'react';
import { Mention } from '../types';
import { ExternalLink, Twitter, Globe, MessageCircle } from 'lucide-react';

interface MentionsFeedProps {
  mentions: Mention[];
}

export default function MentionsFeed({ mentions }: MentionsFeedProps) {
  const [filter, setFilter] = useState<string>('all');
  const [sentimentFilter, setSentimentFilter] = useState<string>('all');

  const filteredMentions = mentions.filter(mention => {
    const sourceMatch = filter === 'all' || mention.source === filter;
    const sentimentMatch = sentimentFilter === 'all' || mention.sentiment === sentimentFilter;
    return sourceMatch && sentimentMatch;
  });

  const getSourceIcon = (source: string) => {
    switch (source) {
      case 'newsapi':
        return <Globe className="w-4 h-4" />;
      case 'reddit':
        return <MessageCircle className="w-4 h-4" />;
      case 'x':
      case 'twitter':
        return <Twitter className="w-4 h-4" />;
      default:
        return <Globe className="w-4 h-4" />;
    }
  };

  const getSentimentColor = (sentiment: string) => {
    switch (sentiment) {
      case 'positive':
        return 'text-green-600 bg-green-50 border-green-200';
      case 'negative':
        return 'text-red-600 bg-red-50 border-red-200';
      default:
        return 'text-gray-600 bg-gray-50 border-gray-200';
    }
  };

  const formatDate = (dateString: string | null | undefined) => {
    if (!dateString) return 'Recently';
    
    try {
      const date = new Date(dateString);
      
      // Check if date is valid
      if (isNaN(date.getTime())) {
        return 'Recently';
      }
      
      const now = new Date();
      const diff = now.getTime() - date.getTime();
      
      // Check if date is in the future (invalid)
      if (diff < 0) {
        return 'Recently';
      }
      
      const minutes = Math.floor(diff / 60000);
      const hours = Math.floor(minutes / 60);
      const days = Math.floor(hours / 24);
      const weeks = Math.floor(days / 7);
      const months = Math.floor(days / 30);

      if (minutes < 1) return 'Just now';
      if (minutes < 60) return `${minutes}m ago`;
      if (hours < 24) return `${hours}h ago`;
      if (days < 7) return `${days}d ago`;
      if (weeks < 4) return `${weeks}w ago`;
      if (months < 12) return `${months}mo ago`;
      return `${Math.floor(days / 365)}y ago`;
    } catch {
      return 'Recently';
    }
  };

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-200">
      <div className="p-6 border-b border-gray-200">
        <h2 className="text-xl font-bold text-gray-900">Live Mentions</h2>
        <p className="text-sm text-gray-600 mt-1">Real-time brand mentions from multiple sources</p>

        <div className="mt-4 flex flex-wrap gap-2">
          <button
            onClick={() => setFilter('all')}
            className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${
              filter === 'all'
                ? 'bg-blue-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            All Sources
          </button>
          <button
            onClick={() => setFilter('newsapi')}
            className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${
              filter === 'newsapi'
                ? 'bg-blue-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            News
          </button>
          <button
            onClick={() => setFilter('reddit')}
            className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${
              filter === 'reddit'
                ? 'bg-blue-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            Reddit
          </button>

          <div className="w-px h-8 bg-gray-300 mx-2"></div>

          <button
            onClick={() => setSentimentFilter('all')}
            className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${
              sentimentFilter === 'all'
                ? 'bg-blue-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            All Sentiment
          </button>
          <button
            onClick={() => setSentimentFilter('positive')}
            className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${
              sentimentFilter === 'positive'
                ? 'bg-green-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            Positive
          </button>
          <button
            onClick={() => setSentimentFilter('negative')}
            className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${
              sentimentFilter === 'negative'
                ? 'bg-red-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            Negative
          </button>
        </div>
      </div>

      <div className="divide-y divide-gray-200 max-h-[600px] overflow-y-auto">
        {filteredMentions.length === 0 && mentions.length > 0 ? (
          <div className="p-8 text-center text-gray-500">
            <MessageCircle className="w-12 h-12 mx-auto mb-3 opacity-50" />
            <p>No mentions match your filters</p>
            <p className="text-sm mt-1">Try adjusting your filters</p>
          </div>
        ) : filteredMentions.length === 0 && mentions.length === 0 ? (
          <div className="p-8 text-center text-gray-500">
            <MessageCircle className="w-12 h-12 mx-auto mb-3 opacity-50" />
            <p>No mentions yet</p>
            <p className="text-sm mt-1">Data will appear here as mentions are detected</p>
          </div>
        ) : (
          filteredMentions.map((mention) => (
            <div
              key={mention.id}
              className="p-4 hover:bg-gray-50 transition-colors"
            >
              <div className="flex items-start justify-between gap-3">
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2 mb-2">
                    <span className="flex items-center gap-1 text-xs font-medium text-gray-600 bg-gray-100 px-2 py-1 rounded">
                      {getSourceIcon(mention.source)}
                      {mention.source}
                    </span>
                    <span
                      className={`px-2 py-1 rounded text-xs font-medium border ${getSentimentColor(
                        mention.sentiment
                      )}`}
                    >
                      {mention.sentiment}
                    </span>
                    <span className="text-xs text-gray-500">
                      {formatDate(mention.published_at)}
                    </span>
                  </div>

                  <p className="text-sm text-gray-900 leading-relaxed mb-2">
                    {mention.text}
                  </p>

                  {mention.author && (
                    <p className="text-xs text-gray-500">
                      by {mention.author}
                    </p>
                  )}
                </div>

                {mention.url && (
                  <a
                    href={mention.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="flex-shrink-0 p-2 text-gray-400 hover:text-blue-600 hover:bg-blue-50 rounded-lg transition-colors"
                    title="View original"
                  >
                    <ExternalLink className="w-4 h-4" />
                  </a>
                )}
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
}
