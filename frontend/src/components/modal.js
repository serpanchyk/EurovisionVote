import { clearElement, createButton, createElement } from '../utils/dom.js';

export function openModal({ title, content, onClose }) {
    const root = document.getElementById('modal-root');
    clearElement(root);

    const overlay = createElement('div', { className: 'modal-overlay' });
    const modal = createElement('div', { className: 'modal-card' });
    const header = createElement('div', { className: 'modal-header' });
    const titleNode = createElement('h3', { text: title });
    const closeButton = createButton('Close', 'ghost-button', () => {
        clearElement(root);
        onClose();
    });

    header.append(titleNode, closeButton);
    modal.append(header, content);
    overlay.appendChild(modal);
    overlay.addEventListener('click', (event) => {
        if (event.target === overlay) {
            clearElement(root);
            onClose();
        }
    });
    root.appendChild(overlay);
}
