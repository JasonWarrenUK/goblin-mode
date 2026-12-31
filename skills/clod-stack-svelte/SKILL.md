---
name: "Stack: Svelte"
description: "Svelte 5 and SvelteKit: runes reactivity, component composition, routing, data loading, form handling."
when_to_use: "When writing or reviewing Svelte 5 / SvelteKit code: runes ($state, $derived, $effect), routing and data loading. Auto-loads only when work touches .svelte or +page/+layout files."
user-invocable: false
metadata:
  family: clod-stack
  goblin-spinner: wiring runes|composing components|loading data
paths:
  - "**/*.svelte"
  - "**/+page.*"
  - "**/+layout.*"
allowed-tools:
  - Read
  - Glob
  - Grep
---

# Svelte and SvelteKit patterns

Write Svelte 5 with runes throughout. This file holds the choices and the mistakes worth guarding against; fuller patterns are in the supporting files.

## Runes

- Runes work in `.svelte`, `.svelte.js` and `.svelte.ts` files. In a plain `.js` or `.ts` file they do not.
- Share state logic between components with a function in a `.svelte.js` or `.svelte.ts` file that returns getters and methods, in place of a store.
- `$state` proxies objects and arrays deeply, so nested changes and `.push()` update the UI.
- Anything computable from other state is `$derived`, or `$derived.by` when it needs several statements. Never keep it in a second `$state`.
- Type props with an `interface Props` and `let { ... }: Props = $props()`.
- Never mutate a prop the parent owns. Call a callback prop, or use `$bindable` when two-way binding is the intent.

## $effect

Use it for work outside Svelte, such as a canvas, a third-party library or a timer, and return a cleanup function when there is something to undo:

```svelte
<script>
	let size = $state(50);
	let canvas;
	
	$effect(() => {
		// Runs on mount and whenever size changes
		const context = canvas.getContext('2d');
		context.clearRect(0, 0, canvas.width, canvas.height);
		context.fillRect(0, 0, size, size);
	});
</script>

<canvas bind:this={canvas} width="100" height="100"></canvas>
```

Use `$effect.pre` when the work has to happen before the DOM updates, such as reading a scroll position.

**Avoid $effect for**:
- Derived values (use `$derived`)
- DOM manipulation Svelte handles (bindings, directives)
- Setting document.title (use `<svelte:head>`)

## SvelteKit

- Fetch page data in load functions.
- Forms use form actions with progressive enhancement.
- SvelteKit 3 removed `$lib`. Import from `#lib` with the file extension (`#lib/server/database.ts`); without it the build passes and `bun run check` fails. A SvelteKit 2 project keeps `$lib`.

## Additional resources

- [component-patterns.md](component-patterns.md): slot patterns (basic, named, slot props) and composition (compound components, higher-order components)
- [sveltekit-routing-and-data.md](sveltekit-routing-and-data.md): file-based routing, dynamic/optional route params, load functions (client and server), streaming, form actions
- [performance-and-common-patterns.md](performance-and-common-patterns.md): lazy loading, list virtualisation, memoisation, keyed each blocks, form validation, modal management, debounced input
