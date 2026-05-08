/**
 * server.js — Express backend proxy with Smart Fallback
 *
 * Architecture:
 *  1. Try HuggingFace API (multiple endpoint formats)
 *  2. On failure → smart rule-based answers from injected dashboard context
 *
 * This ensures the chatbot ALWAYS works, even if HF token lacks inference permissions.
 */

import express from 'express';
import cors from 'cors';
import * as dotenv from 'dotenv';

dotenv.config();

const app  = express();
const PORT = process.env.PORT || 3001;
const HF_TOKEN = process.env.VITE_AI_TOKEN;

// HF endpoints to try in order (new API changed in 2025)
const HF_ENDPOINTS = [
  'https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2',
  'https://api-inference.huggingface.co/models/HuggingFaceH4/zephyr-7b-beta',
  'https://api-inference.huggingface.co/models/tiiuae/falcon-7b-instruct',
];

// ── Middleware ─────────────────────────────────────────────────
app.use(cors({
  origin: ['http://localhost:5173','http://localhost:5174','http://localhost:5175','http://localhost:5176'],
  methods: ['POST','GET','OPTIONS'],
  allowedHeaders: ['Content-Type'],
}));
app.use(express.json({ limit: '2mb' }));

// ── Health ─────────────────────────────────────────────────────
app.get('/api/health', (_req, res) => {
  res.json({ status: 'ok', tokenConfigured: Boolean(HF_TOKEN && !HF_TOKEN.includes('your_')) });
});

// ── Chat ───────────────────────────────────────────────────────
app.post('/api/chat', async (req, res) => {
  const { prompt, context } = req.body;

  if (!prompt || typeof prompt !== 'string') {
    return res.status(400).json({ error: 'prompt is required' });
  }

  console.log(`[chat] Request received. Prompt length: ${prompt.length}`);

  // 1️⃣  Try HuggingFace API
  if (HF_TOKEN && !HF_TOKEN.includes('your_')) {
    const hfResult = await tryHuggingFace(prompt);
    if (hfResult.ok) {
      console.log('[chat] ✅ HF response used');
      return res.json({ reply: hfResult.text, source: 'huggingface' });
    }
    console.warn('[chat] ⚠️ HF failed:', hfResult.error, '→ using smart fallback');
  } else {
    console.warn('[chat] No HF token → using smart fallback');
  }

  // 2️⃣  Smart rule-based fallback using the injected context
  const fallbackReply = smartFallback(prompt, context || {});
  return res.json({ reply: fallbackReply, source: 'fallback' });
});

