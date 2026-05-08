import { useState, useEffect, useRef, useCallback } from 'react';
import { calculateSpeed, getNearestLocation } from '../utils/helpers';

const ISS_API = 'http://api.open-notify.org';
const MAX_PATH = 15;
const MAX_SPEED_HISTORY = 30;

export function useISSTracker() {
  const [position, setPosition] = useState(null);
  const [path, setPath] = useState([]);
  const [speed, setSpeed] = useState(0);
  const [speedHistory, setSpeedHistory] = useState([]);
  const [location, setLocation] = useState('Calculating…');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [lastUpdated, setLastUpdated] = useState(null);

  const prevPos = useRef(null);
  const intervalRef = useRef(null);

  const fetchISS = useCallback(async () => {
    try {
      setError(null);
      const res = await fetch(`${ISS_API}/iss-now.json`);
      if (!res.ok) throw new Error('ISS API unreachable');
      const data = await res.json();
      const lat = parseFloat(data.iss_position.latitude);
      const lng = parseFloat(data.iss_position.longitude);
      const timestamp = Date.now();
      const newPos = { lat, lng, timestamp };

      // Speed calculation
      let spd = speed;
      if (prevPos.current) {
        spd = calculateSpeed(prevPos.current, newPos);
        if (spd > 50000 || spd < 0) spd = 27600; // sanity check
      }
      prevPos.current = newPos;

      setPosition(newPos);
      setSpeed(spd);
      setSpeedHistory(prev => {
        const updated = [...prev, { time: new Date(timestamp).toLocaleTimeString('en-US', { hour12: false }), speed: spd }];
        return updated.slice(-MAX_SPEED_HISTORY);
      });
      setPath(prev => {
        const updated = [...prev, newPos];
        return updated.slice(-MAX_PATH);
      });
      setLastUpdated(new Date());
      setLoading(false);

      // Location (throttle: update every 3rd fetch)
      getNearestLocation(lat, lng).then(setLocation);
    } catch (err) {
      setError(err.message || 'Failed to fetch ISS data');
      setLoading(false);
    }
  }, [speed]);

  useEffect(() => {
    fetchISS();
    intervalRef.current = setInterval(fetchISS, 15000);
    return () => clearInterval(intervalRef.current);
  }, []);

  const refresh = () => {
    setLoading(true);
    fetchISS();
  };

  return { position, path, speed, speedHistory, location, loading, error, lastUpdated, refresh, totalTracked: path.length };
}

export function usePeopleInSpace() {
  const [people, setPeople] = useState([]);
  const [count, setCount] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function fetch_() {
      try {
        const res = await fetch(`${ISS_API}/astros.json`);
        const data = await res.json();
        setPeople(data.people || []);
        setCount(data.number || 0);
      } catch (e) {
        setError('Could not fetch astronaut data');
      } finally {
        setLoading(false);
      }
    }
    fetch_();
  }, []);

  return { people, count, loading, error };
}
