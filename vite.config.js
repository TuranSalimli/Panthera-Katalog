import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  build: {
    target: 'es2020',
    cssMinify: true,
    reportCompressedSize: false,
    rollupOptions: {
      output: {
        // React ayrı chunk-dadır: kataloq dəyişdikdə (App.jsx) istifadəçi React-i yenidən yükləmir
        manualChunks: {
          react: ['react', 'react-dom'],
        },
      },
    },
  },
})
