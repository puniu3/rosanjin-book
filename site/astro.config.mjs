import { defineConfig } from 'astro/config';

// GitHub Pages base path. Override with `BASE_URL` env var if the repo name differs.
const base = process.env.BASE_URL ?? '/rosanjin-book';
const site = process.env.SITE_URL ?? 'https://example.github.io';

export default defineConfig({
  site,
  base,
  trailingSlash: 'always',
  markdown: {
    syntaxHighlight: false,
    smartypants: false,
  },
});
