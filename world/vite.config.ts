import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import { flagshipPages } from "./flagship-pages";

export default defineConfig({
  base: "/brajesh31-dev/",
  plugins: [react(), flagshipPages()],
});
