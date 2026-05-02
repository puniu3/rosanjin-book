import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const chapters = defineCollection({
  loader: glob({
    pattern: ['00_凡例.md', '01_*.md', '02_*.md', '03_*.md', '04_*.md', '05_*.md', '06_*.md', '07_*.md', '08_*.md', '09_*.md', '10_*.md'],
    base: '../book',
  }),
  schema: z.object({}).passthrough().optional(),
});

export const collections = { chapters };
