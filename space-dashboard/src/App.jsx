import { useState, useCallback } from 'react';
import { Toaster } from 'react-hot-toast';
import { ThemeProvider } from './context/ThemeContext';
import { useTheme } from './context/ThemeContext';
import { useISSTracker, usePeopleInSpace } from './hooks/useISS';
import { useNews } from './hooks/useNews';
import { Sun, Moon, Satellite, RefreshCw, MapPin, Zap, Globe, Navigation, Users } from 'lucide-react';
import ISSMap from './components/ISSMap';
import ISSSpeedChart from './components/ISSSpeedChart';
import NewsSection from './components/NewsSection';
import Chatbot from './components/Chatbot';
import { formatTime } from './utils/helpers';
import './App.css';

function SpaceHeader() {
  const { theme, toggleTheme } = useTheme();
  return (
    <header className="app-header">
      <div className="header-inner">
        <div className="header-brand">
          <span className="brand-emoji">🛸</span>
          <div>
            <h1 className="header-title">Space Dashboard</h1>
            <div className="header-live"><span className="live-dot" />LIVE</div>
          </div>
        </div>
        <div className="header-right">
          <div className="header-badge">ISS Tracker + News + AI</div>
          <button id="theme-toggle-btn" className="theme-btn" onClick={toggleTheme} aria-label="Toggle theme">
            {theme === 'dark' ? <Sun size={18} /> : <Moon size={18} />}
          </button>
        </div>
      </div>
    </header>
  );
}

function StatPill({ icon, label, value, color }) {
  return (
    <div className="stat-pill" style={{ '--pill-color': color }}>
      <span className="stat-pill-icon">{icon}</span>
      <div>
        <div className="stat-pill-label">{label}</div>
        <div className="stat-pill-value">{value}</div>
      </div>
    </div>
  );
}

function RightSidebar({ issData, people, pCount }) {
  const { position, speed, speedHistory, location, totalTracked, lastUpdated, loading, refresh } = issData;

  return (
    <aside className="right-sidebar">

      {/* Speed Trend */}
      <div className="sidebar-card">
        <div className="sidebar-card-header">
          <span className="sidebar-card-title">⚡ ISS Speed Trend</span>
          <span className="badge badge-orange">{speedHistory.length} pts</span>
        </div>
        <div style={{ height: 220 }}>
          <ISSSpeedChart speedHistory={speedHistory} />
        </div>
      </div>

      {/* Trajectory Info */}
      <div className="sidebar-card">
        <div className="sidebar-card-header">
          <span className="sidebar-card-title">📡 Trajectory Info</span>
          <button id="iss-refresh-sidebar-btn" className="icon-btn" onClick={refresh} title="Refresh ISS">
            <RefreshCw size={14} className={loading ? 'spin' : ''} />
          </button>
        </div>
        <div className="traj-grid">
          <div className="traj-item">
            <span className="traj-label"><MapPin size={12} /> Latitude</span>
            <span className="traj-value blue">{loading ? '…' : `${position?.lat?.toFixed(4) ?? '—'}°`}</span>
          </div>
          <div className="traj-item">
            <span className="traj-label"><Globe size={12} /> Longitude</span>
            <span className="traj-value cyan">{loading ? '…' : `${position?.lng?.toFixed(4) ?? '—'}°`}</span>
          </div>
          <div className="traj-item">
            <span className="traj-label"><Zap size={12} /> Speed</span>
            <span className="traj-value orange">{loading ? '…' : `${speed.toLocaleString()} km/h`}</span>
          </div>
          <div className="traj-item">
            <span className="traj-label"><Navigation size={12} /> Location</span>
            <span className="traj-value green" style={{ fontSize: '0.75rem' }}>{loading ? '…' : location}</span>
          </div>
          <div className="traj-item">
            <span className="traj-label">📍 Tracked</span>
            <span className="traj-value">{totalTracked} / 15 pts</span>
          </div>
          <div className="traj-item">
            <span className="traj-label">🕐 Updated</span>
            <span className="traj-value">{lastUpdated ? formatTime(lastUpdated) : '—'}</span>
          </div>
          <div className="traj-item">
            <span className="traj-label">🏔️ Altitude</span>
            <span className="traj-value">~408 km</span>
          </div>
          <div className="traj-item">
            <span className="traj-label">🔄 Orbital</span>
            <span className="traj-value">~92 min</span>
          </div>
        </div>
      </div>

      {/* People in Space */}
      <div className="sidebar-card">
        <div className="sidebar-card-header">
          <span className="sidebar-card-title"><Users size={15} /> People in Space</span>
          <span className="badge badge-purple">{pCount} total</span>
        </div>
        <div className="astronaut-scroll">
          {people.map((p, i) => (
            <div key={i} className="astronaut-row">
              <div className="astro-avatar">{p.name.charAt(0)}</div>
              <div>
                <div className="astro-name">{p.name}</div>
                <div className="astro-craft">{p.craft}</div>
              </div>
            </div>
          ))}
        </div>
      </div>

    </aside>
  );
}