// ── HF caller ─────────────────────────────────────────────────
async function tryHuggingFace(prompt) {
  for (const endpoint of HF_ENDPOINTS) {
    try {
      console.log(`[hf] Trying: ${endpoint}`);
      const controller = new AbortController();
      const tid = setTimeout(() => controller.abort(), 25000);

      const r = await fetch(endpoint, {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${HF_TOKEN}`,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          inputs: prompt,
          parameters: { max_new_tokens: 350, temperature: 0.2, return_full_text: false, do_sample: false },
          options: { wait_for_model: true, use_cache: false },
        }),
        signal: controller.signal,
      });
      clearTimeout(tid);

      console.log(`[hf] Status: ${r.status}`);
      if (!r.ok) continue;

      const raw = await r.text();
      const data = safeJson(raw);
      if (!data) continue;
      if (data.error) { console.warn('[hf] API error field:', data.error); continue; }

      const text = Array.isArray(data) ? data[0]?.generated_text : data?.generated_text;
      if (text && typeof text === 'string' && text.trim()) {
        return { ok: true, text: text.trim() };
      }
    } catch (e) {
      console.warn(`[hf] Exception on ${endpoint}:`, e.message);
    }
  }
  return { ok: false, error: 'All HF endpoints failed' };
}

// ── Smart fallback ─────────────────────────────────────────────
function smartFallback(prompt, ctx) {
  const q = prompt.toLowerCase();

  const {
    lat, lng, speed, location, totalTracked, lastUpdated,
    people = [], pCount = 0,
    articles = [],
    altitude = '~408 km', orbitalPeriod = '~92 minutes',
  } = ctx;

  // ISS position
  if (/(where|position|location|latitude|longitude|lat|lng|coordinates)/i.test(q)) {
    if (lat && lng) {
      return `🛸 The ISS is currently at:\n• Latitude: ${lat}°\n• Longitude: ${lng}°\n• Nearest region: ${location || 'calculating…'}\n• Tracked positions: ${totalTracked || 0}/15`;
    }
    return 'ISS position data is not yet loaded in the dashboard.';
  }

  // Speed
  if (/(speed|fast|velocity|km\/h|kmh)/i.test(q)) {
    if (speed) return `⚡ The ISS is currently traveling at ${Number(speed).toLocaleString()} km/h (approximately 7.66 km/s), orbiting Earth every ${orbitalPeriod} at an altitude of ${altitude}.`;
    return 'Speed data is not yet available in the dashboard.';
  }

  // Altitude / orbit
  if (/(altitude|height|orbit|high)/i.test(q)) {
    return `🏔️ The ISS orbits at approximately ${altitude} above Earth's surface with an orbital period of ${orbitalPeriod}.`;
  }

  // People / astronauts
  if (/(people|person|astronaut|crew|who|human|space station)/i.test(q)) {
    if (pCount > 0) {
      const names = people.map((p, i) => `  ${i + 1}. ${p.name} (${p.craft})`).join('\n');
      return `👨‍🚀 There are currently ${pCount} people in space:\n${names}`;
    }
    return 'Astronaut data is not yet loaded in the dashboard.';
  }

  // Last updated
  if (/(update|refresh|last|recent|time)/i.test(q) && /(iss|position|data)/i.test(q)) {
    return lastUpdated
      ? `🕐 ISS data was last updated at ${lastUpdated}.`
      : 'Last update time is not available.';
  }

  // News / articles
  if (/(news|article|headline|latest|story|stories)/i.test(q)) {
    if (articles.length) {
      const list = articles.slice(0, 5).map((a, i) =>
        `  ${i + 1}. "${a.title}" — ${a.source?.name || 'Unknown'}`
      ).join('\n');
      return `📰 Here are the latest ${articles.length} news articles on the dashboard:\n${list}\n\nAsk me about a specific article for more details!`;
    }
    return 'No news articles are currently loaded in the dashboard.';
  }

  // Specific article search
  if (articles.length) {
    const match = articles.find(a =>
      a.title?.toLowerCase().includes(q.slice(0, 30)) ||
      a.description?.toLowerCase().includes(q.slice(0, 30))
    );
    if (match) {
      return `📄 "${match.title}"\nSource: ${match.source?.name || 'Unknown'}\n${match.description || 'No description available.'}`;
    }
  }

  // Article count
  if (/(how many|count|number).*(article|news)/i.test(q)) {
    return `📊 There are currently ${articles.length} news articles loaded on the dashboard.`;
  }

  // ISS general
  if (/(iss|international space station)/i.test(q)) {
    return `🛸 The ISS (International Space Station) is currently:\n• Position: ${lat ? `${lat}°, ${lng}°` : 'loading…'}\n• Speed: ${speed ? `${Number(speed).toLocaleString()} km/h` : 'loading…'}\n• Altitude: ${altitude}\n• Crew: ${pCount} astronauts`;
  }

  // Default
  return 'I only answer questions based on dashboard data. Try asking about:\n• ISS location, speed, or altitude\n• Who is in space right now\n• Latest news headlines';
}

function safeJson(str) {
  try { return JSON.parse(str); } catch { return null; }
}

// ── Start ──────────────────────────────────────────────────────
app.listen(PORT, () => {
  console.log(`\n🚀 Backend proxy running → http://localhost:${PORT}`);
  console.log(`   HF token: ${HF_TOKEN ? HF_TOKEN.slice(0,8)+'…' : 'NOT SET'}\n`);
});
