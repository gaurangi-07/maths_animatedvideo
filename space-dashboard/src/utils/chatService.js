/**
 * chatService.js
 *
 * Frontend calls our own /api/chat proxy (Express backend).
 * The backend calls HuggingFace securely — no CORS issues, no token exposure.
 *
 * Flow: Browser → POST /api/chat → Express (server.js) → HuggingFace API
 */

const TIMEOUT_MS = 50000; // slightly longer than server timeout

/**
 * Send a prompt to the backend proxy and return the AI reply string.
 * @param {string} prompt - full formatted prompt from contextFormatter
 * @returns {Promise<string>} - the generated text
 * @throws on network error, timeout, or server-side error
 */
export async function callHuggingFace(prompt) {
  console.log('[chatService] Sending request to /api/chat…');

  const controller = new AbortController();
  const timeoutId = setTimeout(() => {
    controller.abort();
    console.warn('[chatService] Client-side timeout after', TIMEOUT_MS, 'ms');
  }, TIMEOUT_MS);

  try {
    const response = await fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ prompt }),
      signal: controller.signal,
    });

    clearTimeout(timeoutId);

    // Parse response body regardless of status for better error messages
    let data;
    try {
      data = await response.json();
    } catch {
      throw new Error(`Server returned non-JSON response (status ${response.status})`);
    }

    console.log('[chatService] Response status:', response.status, '| data keys:', Object.keys(data));

    if (!response.ok) {
      const msg = data?.error || `Server error: ${response.status}`;
      console.error('[chatService] Error response:', msg);
      throw new Error(msg);
    }

    if (!data.reply || typeof data.reply !== 'string') {
      console.error('[chatService] Unexpected response shape:', data);
      throw new Error('No reply received from AI model.');
    }

    console.log('[chatService] Success! Reply length:', data.reply.length);
    return data.reply;

  } catch (err) {
    clearTimeout(timeoutId);

    if (err.name === 'AbortError') {
      throw new Error('Request timed out. The AI model may be loading — please try again.');
    }

    // Network error (backend not running)
    if (err.message.includes('Failed to fetch') || err.message.includes('NetworkError')) {
      throw new Error('Cannot reach server. Make sure the backend is running (npm run server).');
    }

    throw err;
  }
}
