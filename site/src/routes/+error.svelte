<script lang="ts">
	// Any address under Goblin Mode that has no page. GitHub Pages serves the
	// build's 404.html for it (adapter fallback, vite.config.ts), which boots
	// the app and lands here, so a wrong turn stays on the desk instead of
	// dropping into GitHub's own "File not found" page.
	import { page } from '$app/state';
	import { home } from '#lib/paths.ts';

	const notFound = $derived(page.status === 404);
</script>

<svelte:head>
	<title>{page.status} · Goblin Mode</title>
	<meta name="robots" content="noindex" />
</svelte:head>

<main id="main" class="desk">
	<section class="sheet missing" aria-labelledby="content">
		<p class="back"><a href={home()}>Back to the desk</a></p>
		<p class="status">{page.status}</p>
		<h1 id="content" tabindex="-1">
			{notFound ? 'A goblin has eaten this page' : 'Something went wrong'}
		</h1>
		<p>
			{#if notFound}
				Or it never existed. Either way, there is nothing at this address. The mods are all still on
				the desk.
			{:else}
				{page.error?.message ?? 'The page fell over while it was being built.'}
			{/if}
		</p>
	</section>
</main>

<style>
	.missing { padding: 2rem clamp(1.25rem, 3vw, 2.5rem); }
	h1 { font-size: clamp(2.2rem, 5vw, 3.6rem); margin: 0.25rem 0 1rem; }
	.back { margin: 0; font-family: var(--font-print); }
	.status { margin: 1.5rem 0 0; font-family: var(--font-print); font-size: 1.1rem; }
</style>
