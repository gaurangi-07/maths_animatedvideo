import {
  Chart as ChartJS, CategoryScale, LinearScale, PointElement,
  LineElement, ArcElement, Title, Tooltip, Legend, Filler,
} from 'chart.js';
import { Line, Doughnut } from 'react-chartjs-2';
import { CATEGORY_COLORS, NEWS_CATEGORIES } from '../utils/helpers';
import './ChartsSection.css';

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, ArcElement, Title, Tooltip, Legend, Filler);

const chartDefaults = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      labels: { color: '#94a3b8', font: { family: 'Inter', size: 12 }, padding: 16 },
    },
    tooltip: {
      backgroundColor: '#1a2235',
      titleColor: '#e2e8f0',
      bodyColor: '#94a3b8',
      borderColor: 'rgba(99,179,237,0.2)',
      borderWidth: 1,
      padding: 12,
      cornerRadius: 8,
    },
  },
};

export function SpeedChart({ speedHistory }) {
  if (!speedHistory?.length) return (
    <div className="empty-state"><p>Collecting speed data…</p></div>
  );

  const data = {
    labels: speedHistory.map(s => s.time),
    datasets: [{
      label: 'ISS Speed (km/h)',
      data: speedHistory.map(s => s.speed),
      borderColor: '#06b6d4',
      backgroundColor: 'rgba(6,182,212,0.08)',
      borderWidth: 2,
      pointRadius: 3,
      pointBackgroundColor: '#06b6d4',
      fill: true,
      tension: 0.4,
    }],
  };

  const options = {
    ...chartDefaults,
    scales: {
      x: {
        ticks: { color: '#64748b', font: { size: 10 }, maxTicksLimit: 8 },
        grid: { color: 'rgba(99,179,237,0.06)' },
      },
      y: {
        ticks: { color: '#64748b', font: { size: 10 } },
        grid: { color: 'rgba(99,179,237,0.06)' },
        min: 20000,
        max: 35000,
      },
    },
  };

  return (
    <div className="card chart-card">
      <div className="card-header">
        <span className="card-title">⚡ ISS Speed Over Time</span>
        <span className="badge badge-cyan">{speedHistory.length} readings</span>
      </div>
      <div style={{ height: 280 }}>
        <Line data={data} options={options} />
      </div>
    </div>
  );
}

export function NewsDistributionChart({ categoryStats, onCategoryClick }) {
  const cats = NEWS_CATEGORIES;
  const counts = cats.map(c => categoryStats[c] || 5);
  const colors = cats.map(c => CATEGORY_COLORS[c] || '#64748b');

  const data = {
    labels: cats.map(c => c.charAt(0).toUpperCase() + c.slice(1)),
    datasets: [{
      data: counts,
      backgroundColor: colors.map(c => c + 'cc'),
      borderColor: colors,
      borderWidth: 2,
      hoverOffset: 8,
    }],
  };

  const options = {
    ...chartDefaults,
    plugins: {
      ...chartDefaults.plugins,
      legend: {
        position: 'right',
        labels: { color: '#94a3b8', font: { family: 'Inter', size: 12 }, padding: 12, boxWidth: 14 },
      },
    },
    onClick: (_, elements) => {
      if (elements.length && onCategoryClick) {
        onCategoryClick(cats[elements[0].index]);
      }
    },
  };

  return (
    <div className="card chart-card">
      <div className="card-header">
        <span className="card-title">📊 News Distribution</span>
        <span className="badge badge-purple">Click slice to filter</span>
      </div>
      <div style={{ height: 280 }}>
        <Doughnut data={data} options={options} />
      </div>
    </div>
  );
}

export default function ChartsSection({ speedHistory, categoryStats, onCategoryClick }) {
  return (
    <div className="charts-section fade-in">
      <h2 className="section-title">📈 Analytics & Visualizations</h2>
      <div className="charts-grid">
        <SpeedChart speedHistory={speedHistory} />
        <NewsDistributionChart categoryStats={categoryStats} onCategoryClick={onCategoryClick} />
      </div>
    </div>
  );
}
