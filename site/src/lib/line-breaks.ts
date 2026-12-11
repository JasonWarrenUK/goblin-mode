// Where long names and commands may wrap. A browser left to itself either
// breaks a hyphenated name anywhere (`overflow-wrap: anywhere` gives "gobli /
// n-seneschal") or at its hyphen only by luck; these say exactly where.

/** A mod name split after each hyphen: "goblin-seneschal" → ["goblin-", "seneschal"]. */
export function hyphenParts(name: string): string[] {
	return name.split(/(?<=-)/);
}

/**
 * A command split into the pieces it may wrap between: at its spaces and
 * before an "@". Each piece is kept whole, so a line reads `/plugin install`
 * then `goblin-seneschal` then `@goblin-mode`, never `goblin-` then
 * `seneschal@goblin-mode`. `space` says whether a space precedes the piece.
 */
export function commandParts(command: string): { text: string; space: boolean }[] {
	return command.split(' ').flatMap((word, index) =>
		word.split(/(?=@)/).map((text, part) => ({ text, space: index > 0 && part === 0 })),
	);
}