function Dashboard() {
  const [newsArticles, setNewsArticles] = useState([]);
  const issData = useISSTracker();
  const { people, count: pCount } = usePeopleInSpace();

  const handleArticlesUpdate = useCallback((articles) => {
    setNewsArticles(articles);
  }, []);

  return (
    <div className="app-root">
      <SpaceHeader />

      {/* Top stats bar */}
      <div className="stats-bar">
        <StatPill icon={<MapPin size={14} />} label="Latitude" value={issData.loading ? '…' : `${issData.position?.lat?.toFixed(3) ?? '—'}°`} color="var(--accent-blue)" />
        <StatPill icon={<Globe size={14} />} label="Longitude" value={issData.loading ? '…' : `${issData.position?.lng?.toFixed(3) ?? '—'}°`} color="var(--accent-cyan)" />
        <StatPill icon={<Zap size={14} />} label="Speed" value={issData.loading ? '…' : `${issData.speed.toLocaleString()} km/h`} color="var(--accent-orange)" />
        <StatPill icon={<Navigation size={14} />} label="Location" value={issData.loading ? '…' : issData.location} color="var(--accent-green)" />
        <StatPill icon={<Users size={14} />} label="In Space" value={`${pCount} astronauts`} color="var(--accent-purple)" />
        <StatPill icon={<Satellite size={14} />} label="Tracked" value={`${issData.totalTracked} / 15 pts`} color="var(--accent-pink)" />
      </div>

      {/* Main 3:1 grid */}
      <div className="dashboard-grid">

        {/* LEFT: Map + News */}
        <main className="left-main">

          {/* ISS Live Map */}
          <section className="map-section" id="iss-map-section">
            <div className="section-head">
              <span className="section-label">🗺️ ISS Live Map</span>
              <div style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
                <span className="live-dot">LIVE</span>
                <span className="badge badge-blue">📍 {issData.totalTracked} points</span>
                <button id="iss-refresh-map-btn" className="icon-btn" onClick={issData.refresh}>
                  <RefreshCw size={14} className={issData.loading ? 'spin' : ''} />
                </button>
              </div>
            </div>
            <div className="map-wrap">
              {issData.position
                ? <ISSMap position={issData.position} path={issData.path} />
                : <div className="skeleton map-skeleton" />}
            </div>
          </section>

          {/* News Dashboard */}
          <section className="news-section-wrap" id="news-section">
            <div className="section-head">
              <span className="section-label">📰 News Dashboard</span>
            </div>
            <NewsSection onArticlesUpdate={handleArticlesUpdate} />
          </section>

        </main>

        {/* RIGHT: Sidebar */}
        <RightSidebar issData={issData} people={people} pCount={pCount} />

      </div>

      <Chatbot issData={issData} newsData={newsArticles} people={people} pCount={pCount} />

      <Toaster
        position="bottom-left"
        toastOptions={{
          style: {
            background: 'var(--bg-card)',
            color: 'var(--text-primary)',
            border: '1px solid var(--border)',
            borderRadius: '10px',
            fontSize: '0.875rem',
          },
        }}
      />
    </div>
  );
}

export default function App() {
  return (
    <ThemeProvider>
      <Dashboard />
    </ThemeProvider>
  );
}
