import { createElement } from '../utils/dom.js';
import { CONTESTANT_FLAGS } from '../utils/constants.js';

export function createResultsChart(results, sessionClosed) {
    const wrapper = createElement('div', { className: 'results-chart' });
    const totalVotes = results.reduce((sum, result) => sum + result.votes, 0);
    results.forEach((result, index) => {
        const row = createElement('div', {
            className: `result-row${index === 0 && result.votes > 0 ? ' is-leading' : ''}`,
        });
        const label = createElement('div', {
            className: 'result-label',
            html: `<strong>${CONTESTANT_FLAGS[result.contestantId] || '🎵'} ${result.country}</strong><span>${result.artist} · ${result.song}</span>`,
        });
        const bar = createElement('div', { className: 'result-bar' });
        const percentage = totalVotes > 0 ? Math.round((result.votes / totalVotes) * 100) : 0;
        const fill = createElement('div', {
            className: 'result-fill',
            attrs: {
                style: `width: ${Math.max(percentage, result.votes > 0 ? 14 : 6)}%;`,
            },
        });
        const count = createElement('span', {
            className: 'result-count',
            text: `${result.votes} vote${result.votes === 1 ? '' : 's'} · ${percentage}%`,
        });
        bar.appendChild(fill);
        row.append(label, bar, count);
        if (sessionClosed && index === 0 && result.votes > 0) {
            row.appendChild(createElement('span', {
                className: 'winner-badge',
                text: 'Group winner',
            }));
        }
        wrapper.appendChild(row);
    });
    return wrapper;
}
