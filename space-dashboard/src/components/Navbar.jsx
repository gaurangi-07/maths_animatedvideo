import { useTheme } from '../context/ThemeContext';
import { Sun, Moon, Satellite, Zap } from 'lucide-react';
import './Navbar.css';

export default function Navbar({ activeTab, setActiveTab }) {
  const { theme, toggleTheme } = useTheme();

  const tabs = [
    { id: 'iss', label: 'ISS Tracker', icon: <Satellite size={16} /> },
    { id: 'news', label: 'News', icon: <Zap size={16} /> },
    { id: 'charts', label: 'Analytics', icon: <span>📊</span> },
  ];

  return (
    <nav className="navbar">
      <div className="navbar-inner">
        <div className="navbar-brand">
          <div className="brand-icon">🛸</div>
          <div>
            <span className="brand-name">Space Dashboard</span>
            <div className="live-dot" style={{ fontSize: '0.7rem' }}>LIVE</div>
          </div>
        </div>

        <div className="navbar-tabs">
          {tabs.map(tab => (
            <button
              key={tab.id}
              id={`nav-tab-${tab.id}`}
              className={`nav-tab ${activeTab === tab.id ? 'active' : ''}`}
              onClick={() => setActiveTab(tab.id)}
            >
              {tab.icon}
              <span>{tab.label}</span>
            </button>
          ))}
        </div>

        <button
          id="theme-toggle-btn"
          className="btn btn-icon theme-toggle"
          onClick={toggleTheme}
          aria-label="Toggle theme"
        >
          {theme === 'dark' ? <Sun size={18} /> : <Moon size={18} />}
        </button>
      </div>
    </nav>
  );
}
