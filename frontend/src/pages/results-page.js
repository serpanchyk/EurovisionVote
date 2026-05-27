import { resetSession } from '../api/session-api.js';
import { createResultsChart } from '../components/results-chart.js';
import { showNotification } from '../components/notification.js';
import { createButton, createElement } from '../utils/dom.js';

export function createResultsPage({ state, navigate }) {
    const section = createElement('section', { className: 'page results-page' });
    const panel = createElement('div', { className: 'panel celebration-panel' });
    panel.append(
        createElement('p', { className: 'eyebrow', text: `Lobby ${state.currentLobbyCode}` }),
        createElement('p', { className: 'eyebrow', text: 'Final group prediction' }),
        createElement('h2', { text: 'The scoreboard is final.' }),
        createElement('p', {
            className: 'helper-text',
            text: 'Vote totals and percentages are now locked for the whole session.',
        }),
        createResultsChart(state.session.results, true),
    );

    if (state.currentUser && state.currentUser.role === 'host') {
        panel.appendChild(createButton('Reset Session', 'primary-button', async () => {
            try {
                await resetSession(state.currentLobbyCode, state.currentUser.userId);
                navigate('/');
            } catch (error) {
                showNotification(error.message);
            }
        }));
    }

    section.appendChild(panel);
    return section;
}
