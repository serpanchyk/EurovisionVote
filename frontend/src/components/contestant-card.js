import { createButton, createElement } from '../utils/dom.js';
import { CONTESTANT_FLAGS } from '../utils/constants.js';

export function createContestantCard(contestant, options) {
    const {
        onVote,
        selected,
        disabled,
        votes,
    } = options;

    const card = createElement('article', {
        className: `contestant-card${selected ? ' is-selected' : ''}`,
    });
    const meta = createElement('div', { className: 'contestant-meta' });
    const runningOrder = createElement('span', {
        className: 'running-order',
        text: `#${contestant.runningOrder}`,
    });
    const country = createElement('p', {
        className: 'contestant-country',
        text: `${CONTESTANT_FLAGS[contestant.id] || '🎵'} ${contestant.country}`,
    });
    const artist = createElement('h3', { text: contestant.artist });
    const song = createElement('p', { className: 'contestant-song', text: contestant.song });
    const tally = createElement('p', { className: 'contestant-votes', text: `${votes} votes` });
    const button = createButton(
        selected ? 'Selected Vote' : 'Vote for This Song',
        'primary-button',
        () => onVote(contestant.id),
        { disabled: disabled ? 'disabled' : null },
    );

    meta.append(runningOrder, country);
    card.append(meta, artist, song, tally, button);
    return card;
}
