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
 * `seneschal@goblin-mode`. `before` is what precedes the piece: nothing, a
 * space, or a newline (a slip can hold two commands, one per line).
 */
export interface CommandPart {
	text: string;
	before: '' | ' ' | '\n';
}

export function commandParts(command: string): CommandPart[] {
	return command.split('\n').flatMap((line, lineIndex) =>
		line.split(' ').flatMap((word, wordIndex) =>
			word.split(/(?=@)/).map(
				(text, part): CommandPart => ({
					text,
					before: part > 0 ? '' : wordIndex > 0 ? ' ' : lineIndex > 0 ? '\n' : '',
				}),
			),
		),
	);
}
