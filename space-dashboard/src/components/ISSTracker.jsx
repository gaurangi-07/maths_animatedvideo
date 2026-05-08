import { useISSTracker, usePeopleInSpace } from '../hooks/useISS';
import { formatTime } from '../utils/helpers';
import { RefreshCw, MapPin, Zap, Globe, Users, Navigation } from 'lucide-react';
import ISSMap from './ISSMap';
import ISSSpeedChart from './ISSSpeedChart';
import './ISSTracker.css';

export default function ISSTracker() {
  const { position, path, speed, speedHistory, location, loading, error, lastUpdated, refresh, totalTracked } = useISSTracker();
  const { people, count, loading: pLoading } = usePeopleInSpace();

  if (error) return (
    <div className="error-box fade-in">
      <p>⚠️ {error}</p>
      <button className="btn btn-primary btn-sm" onClick={refresh}>Retry</button>
    </div>
  );

  return (
    <div className="iss-section fade-in">

      {/* ── Row 1: Stats ── */}
      <div className="iss-stats-grid">
        <div className="stat-box">
          <div className="stat-icon" style={{ background: 'rgba(59,130,246,0.15)' }}>
            <MapPin size={20} color="var(--accent-blue)" />
          </div>
          <div>
            <div className="stat-label">Latitude</div>
            <div className="stat-value">
              {loading
                ? <span className="skeleton" style={{ width: 80, height: 24, display: 'block' }} />
                : `${position?.lat?.toFixed(4) ?? '—'}°`}
            </div>
          </div>
        </div>

        <div className="stat-box">
          <div className="stat-icon" style={{ background: 'rgba(6,182,212,0.15)' }}>
            <Globe size={20} color="var(--accent-cyan)" />
          </div>
          <div>
            <div className="stat-label">Longitude</div>
            <div className="stat-value">
              {loading
                ? <span className="skeleton" style={{ width: 80, height: 24, display: 'block' }} />
                : `${position?.lng?.toFixed(4) ?? '—'}°`}
            </div>
          </div>
        </div>

        <div className="stat-box">
          <div className="stat-icon" style={{ background: 'rgba(245,158,11,0.15)' }}>
            <Zap size={20} color="var(--accent-orange)" />
          </div>
          <div>
            <div className="stat-label">Speed</div>
            <div className="stat-value" style={{ color: 'var(--accent-orange)' }}>
              {loading
                ? <span className="skeleton" style={{ width: 80, height: 24, display: 'block' }} />
                : `${speed.toLocaleString()} km/h`}
            </div>
          </div>
        </div>

        <div className="stat-box">
          <div className="stat-icon" style={{ background: 'rgba(16,185,129,0.15)' }}>
            <Navigation size={20} color="var(--accent-green)" />
          </div>
          <div>
            <div className="stat-label">Location</div>
            <div className="stat-value" style={{ fontSize: '0.95rem', color: 'var(--accent-green)' }}>
              {loading
                ? <span className="skeleton" style={{ width: 100, height: 24, display: 'block' }} />
                : location}
            </div>
          </div>
        </div>
      </div>

      {/* ── Row 2: Map (left) + Speed Trend (right) ── */}
      <div className="iss-main-grid">

        {/* Live Map */}
        <div className="card iss-map-card">
          <div className="card-header">
            <span className="card-title"><span>🗺️</span> Live ISS Map</span>
            <div style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
              <span className="live-dot">LIVE</span>
              <span className="badge badge-blue">📍 {totalTracked} points</span>
              <button id="iss-refresh-btn" className="btn btn-icon" onClick={refresh} title="Refresh">
                <RefreshCw size={15} className={loading ? 'spin' : ''} />
              </button>
            </div>
          </div>
          <div style={{ flex: 1, minHeight: 340 }}>
            {position
              ? <ISSMap position={position} path={path} />
              : <div className="skeleton" style={{ height: '100%', borderRadius: 12 }} />}
          </div>
          {lastUpdated && (
            <p className="map-updated">Last updated: {formatTime(lastUpdated)}</p>
          )}
        </div>

        {/* Speed Trend Chart */}
        <div className="card iss-speed-card">
          <div className="card-header">
            <span className="card-title">⚡ ISS Speed Trend</span>
            <span className="badge badge-orange">{speedHistory.length} readings</span>
          </div>
          <div style={{ flex: 1, minHeight: 300 }}>
            <ISSSpeedChart speedHistory={speedHistory} />
          </div>
        </div>
      </div>

      {/* ── Row 3: People in Space (left) + Trajectory Info (right) ── */}
      <div className="iss-bottom-grid">

        {/* People in Space */}
        <div className="card">
          <div className="card-header">
            <span className="card-title"><Users size={18} /> People in Space</span>
            <span className="badge badge-purple">{count} astronauts</span>
          </div>
          {pLoading ? (
            Array(3).fill(0).map((_, i) => (
              <div key={i} className="skeleton" style={{ height: 36, borderRadius: 8, marginBottom: 8 }} />
            ))
          ) : (
            <div className="astronaut-list">
              {people.map((p, i) => (
                <div key={i} className="astronaut-item">
                  <span className="astronaut-num">{i + 1}</span>
                  <div>
                    <div className="astronaut-name">{p.name}</div>
                    <div className="astronaut-craft">{p.craft}</div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Trajectory Info */}
        <div className="card">
          <div className="card-title" style={{ marginBottom: 14 }}>
            <span>📡</span> Trajectory Info
          </div>
          <div className="traj-info">
            <div className="traj-row"><span>Points tracked</span><strong>{totalTracked} / 15</strong></div>
            <div className="traj-row"><span>Update interval</span><strong>15 seconds</strong></div>
            <div className="traj-row"><span>Altitude</span><strong>~408 km</strong></div>
            <div className="traj-row"><span>Orbital period</span><strong>~92 min</strong></div>
            <div className="traj-row"><span>Inclination</span><strong>51.6°</strong></div>
            <div className="traj-row"><span>Orbits per day</span><strong>~15.5</strong></div>
          </div>
        </div>
      </div>

    </div>
  );
}
