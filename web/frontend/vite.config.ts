import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    host: '0.0.0.0', // Bind to all interfaces
    port: 9000,      // Primary frontend dev port
    strictPort: false, // Allow port fallback (9001, 9002, etc.)
  },
  preview: {
    host: '0.0.0.0', // Also bind preview server to all interfaces
    port: 9001,      // Preview port
    strictPort: false,
  },
})
