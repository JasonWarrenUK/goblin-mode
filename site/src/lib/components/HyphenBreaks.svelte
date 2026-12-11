<script lang="ts">
	// A mod name that may wrap only after its hyphens (see #lib/line-breaks.ts).
	import { hyphenParts } from '#lib/line-breaks.ts';

	let { text }: { text: string } = $props();
</script>

{#each hyphenParts(text) as part, index (index)}{#if index > 0}<wbr />{/if}{part}{/each}
