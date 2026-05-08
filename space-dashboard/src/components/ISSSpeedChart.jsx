import {
  Chart as ChartJS,
  CategoryScale, LinearScale, PointElement,
  LineElement, Title, Tooltip, Legend, Filler,
} from 'chart.js';
import { Line } from 'react-chartjs-2';

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend, Filler);

export default function ISSSpeedChart({ speedHistory }) {
  if (!speedHistory?.length) {
    return (
      <div style={{
        height: '100%', minHeight: 300,
        display: 'flex', alignItems: 'center', justifyContent: 'center',
        color: 'var(--text-muted)', fontSize: '0.85rem', flexDirection: 'column', gap: 8,
      }}>
        <span style={{ fontSize: 32 }}>📡</span>
        <p>Collecting speed data…</p>
        <p style={{ fontSize: '0.75rem' }}>Updates every 15 seconds</p>
      </div>
    );
  }

  const data = {
    labels: speedHistory.map(s => s.time),
    datasets: [
      {
        label: 'ISS Speed (km/h)',
        data: speedHistory.map(s => s.speed),
        borderColor: '#ef4444',
        backgroundColor: 'rgba(239, 68, 68, 0.08)',
        borderWidth: 2,
        pointRadius: 3,
        pointBackgroundColor: '#ef4444',
        pointBorderColor: '#fff',
        pointBorderWidth: 1,
        pointHoverRadius: 5,
        fill: true,
        tension: 0.3,
      },
    ],
  };

  const allSpeeds = speedHistory.map(s => s.speed).filter(Boolean);
  const minSpeed = allSpeeds.length ? Math.min(...allSpeeds) - 200 : 24000;
  const maxSpeed = allSpeeds.length ? Math.max(...allSpeeds) + 200 : 28000;

  const options = {
    responsive: true,
    maintainAspectRatio: false,
    interaction: { mode: 'index', intersect: false },
    plugins: {
      legend: {
        display: true,
        position: 'top',
        labels: {
          color: 'var(--text-secondary)',
          font: { family: 'Inter', size: 12 },
          boxWidth: 32,
          boxHeight: 3,
          padding: 16,
          usePointStyle: false,
        },
      },
      tooltip: {
        backgroundColor: 'var(--bg-card)',
        titleColor: 'var(--text-primary)',
        bodyColor: 'var(--text-secondary)',
        borderColor: 'rgba(239,68,68,0.3)',
        borderWidth: 1,
        padding: 12,
        cornerRadius: 8,
        callbacks: {
          label: ctx => ` ${ctx.parsed.y.toLocaleString()} km/h`,
        },
      },
    },
    scales: {
      x: {
        ticks: {
          color: '#64748b',
          font: { size: 10 },
          maxTicksLimit: 8,
          maxRotation: 45,
        },
        grid: { color: 'rgba(99,179,237,0.06)' },
        border: { color: 'rgba(99,179,237,0.1)' },
      },
      y: {
        min: minSpeed,
        max: maxSpeed,
        ticks: {
          color: '#64748b',
          font: { size: 10 },
          callback: val => val.toLocaleString(),
        },
        grid: { color: 'rgba(99,179,237,0.06)' },
        border: { color: 'rgba(99,179,237,0.1)' },
      },
    },
  };

  return (
    <div style={{ height: '100%', minHeight: 300, padding: '4px 0' }}>
      <Line data={data} options={options} />
    </div>
  );
}
