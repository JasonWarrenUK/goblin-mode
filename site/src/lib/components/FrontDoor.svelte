<script lang="ts">
	// Back out to the core site's front page, which is where Goblin Mode's door
	// is. Dressed in this site's own print-and-paper style: it is a nav line on
	// the desk, not a door into somewhere else.
	import { onMount } from 'svelte';
	import { coreSiteHref } from '#lib/core-site.ts';

	let href = $state(coreSiteHref('/', null));
	onMount(() => {
		href = coreSiteHref('/', window.location.hostname);
	});
</script>

<!-- Under Jason's site the shared top bar is the way out, so this steps aside there (data-standalone-only, global.css). -->
<nav class="front-door" aria-label="Jason Warren's site" data-standalone-only>
	<a {href}><span aria-hidden="true">←</span> Back to Jason Warren's front door</a>
</nav>

<style>
	.front-door { font-family: var(--font-print); font-size: 0.9rem; }
</style>
