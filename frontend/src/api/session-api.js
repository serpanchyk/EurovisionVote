import { API_ENDPOINTS, GLOBAL_LOBBY_CODE } from '../utils/constants.js';
import { request } from './http.js';

export function fetchSession(lobbyCode = GLOBAL_LOBBY_CODE) {
    return request(`${API_ENDPOINTS.SESSION}?lobbyCode=${encodeURIComponent(lobbyCode)}`);
}

export function joinSession(displayName, lobbyCode = GLOBAL_LOBBY_CODE) {
    return request(API_ENDPOINTS.SESSION_JOIN, {
        method: 'POST',
        body: JSON.stringify({ displayName, lobbyCode }),
    });
}

export function createLobby(displayName) {
    return joinSession(displayName, GLOBAL_LOBBY_CODE);
}

export function startSession() {
    return Promise.resolve({ status: 'voting' });
}

export function voteForContestant(lobbyCode, userId, contestantId) {
    return request(API_ENDPOINTS.SESSION_VOTE, {
        method: 'POST',
        body: JSON.stringify({ lobbyCode, userId, contestantId }),
    });
}

export function resetSession(lobbyCode, hostId) {
    return request(API_ENDPOINTS.SESSION_RESET, {
        method: 'POST',
        body: JSON.stringify({ lobbyCode, hostId }),
    });
}

export function closeSession() {
    return Promise.resolve({ status: 'voting' });
}

export function fetchResults(lobbyCode = GLOBAL_LOBBY_CODE) {
    return request(`${API_ENDPOINTS.SESSION_RESULTS}?lobbyCode=${encodeURIComponent(lobbyCode)}`);
}
