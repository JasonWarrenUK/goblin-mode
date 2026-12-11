// The light/dark choice is shared with Jason's own site. Under its address the
// core site's proxy serves these pages on the same origin as everything else,
// so one localStorage key carries a choice made on any hub to every other one.
// The key and the data-theme attribute are a contract with jason-warren
// ($lib/corridor/theme.ts there): its daily parity check reads this file.

export const THEME_KEY = 'theme';

/** Where this site kept the choice before it was shared. */
export const LEGACY_THEME_KEY = 'goblin-theme';
