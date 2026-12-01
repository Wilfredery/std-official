import type { MetadataRoute } from "next";
import { serviceSlugs } from "@/lib/data/services";
import { blogPosts } from "@/lib/data/blog";
import { landings, landingPath } from "@/lib/data/landings";
import { locales, PAGES_UPDATED_AT, SITE_URL } from "@/lib/site";
import { languageAlternates } from "@/lib/seo/alternates";

export const dynamic = "force-static";

// ── Type & Lookup Tables ────────────────────────────────────────────

type PageType =
  | "home"
  | "services"
  | "service"
  | "blog"
  | "post"
  | "landing"
  | "about"
  | "contact"
  | "legal";

const PRIORITY: Record<PageType, number> = {
  home: 1.0,
  services: 0.9,
  service: 0.8,
  blog: 0.8,
  post: 0.7,
  landing: 0.8,
  about: 0.8,
  contact: 0.7,
  legal: 0.5,
};

const CHANGEFREQ: Record<PageType, "weekly" | "monthly" | "yearly"> = {
  home: "weekly",
  services: "weekly",
  service: "monthly",
  blog: "weekly",
  post: "monthly",
  landing: "monthly",
  about: "monthly",
  contact: "monthly",
  legal: "yearly",
};


// ── Helpers ─────────────────────────────────────────────────────────

/** Build a full absolute URL for a given locale + path (always trailing `/`). */
function buildLocaleUrl(locale: string, path: string): string {
  return `${SITE_URL}/${locale}${path}`;
}

/** Assemble a single sitemap <url> entry. */
function buildEntry(
  url: string,
  localeVersions: Record<string, string>,
  pageType: PageType,
  lastmod: string,
): MetadataRoute.Sitemap[number] {
  return {
    url,
    lastModified: lastmod,
    changeFrequency: CHANGEFREQ[pageType],
    priority: PRIORITY[pageType],
    alternates: { languages: localeVersions },
  };
}

// ── Generators ──────────────────────────────────────────────────────

interface StaticRoute {
  path: string;
  type: PageType;
  /** Own last edit, when the page changes apart from the rest of the site. */
  lastmod?: string;
}

function generateStaticEntries(lastmod: string): MetadataRoute.Sitemap {
  const entries: MetadataRoute.Sitemap = [];

  const routes: StaticRoute[] = [
    { path: "/", type: "home" },
    { path: "/services/", type: "services" },
    { path: "/blog/", type: "blog" },
    { path: "/about/", type: "about" },
    { path: "/contact/", type: "contact" },
    { path: "/free-dashboard/", type: "landing", lastmod: "2026-12-01" },
    { path: "/terms/", type: "legal" },
    { path: "/privacy/", type: "legal" },
  ];

  for (const route of routes) {
    for (const locale of locales) {
      const url = buildLocaleUrl(locale, route.path);
      entries.push(buildEntry(url, languageAlternates(route.path), route.type, route.lastmod ?? lastmod));
    }
  }

  return entries;
}

function generateServiceEntries(lastmod: string): MetadataRoute.Sitemap {
  const entries: MetadataRoute.Sitemap = [];

  for (const slug of serviceSlugs) {
    for (const locale of locales) {
      const path = `/services/${slug}/`;
      const url = buildLocaleUrl(locale, path);
      entries.push(buildEntry(url, languageAlternates(path), "service", lastmod));
    }
  }

  return entries;
}

function generateBlogEntries(): MetadataRoute.Sitemap {
  const entries: MetadataRoute.Sitemap = [];

  for (const post of blogPosts) {
    for (const locale of locales) {
      const path = `/blog/${post.slug}/`;
      const url = buildLocaleUrl(locale, path);
      entries.push(
        buildEntry(url, languageAlternates(path), "post", post.updatedAt ?? post.publishedAt),
      );
    }
  }

  return entries;
}

/**
 * Single-locale landings: one entry in the landing's locale whose only
 * alternate is itself (no translation, so no other locale and no `x-default`).
 */
function generateLandingEntries(): MetadataRoute.Sitemap {
  return landings.map((landing) => {
    const url = buildLocaleUrl(landing.locale, landingPath(landing.slug));
    return buildEntry(url, { [landing.locale]: url }, "landing", landing.updatedAt);
  });
}

// ── Default Export ──────────────────────────────────────────────────

export default function sitemap(): MetadataRoute.Sitemap {
  return [
    ...generateStaticEntries(PAGES_UPDATED_AT),
    ...generateServiceEntries(PAGES_UPDATED_AT),
    ...generateBlogEntries(),
    ...generateLandingEntries(),
  ];
}
