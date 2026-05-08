import { useEffect, useRef } from 'react';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';

// Custom ISS icon
const issIcon = L.divIcon({
  className: '',
  html: `<div style="font-size:28px;filter:drop-shadow(0 0 8px #06b6d4);animation:float 2s ease-in-out infinite;">🛸</div>`,
  iconSize: [32, 32],
  iconAnchor: [16, 16],
});

export default function ISSMap({ position, path }) {
  const mapRef = useRef(null);
  const mapInstance = useRef(null);
  const markerRef = useRef(null);
  const polyRef = useRef(null);

  useEffect(() => {
    if (mapInstance.current) return;
    mapInstance.current = L.map(mapRef.current, {
      center: [0, 0],
      zoom: 2,
      zoomControl: true,
      attributionControl: false,
    });

    L.tileLayer('https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png', {
      maxZoom: 19,
    }).addTo(mapInstance.current);

    L.control.attribution({ prefix: '© OpenStreetMap © CARTO' }).addTo(mapInstance.current);

    return () => {
      mapInstance.current?.remove();
      mapInstance.current = null;
    };
  }, []);

  useEffect(() => {
    if (!mapInstance.current || !position) return;
    const { lat, lng } = position;

    if (markerRef.current) {
      markerRef.current.setLatLng([lat, lng]);
    } else {
      markerRef.current = L.marker([lat, lng], { icon: issIcon })
        .addTo(mapInstance.current)
        .bindPopup(`<b>ISS Position</b><br/>Lat: ${lat.toFixed(4)}<br/>Lng: ${lng.toFixed(4)}`);
    }

    if (path.length > 1) {
      const coords = path.map(p => [p.lat, p.lng]);
      if (polyRef.current) {
        polyRef.current.setLatLngs(coords);
      } else {
        polyRef.current = L.polyline(coords, {
          color: '#06b6d4',
          weight: 2.5,
          opacity: 0.8,
          dashArray: '6 4',
        }).addTo(mapInstance.current);
      }
    }

    mapInstance.current.setView([lat, lng], mapInstance.current.getZoom(), { animate: true });
  }, [position, path]);

  return (
    <div style={{ position: 'relative', height: '100%', minHeight: '400px' }}>
      <div ref={mapRef} style={{ height: '100%', width: '100%', borderRadius: '12px', minHeight: '400px' }} />
    </div>
  );
}
