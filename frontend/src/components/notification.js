import { createElement } from '../utils/dom.js';

let timeoutId = null;

export function showNotification(message, type = 'error') {
    const root = document.getElementById('notification-root');
    root.innerHTML = '';
    const card = createElement('div', {
        className: `notification notification-${type}`,
        text: message,
    });
    root.appendChild(card);
    window.clearTimeout(timeoutId);
    timeoutId = window.setTimeout(() => {
        root.innerHTML = '';
    }, 3500);
}
