import { API_ENDPOINTS } from '../utils/constants.js';
import { request } from './http.js';

export function fetchUsers() {
    return request(API_ENDPOINTS.USERS);
}

export function fetchUser(userId) {
    return request(`${API_ENDPOINTS.USERS}/${userId}`);
}

export function createUser(actorId, payload) {
    return request(API_ENDPOINTS.USERS, {
        method: 'POST',
        headers: { 'X-Actor-Id': actorId },
        body: JSON.stringify(payload),
    });
}

export function updateUser(actorId, userId, payload) {
    return request(`${API_ENDPOINTS.USERS}/${userId}`, {
        method: 'PUT',
        headers: { 'X-Actor-Id': actorId },
        body: JSON.stringify(payload),
    });
}

export function deleteUser(actorId, userId) {
    return request(`${API_ENDPOINTS.USERS}/${userId}`, {
        method: 'DELETE',
        headers: { 'X-Actor-Id': actorId },
    });
}
