import { Mention, Alert, Stats } from '../types';
import StatsOverview from './StatsOverview';
import MentionsFeed from './MentionsFeed';
import AlertsPanel from './AlertsPanel';

interface DashboardProps {
  mentions: Mention[];
  alerts: Alert[];
  stats: Stats;
}

export default function Dashboard({ mentions, alerts, stats }: DashboardProps) {
  return (
    <div className="space-y-6">
      <StatsOverview stats={stats} />

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <MentionsFeed mentions={mentions} />
        </div>
        <div className="lg:col-span-1">
          <AlertsPanel alerts={alerts} />
        </div>
      </div>
    </div>
  );
}
