// The link out to the core site: absolute wherever "/" is not the core
// site's front page, root-relative where it is, so a core-site preview keeps
// the reader on that preview.

import { describe, expect, it } from 'vitest';
import { CORE_SITE_ORIGIN, coreSiteHref } from '../src/lib/core-site';

describe('coreSiteHref', () => {
	it('is absolute while prerendering, where the host is unknown', () => {
		expect(coreSiteHref('/', null)).toBe(`${CORE_SITE_ORIGIN}/`);
	});

	it('is absolute on any host that is not the core site', () => {
		for (const host of ['jasonwarrenuk.github.io', 'localhost', '127.0.0.1', '192.168.1.20', 'jason-warren.vercel.app.example.com']) {
			expect(coreSiteHref('/', host), host).toBe(`${CORE_SITE_ORIGIN}/`);
		}
	});

	it('is root-relative on the core site, live or preview', () => {
		for (const host of ['jason-warren.vercel.app', 'jason-warren-git-some-branch-jasonwarrenuks-projects.vercel.app']) {
			expect(coreSiteHref('/', host), host).toBe('/');
		}
	});
});
