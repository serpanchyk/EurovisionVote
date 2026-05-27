import { GLOBAL_LOBBY_CODE, LOCAL_STORAGE_KEYS } from '../utils/constants.js';

const listeners = new Set();

const initialSession = {
    lobbyCode: GLOBAL_LOBBY_CODE,
    status: 'voting',
    hostId: null,
    users: [],
    votes: {},
    results: [],
};

const state = {
    currentUser: null,
    currentLobbyCode: GLOBAL_LOBBY_CODE,
    session: { ...initialSession },
    contestants: [],
    managedUsers: [],
    currentUserDetails: null,
    socketConnected: false,
};

function emitChange() {
    listeners.forEach((listener) => listener(getState()));
}

export function getState() {
    return JSON.parse(JSON.stringify(state));
}

export function subscribe(listener) {
    listeners.add(listener);
    return () => listeners.delete(listener);
}

export function setCurrentUser(user) {
    state.currentUser = user;
    window.localStorage.setItem(
        LOCAL_STORAGE_KEYS.CURRENT_USER,
        JSON.stringify(user),
    );
    emitChange();
}

export function setCurrentLobbyCode(lobbyCode) {
    state.currentLobbyCode = lobbyCode || GLOBAL_LOBBY_CODE;
    window.localStorage.setItem(LOCAL_STORAGE_KEYS.CURRENT_LOBBY_CODE, state.currentLobbyCode);
    emitChange();
}

export function clearCurrentUser() {
    state.currentUser = null;
    state.currentLobbyCode = GLOBAL_LOBBY_CODE;
    state.currentUserDetails = null;
    state.socketConnected = false;
    window.localStorage.removeItem(LOCAL_STORAGE_KEYS.CURRENT_USER);
    window.localStorage.removeItem(LOCAL_STORAGE_KEYS.CURRENT_LOBBY_CODE);
    emitChange();
}

export function setSession(session) {
    state.session = session;
    state.currentLobbyCode = session.lobbyCode || GLOBAL_LOBBY_CODE;
    emitChange();
}

export function resetSessionState() {
    state.session = { ...initialSession };
    emitChange();
}

export function loadPersistedIdentity() {
    const currentUserRaw = window.localStorage.getItem(LOCAL_STORAGE_KEYS.CURRENT_USER);
    const currentLobbyCode = window.localStorage.getItem(LOCAL_STORAGE_KEYS.CURRENT_LOBBY_CODE);
    return {
        currentUser: currentUserRaw ? JSON.parse(currentUserRaw) : null,
        currentLobbyCode: currentLobbyCode || GLOBAL_LOBBY_CODE,
    };
}

export function setContestants(contestants) {
    state.contestants = contestants;
    emitChange();
}

export function setManagedUsers(users) {
    state.managedUsers = users;
    emitChange();
}

export function setCurrentUserDetails(user) {
    state.currentUserDetails = user;
    emitChange();
}

export function setSocketConnected(isConnected) {
    state.socketConnected = isConnected;
    emitChange();
}
