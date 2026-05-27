import { closeSession, voteForContestant } from '../api/session-api.js';
import { createContestantCard } from '../components/contestant-card.js';
import { createResultsChart } from '../components/results-chart.js';
import { showNotification } from '../components/notification.js';
import { createButton, createElement } from '../utils/dom.js';

export function createVotingPage({
    state,
    reloadResults,
    reloadSession,
    navigate,
}) {
    const section = createElement('section', { className: 'page voting-page' });
    const layout = createElement('div', { className: 'voting-layout' });
    const cards = createElement('div', { className: 'contestant-grid' });
    const sidebar = createElement('aside', { className: 'panel results-panel' });
    const selectedContestantId = state.session.votes[state.currentUser.userId];
    const totalVotes = Object.keys(state.session.votes).length;

    state.contestants.forEach((contestant) => {
        const result = state.session.results.find((item) => item.contestantId === contestant.id);
        cards.appendChild(createContestantCard(
            contestant,
            {
                selected: selectedContestantId === contestant.id,
                disabled: state.session.status !== 'voting',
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

    sidebar.append(
        createElement('p', { className: 'eyebrow', text: `Lobby ${state.currentLobbyCode}` }),
        createElement('h2', { text: 'Live Scoreboard' }),
        createElement('p', {
            className: 'helper-text',
            text: `${totalVotes} ${totalVotes === 1 ? 'vote is' : 'votes are'} currently shown live.`,
        }),
        createResultsChart(state.session.results, false),
    );

    if (state.currentUser.role === 'host') {
        sidebar.appendChild(createButton('Close Voting', 'secondary-button', async () => {
            try {
                await closeSession(state.currentLobbyCode, state.currentUser.userId);
                await reloadSession();
                navigate('/results');
            } catch (error) {
                showNotification(error.message);
            }
        }));
    }

    layout.append(cards, sidebar);
    section.appendChild(layout);
    return section;
}
