<script lang="ts">
	import { commandParts } from '#lib/line-breaks.ts';
	interface Props {
		command: string;
		label: string;
	}

	let { command, label }: Props = $props();
	let copied = $state(false);
	let code = $state<HTMLElement>();

	const selectCommand = (): void => {
		if (!code) return;
		const range = document.createRange();
		range.selectNodeContents(code);
		const selection = window.getSelection();
		selection?.removeAllRanges();
		selection?.addRange(range);
	};

	const copy = async (): Promise<void> => {
		try {
			await navigator.clipboard.writeText(command);
			copied = true;
			setTimeout(() => (copied = false), 1500);
		} catch {
			selectCommand();
		}
	};
</script>

<div class="row">
	<!-- wraps only at spaces and before an @ (#lib/line-breaks.ts); the button copies `command` itself -->
	<code class="cmd" bind:this={code}>{#each commandParts(command) as part, index (index)}{#if part.before}{part.before}{:else if index > 0}<wbr />{/if}<span class="part">{part.text}</span>{/each}</code>
	<button type="button" class="copy" onclick={copy} aria-label={`Copy: ${label}`}>{copied ? 'Copied' : 'Copy'}</button>
	<!-- the button's label hides its own change from a screen reader, so the copy is announced here -->
	<span class="visually-hidden" aria-live="polite">{copied ? `Copied: ${label}` : ''}</span>
</div>

<style>
	.row { display: flex; gap: 0.4rem; align-items: stretch; min-width: 0; }
	.row :global(.cmd) { flex: 1; }
	.part { white-space: nowrap; }
	/* a piece too long for the row scrolls rather than spilling out of the slip */
	.row :global(.cmd) { overflow-x: auto; }
	.copy {
		all: unset;
		cursor: pointer;
		font-family: var(--font-print);
		font-size: 0.75rem;
		font-weight: 600;
		padding: 0 0.6rem;
		border: 2px solid currentColor;
		border-radius: var(--radius-sm);
	}
	.copy:focus-visible { outline: 3px solid var(--accent); outline-offset: 2px; }
</style>
