import { defineConfig } from "vite";
import path from "path";

export default defineConfig({
  root: path.resolve(__dirname, "frontend"),
  base: "./",
  build: {
    outDir: path.resolve(__dirname, "frontend/dist"),
    emptyOutDir: true
  },
  server: {
    port: 5173,
    open: false
  }
});
