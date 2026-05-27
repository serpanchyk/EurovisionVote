import { createElement } from '../utils/dom.js';

export function createUserList(users, hostId) {
    const list = createElement('div', { className: 'user-list' });
    users.forEach((user) => {
        const item = createElement('div', { className: 'user-pill' });
        const details = createElement('div', { className: 'user-pill-copy' });
        details.append(
            createElement('strong', { text: user.displayName }),
            createElement('span', {
                text: user.managementRole === 'admin' ? 'Admin access' : 'Regular participant',
            }),
        );
        const badge = createElement('span', {
            className: 'user-role',
            text: user.userId === hostId ? 'Host' : 'Guest',
        });
        item.append(details, badge);
        list.appendChild(item);
    });
    return list;
}
