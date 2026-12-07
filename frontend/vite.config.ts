import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";

const backend = "http://localhost:8080";

export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    proxy: {
      "/predict": backend,
      "/qa": backend,
      "/ocr": backend,
    },
  },
  build: {
    outDir: "dist",
    emptyOutDir: true,
  },
});
