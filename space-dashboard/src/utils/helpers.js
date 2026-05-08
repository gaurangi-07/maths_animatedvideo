// Haversine formula to calculate distance (km) between two lat/lng points
export function haversineDistance(lat1, lon1, lat2, lon2) {
  const R = 6371;
  const dLat = ((lat2 - lat1) * Math.PI) / 180;
  const dLon = ((lon2 - lon1) * Math.PI) / 180;
  const a =
    Math.sin(dLat / 2) * Math.sin(dLat / 2) +
    Math.cos((lat1 * Math.PI) / 180) *
      Math.cos((lat2 * Math.PI) / 180) *
      Math.sin(dLon / 2) *
      Math.sin(dLon / 2);
  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
  return R * c;
}

// Calculate speed in km/h given two positions and timestamps
export function calculateSpeed(pos1, pos2) {
  if (!pos1 || !pos2) return 0;
  const dist = haversineDistance(pos1.lat, pos1.lng, pos2.lat, pos2.lng);
  const timeDiff = (pos2.timestamp - pos1.timestamp) / 3600000; // ms -> hours
  if (timeDiff <= 0) return 27600; // ISS average fallback
  return Math.round(dist / timeDiff);
}

// Format timestamp to HH:MM:SS
export function formatTime(ts) {
  const d = new Date(ts);
  return d.toLocaleTimeString('en-US', { hour12: false });
}

// Format date
export function formatDate(dateStr) {
  if (!dateStr) return 'Unknown';
  return new Date(dateStr).toLocaleDateString('en-US', {
    month: 'short', day: 'numeric', year: 'numeric',
  });
}

// Truncate text
export function truncate(text, maxLen = 120) {
  if (!text) return '';
  return text.length > maxLen ? text.slice(0, maxLen) + '…' : text;
}

// localStorage helpers with expiry
export function setWithExpiry(key, value, ttlMs) {
  localStorage.setItem(key, JSON.stringify({ value, expiry: Date.now() + ttlMs }));
}
export function getWithExpiry(key) {
  const raw = localStorage.getItem(key);
  if (!raw) return null;
  try {
    const { value, expiry } = JSON.parse(raw);
    if (Date.now() > expiry) { localStorage.removeItem(key); return null; }
    return value;
  } catch { return null; }
}

// Get nearest location name from lat/lng using reverse geocoding (open-meteo nominatim)
export async function getNearestLocation(lat, lng) {
  try {
    const res = await fetch(
      `https://nominatim.openstreetmap.org/reverse?lat=${lat}&lon=${lng}&format=json&zoom=5`,
      { headers: { 'Accept-Language': 'en' } }
    );
    const data = await res.json();
    if (data?.address) {
      const a = data.address;
      return a.country || a.state || a.ocean || a.sea || 'Open Ocean';
    }
  } catch {
    // fallback: determine ocean from coordinates
    return guessOcean(lat, lng);
  }
  return guessOcean(lat, lng);
}

function guessOcean(lat, lng) {
  if (lat > 60) return 'Arctic Ocean';
  if (lat < -60) return 'Southern Ocean';
  if (lng >= -80 && lng <= 20) return 'Atlantic Ocean';
  if (lng > 20 && lng <= 120) return 'Indian Ocean';
  return 'Pacific Ocean';
}

// Category colors map
export const CATEGORY_COLORS = {
  technology: '#3b82f6',
  science: '#8b5cf6',
  space: '#06b6d4',
  business: '#f59e0b',
  health: '#10b981',
  sports: '#ec4899',
  entertainment: '#ef4444',
  general: '#64748b',
};

export const NEWS_CATEGORIES = ['technology', 'science', 'business', 'health', 'sports', 'entertainment'];
