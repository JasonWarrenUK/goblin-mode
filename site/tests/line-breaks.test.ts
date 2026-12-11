// Mod names wrap only after a hyphen, and install commands only at a space or
// before an @, so neither ever splits mid-name on a phone.

import { describe, expect, it } from 'vitest';
import { commandParts, hyphenParts } from '#lib/line-breaks.ts';

describe('hyphenParts', () => {
	it('splits after each hyphen and keeps every character', () => {
		expect(hyphenParts('goblin-seneschal')).toEqual(['goblin-', 'seneschal']);
		expect(hyphenParts('goblin-scout-master').join('')).toBe('goblin-scout-master');
		expect(hyphenParts('runebook')).toEqual(['runebook']);
	});
});

describe('commandParts', () => {
	const command = 'claude plugin install goblin-seneschal@goblin-mode';

	it('breaks at spaces and before the @, never inside a name', () => {
		expect(commandParts(command).map((part) => part.text)).toEqual([
			'claude',
			'plugin',
			'install',
			'goblin-seneschal',
			'@goblin-mode',
		]);
	});

	it('rebuilds the exact command, so a selection copies what the button copies', () => {
		const rebuilt = commandParts(command)
			.map((part) => part.before + part.text)
			.join('');
		expect(rebuilt).toBe(command);
	});

	it('keeps the line break between two commands on one slip', () => {
		const both = `claude plugin marketplace add JasonWarrenUK/goblin-mode\n${command}`;
		const parts = commandParts(both);
		expect(parts.find((part) => part.text === 'claude' && part.before === '\n')).toBeDefined();
		expect(parts.map((part) => part.before + part.text).join('')).toBe(both);
	});
});
