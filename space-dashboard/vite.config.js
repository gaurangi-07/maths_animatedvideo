import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      // Proxy /api/* → Express backend on port 3001
      '/api': {
        target: 'http://localhost:3001',
        changeOrigin: true,
        secure: false,
        configure: (proxy) => {
          proxy.on('error', (err) => {
            console.error('[vite-proxy] error:', err.message);
          });
          proxy.on('proxyReq', (_, req) => {
            console.log('[vite-proxy] →', req.method, req.url);
          });
          proxy.on('proxyRes', (res, req) => {
            console.log('[vite-proxy] ←', res.statusCode, req.url);
          });
        },
      },
    },
  },
})
