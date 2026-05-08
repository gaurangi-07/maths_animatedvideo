import { useEffect, useState } from 'react';
import { useNews } from '../hooks/useNews';
import { formatDate, truncate, NEWS_CATEGORIES, CATEGORY_COLORS } from '../utils/helpers';
import { Search, RefreshCw, ExternalLink, Calendar, User, Filter } from 'lucide-react';
import toast from 'react-hot-toast';
import './NewsSection.css';

export default function NewsSection({ onArticlesUpdate }) {
  const {
    articles, loading, error, category, setCategory,
    searchQuery, setSearchQuery, sortBy, setSortBy, loadNews, loadCategoryStats,
  } = useNews();

  const [imgErrors, setImgErrors] = useState({});

  useEffect(() => {
    loadNews(category, '');
    loadCategoryStats(NEWS_CATEGORIES);
  }, [category, sortBy]);

  useEffect(() => {
    if (onArticlesUpdate) onArticlesUpdate(articles);
  }, [articles]);

  const handleSearch = (e) => {
    e.preventDefault();
    loadNews(category, searchQuery);
  };

  const handleRefresh = () => {
    Object.keys(localStorage).filter(k => k.startsWith('news_')).forEach(k => localStorage.removeItem(k));
    loadNews(category, searchQuery);
    toast.success('News refreshed!');
  };

  const handleImgError = (idx) => setImgErrors(prev => ({ ...prev, [idx]: true }));

  return (
    <div className="news-section fade-in">
      {/* Controls */}
      <div className="news-controls">
        <form className="search-form" onSubmit={handleSearch}>
          <div className="search-wrap">
            <Search size={16} className="search-icon" />
            <input
              id="news-search-input"
              className="input-field search-input"
              placeholder="Search articles…"
              value={searchQuery}
              onChange={e => setSearchQuery(e.target.value)}
            />
          </div>
          <button type="submit" className="btn btn-primary btn-sm">Search</button>
        </form>
        <div className="news-actions">
          <select
            id="news-sort-select"
            className="select-field"
            value={sortBy}
            onChange={e => setSortBy(e.target.value)}
          >
            <option value="publishedAt">Sort: Latest</option>
            <option value="popularity">Sort: Popularity</option>
            <option value="relevancy">Sort: Relevance</option>
          </select>
          <button id="news-refresh-btn" className="btn btn-outline btn-sm" onClick={handleRefresh}>
            <RefreshCw size={14} className={loading ? 'spin' : ''} /> Refresh
          </button>
        </div>
      </div>

      {/* Category Pills */}
      <div className="cat-pills">
        {NEWS_CATEGORIES.map(cat => (
          <button
            key={cat}
            id={`cat-pill-${cat}`}
            className={`cat-pill ${category === cat ? 'active' : ''}`}
            onClick={() => setCategory(cat)}
            style={category === cat ? { background: CATEGORY_COLORS[cat], borderColor: CATEGORY_COLORS[cat] } : {}}
          >
            {cat.charAt(0).toUpperCase() + cat.slice(1)}
          </button>
        ))}
      </div>

      {/* Error */}
      {error && (
        <div className="error-box" style={{ marginBottom: 16 }}>
          <p>{error}</p>
          <button className="btn btn-primary btn-sm" onClick={handleRefresh}>Retry</button>
        </div>
      )}

      {/* Articles Grid */}
      {loading ? (
        <div className="articles-grid">
          {Array(6).fill(0).map((_, i) => (
            <div key={i} className="article-skeleton">
              <div className="skeleton" style={{ height: 180, borderRadius: '10px 10px 0 0' }} />
              <div style={{ padding: 14 }}>
                <div className="skeleton" style={{ height: 14, borderRadius: 6, marginBottom: 8 }} />
                <div className="skeleton" style={{ height: 14, width: '70%', borderRadius: 6, marginBottom: 8 }} />
                <div className="skeleton" style={{ height: 11, width: '50%', borderRadius: 6 }} />
              </div>
            </div>
          ))}
        </div>
      ) : (
        <div className="articles-grid">
          {articles.map((article, i) => (
            <article key={i} id={`article-card-${i}`} className="article-card fade-in">
              <div className="article-img-wrap">
                {article.urlToImage && !imgErrors[i] ? (
                  <img
                    src={article.urlToImage}
                    alt={article.title}
                    className="article-img"
                    onError={() => handleImgError(i)}
                  />
                ) : (
                  <div className="article-img-placeholder">
                    <span style={{ fontSize: 40 }}>📰</span>
                  </div>
                )}
                <span
                  className="article-cat-badge"
                  style={{ background: CATEGORY_COLORS[category] || '#3b82f6' }}
                >
                  {category}
                </span>
              </div>
              <div className="article-body">
                <h2 className="article-title">{article.title}</h2>
                <p className="article-desc">{truncate(article.description, 110)}</p>
                <div className="article-meta">
                  <span className="meta-item"><User size={12} /> {article.author || article.source?.name || 'Unknown'}</span>
                  <span className="meta-item"><Calendar size={12} /> {formatDate(article.publishedAt)}</span>
                </div>
                <div className="article-footer">
                  <span className="source-name">{article.source?.name}</span>
                  <a
                    href={article.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="btn btn-primary btn-sm read-more-btn"
                    id={`read-more-${i}`}
                  >
                    Read More <ExternalLink size={12} />
                  </a>
                </div>
              </div>
            </article>
          ))}
        </div>
      )}
    </div>
  );
}
