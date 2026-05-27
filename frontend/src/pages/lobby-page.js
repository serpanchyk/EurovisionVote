import { voteForContestant } from '../api/session-api.js';
import { createContestantCard } from '../components/contestant-card.js';
import { createResultsChart } from '../components/results-chart.js';
import { createUserList } from '../components/user-list.js';
import { showNotification } from '../components/notification.js';
import { createElement } from '../utils/dom.js';

export function createLobbyPage({ state, reloadResults }) {
    const section = createElement('section', { className: 'page lobby-page unified-lobby-page' });
    const heroPanel = createElement('div', { className: 'panel accent-panel live-lobby-panel' });
    const layout = createElement('div', { className: 'unified-lobby-layout' });
    const usersPanel = createElement('aside', { className: 'panel lobby-sidebar' });
    const resultsPanel = createElement('aside', { className: 'panel results-panel lobby-sidebar' });
    const cardsPanel = createElement('div', { className: 'panel voting-board-panel' });
    const cards = createElement('div', { className: 'contestant-grid' });
    const selectedContestantId = state.currentUser
        ? state.session.votes[state.currentUser.userId]
        : null;
    const totalVotes = Object.keys(state.session.votes).length;

    heroPanel.append(
        createElement('p', { className: 'eyebrow', text: 'Global voting session' }),
        createElement('h2', { text: 'Live Eurovision watch-party board' }),
        createElement('p', {
            text: 'Vote from this page, watch the scoreboard move in real time, and keep an eye on everyone currently connected.',
        }),
    );

    usersPanel.append(
        createElement('p', { className: 'eyebrow', text: 'Connected now' }),
        createElement('h3', { text: `${state.session.users.length} party guests` }),
        createElement('p', {
            className: 'helper-text',
            text: state.socketConnected
                ? 'Live connection is active.'
                : 'Live connection is reconnecting.',
        }),
        createUserList(state.session.users, state.session.hostId),
    );

    resultsPanel.append(
        createElement('p', { className: 'eyebrow', text: 'Live results' }),
        createElement('h3', { text: 'Real-time scoreboard' }),
        createElement('p', {
            className: 'helper-text',
            text: `${totalVotes} ${totalVotes === 1 ? 'vote is' : 'votes are'} currently shown live.`,
        }),
        createResultsChart(state.session.results, false),
    );

    cardsPanel.append(
        createElement('p', { className: 'eyebrow', text: 'Vote now' }),
        createElement('h3', { text: 'Eurovision 2026 finalists' }),
        cards,
    );

    state.contestants.forEach((contestant) => {
        const result = state.session.results.find((item) => item.contestantId === contestant.id);
        cards.appendChild(createContestantCard(
            contestant,
            {
                selected: selectedContestantId === contestant.id,
                disabled: state.session.status === 'closed',
                votes: result ? result.votes : 0,
                onVote: async (contestantId) => {
                    try {
                        await voteForContestant(
                            state.currentLobbyCode,
                            state.currentUser.userId,
                            contestantId,
                        );
                        await reloadResults();
                    } catch (error) {
                        showNotification(error.message);
                    }
                },
            },
        ));
    });

    layout.append(usersPanel, cardsPanel, resultsPanel);
    section.append(heroPanel, layout);
    return section;
}
