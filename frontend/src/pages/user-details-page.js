import { createElement } from '../utils/dom.js';

export function createUserDetailsPage({ user }) {
    const section = createElement('section', { className: 'page user-details-page' });
    const panel = createElement('div', { className: 'panel' });
    panel.append(
        createElement('p', { className: 'eyebrow', text: 'User profile' }),
        createElement('h2', { text: user.username }),
        createElement('p', { text: `Role: ${user.role === 'admin' ? 'Admin' : 'Regular'}` }),
        createElement('p', { text: `Joined shared sessions: ${user.participationCount}` }),
        createElement('p', { text: `Currently active: ${user.activeInSession ? 'Yes' : 'No'}` }),
    );
    section.appendChild(panel);
    return section;
}
