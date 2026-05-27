import { joinSession } from '../api/session-api.js';
import { showNotification } from '../components/notification.js';
import { validateDisplayName } from '../services/validation-service.js';
import { createButton, createElement } from '../utils/dom.js';

function createEntryPanel({ onSubmit }) {
    const panel = createElement('div', { className: 'panel entry-panel' });
    const form = createElement('div', { className: 'entry-form' });
    const displayName = createElement('input', {
        className: 'text-input',
        attrs: {
            placeholder: 'Enter display name',
            maxlength: '32',
            autocomplete: 'nickname',
        },
    });
    const action = createButton('Join Voting Party', 'primary-button', async () => {
        const displayNameError = validateDisplayName(displayName.value);
        if (displayNameError) {
            showNotification(displayNameError);
            return;
        }
        try {
            await onSubmit({
                displayName: displayName.value.trim(),
            });
        } catch (error) {
            showNotification(error.message);
        }
    });

    displayName.addEventListener('keydown', (event) => {
        if (event.key === 'Enter') {
            action.click();
        }
    });

    form.append(displayName);
    panel.append(
        createElement('p', { className: 'eyebrow', text: 'Live Entry' }),
        createElement('h3', { text: 'Join the party' }),
        createElement('p', {
            text: 'Use a display name and enter the shared Eurovision voting board.',
        }),
        form,
        action,
    );
    return panel;
}

export function createHomePage({ navigate, onJoined }) {
    const section = createElement('section', { className: 'page hero-page' });
    const wrapper = createElement('div', { className: 'home-layout home-layout-single' });
    const hero = createElement('div', { className: 'panel hero-panel home-hero' });

    hero.append(
        createElement('p', { className: 'eyebrow', text: 'EuroVote 2026 Party' }),
        createElement('h2', { text: 'Join one shared live Eurovision voting party.' }),
        createElement('p', {
            text: 'Everyone lands on the same page with the finalists, the connected users list, and the live scoreboard.',
        }),
        createElement('p', {
            className: 'helper-text',
            text: 'Join the shared Eurovision 2026 voting session and vote live with friends.',
        }),
    );

    wrapper.append(
        hero,
        createEntryPanel({
            onSubmit: async ({ displayName }) => {
                const user = await joinSession(displayName);
                onJoined(user);
                navigate('/lobby');
            },
        }),
    );

    section.appendChild(wrapper);
    return section;
}
