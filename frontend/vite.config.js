import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";
import path from "path";

export default defineConfig({
  plugins: [
    react(),
    tailwindcss(),
  ],
  server: {
    host: "127.0.0.1",
  },
  resolve: {
    alias: [
      { find: "@", replacement: path.resolve(import.meta.dirname, "./src") },
      {
        find: /^leaflet-draw$/,
        replacement: path.resolve(import.meta.dirname, "./src/leaflet-draw-shim.js"),
      },
    ],
  },
});
