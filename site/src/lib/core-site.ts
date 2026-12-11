// The way out to Jason's own site, which these pages are lent to.
//
// In production Goblin Mode is served through the core site's proxy at
// /goblin-mode/, so a root-relative "/" is the right link: it lands on the
// front page of whichever core-site deployment (live or preview) the reader
// is on. On GitHub Pages and in local dev "/" is somewhere else entirely, so
// there the link has to name the live core site in full.
//
// Pages are prerendered, so the absolute URL is what ships (correct
// everywhere, and outside the crawl), and the browser swaps in "/" once it
// can see it is on the core site.

export const CORE_SITE_ORIGIN = 'https://jason-warren.vercel.app';

/**
 * The core site's own hosts: the production alias and Vercel's preview hosts
 * for that project, which all start with its name. Anything else (GitHub
 * Pages, localhost, a LAN address in dev) gets the absolute link, which works
 * from everywhere; only the core site can be trusted to answer "/".
 */
export function isCoreSiteHost(hostname: string): boolean {
	return /^jason-warren(-[a-z0-9-]+)?\.vercel\.app$/.test(hostname);
}

/** Href for a core-site path, given the host the page is on (null while prerendering). */
export function coreSiteHref(path: string, hostname: string | null): string {
	if (hostname !== null && isCoreSiteHost(hostname)) return path;
	return `${CORE_SITE_ORIGIN}${path}`;
}
