import {
    createUser,
    deleteUser,
    updateUser,
} from '../api/users-api.js';
import { openModal } from '../components/modal.js';
import { showNotification } from '../components/notification.js';
import { validateUserForm } from '../services/validation-service.js';
import { createButton, createElement } from '../utils/dom.js';

function createUserForm(initialValues, onSubmit) {
    const wrapper = createElement('form', { className: 'user-form' });
    const username = createElement('input', {
        className: 'text-input',
        attrs: { placeholder: 'Username', value: initialValues.username || '' },
    });
    const password = createElement('input', {
        className: 'text-input',
        attrs: { placeholder: 'Password', type: 'password', value: initialValues.password || '' },
    });
    const confirmPassword = createElement('input', {
        className: 'text-input',
        attrs: { placeholder: 'Confirm password', type: 'password', value: initialValues.confirmPassword || '' },
    });
    const role = createElement('select', { className: 'text-input' });
    ['admin', 'regular'].forEach((value) => {
        const option = createElement('option', { text: value, attrs: { value } });
        if (value === initialValues.role) {
            option.selected = true;
        }
        role.appendChild(option);
    });
    const actions = createElement('div', { className: 'modal-actions' });
    const submit = createButton('OK', 'primary-button', async () => {
        const payload = {
            username: username.value.trim(),
            password: password.value,
            confirmPassword: confirmPassword.value,
            role: role.value,
        };
        const error = validateUserForm(payload);
        if (error) {
            showNotification(error);
            return;
        }
        await onSubmit(payload);
    });
    const cancel = createElement('button', {
        className: 'ghost-button',
        text: 'Cancel',
        attrs: { type: 'button' },
    });
    cancel.addEventListener('click', () => {
        document.getElementById('modal-root').innerHTML = '';
    });
    actions.append(submit, cancel);
    wrapper.append(username, password, confirmPassword, role, actions);
    return wrapper;
}

export function createUsersPage({ state, navigate, reloadUsers }) {
    const section = createElement('section', { className: 'page users-page' });
    const panel = createElement('div', { className: 'panel' });
    const titleRow = createElement('div', { className: 'section-row' });
    const heading = createElement('div');
    heading.append(
        createElement('h2', { text: 'User Management' }),
        createElement('p', {
            text: 'Admins can create, edit, and delete party accounts. Regular users can only view basic information.',
        }),
    );
    titleRow.append(heading);

    if (state.currentUser.managementRole === 'admin') {
        titleRow.appendChild(createButton('Create User', 'primary-button', () => {
            const form = createUserForm(
                {
                    username: '',
                    password: '',
                    confirmPassword: '',
                    role: 'regular',
                },
                async (payload) => {
                    try {
                        await createUser(state.currentUser.userId, payload);
                        document.getElementById('modal-root').innerHTML = '';
                        await reloadUsers();
                    } catch (error) {
                        showNotification(error.message);
                    }
                },
            );
            openModal({ title: 'Create user', content: form, onClose: () => {} });
        }));
    }

    panel.appendChild(titleRow);

    const table = createElement('div', { className: 'user-table' });
    state.managedUsers.forEach((user) => {
        const row = createElement('div', { className: 'user-table-row' });
        const info = createElement('div', { className: 'user-table-copy' });
        info.append(
            createElement('strong', { text: user.username }),
            createElement('span', {
                text: `${user.role === 'admin' ? 'Admin' : 'Regular'} · joined ${user.participationCount} time${user.participationCount === 1 ? '' : 's'}${user.activeInSession ? ' · active now' : ''}`,
            }),
        );
        const actions = createElement('div', { className: 'user-table-actions' });
        actions.appendChild(createButton('View', 'ghost-button', () => {
            navigate(`/users/${user.id}`);
        }));
        if (state.currentUser.managementRole === 'admin') {
            actions.appendChild(createButton('Edit', 'ghost-button', () => {
                const form = createUserForm(
                    {
                        username: user.username,
                        password: 'eurovote',
                        confirmPassword: 'eurovote',
                        role: user.role,
                    },
                    async (payload) => {
                        try {
                            await updateUser(state.currentUser.userId, user.id, payload);
                            document.getElementById('modal-root').innerHTML = '';
                            await reloadUsers();
                        } catch (error) {
                            showNotification(error.message);
                        }
                    },
                );
                openModal({ title: 'Edit user', content: form, onClose: () => {} });
            }));
            actions.appendChild(createButton('Delete', 'ghost-button danger-button', async () => {
                try {
                    await deleteUser(state.currentUser.userId, user.id);
                    await reloadUsers();
                } catch (error) {
                    showNotification(error.message);
                }
            }));
        }
        row.append(info, actions);
        table.appendChild(row);
    });

    panel.appendChild(table);
    section.appendChild(panel);
    return section;
}
