import { fetchContestants } from './api/contestants-api.js';
import {
    fetchSession,
    fetchResults,
} from './api/session-api.js';
import { showNotification } from './components/notification.js';
import {
    clearCurrentUser,
    getState,
    loadPersistedIdentity,
    resetSessionState,
    setContestants,
    setCurrentLobbyCode,
    setCurrentUser,
    setSession,
    subscribe,
} from './services/app-state.js';
import { createHomePage } from './pages/home-page.js';
import { createLobbyPage } from './pages/lobby-page.js';
import { Router } from './router/router.js';
import { createButton, clearElement, createElement } from './utils/dom.js';
import { VotingSocket } from './websocket/voting-socket.js';

const appRoot = document.getElementById('app');
const navRoot = document.getElementById('topbar-nav');
const socket = new VotingSocket();

function connectSocketForCurrentUser(router) {
    const state = getState();
    if (!state.currentUser || !state.currentLobbyCode) {
        return;
    }
    socket.connect(
        state.currentLobbyCode,
        state.currentUser.userId,
        (message) => handleSocketMessage(message, router),
    );
}

function handleJoinedUser(user, router) {
    setCurrentLobbyCode(user.lobbyCode);
    setCurrentUser(user);
    connectSocketForCurrentUser(router);
}

function createGuardedPage(factory, router) {
    const state = getState();
    if (!state.currentUser) {
        return createHomePage({
            navigate: (path) => router.navigate(path),
            onJoined: (user) => handleJoinedUser(user, router),
        });
    }
    return factory();
}

async function reloadSession() {
    const state = getState();
    const session = await fetchSession(state.currentLobbyCode);
    setSession(session);
    return session;
}

async function reloadResults() {
    const state = getState();
    const payload = await fetchResults(state.currentLobbyCode);
    setSession({
        ...getState().session,
        results: payload.results,
    });
}

function syncRouteWithSession(router) {
    const state = getState();
    if (!state.currentUser) {
        if (router.getPath() !== '/') {
            router.navigate('/');
        }
        return;
    }

    if (router.getPath() !== '/lobby') {
        router.navigate('/lobby');
    }
}

function resetIdentityAndRouteHome(router) {
    socket.disconnect();
    clearCurrentUser();
    resetSessionState();
    router.navigate('/');
}

function renderNavigation(router) {
    const state = getState();
    clearElement(navRoot);
    if (!state.currentUser) {
        return;
    }
    navRoot.append(
        createElement('span', {
            className: 'status-pill',
            text: state.socketConnected ? 'Live' : 'Offline',
        }),
        createButton('Logout', 'ghost-button', () => {
            resetIdentityAndRouteHome(router);
        }),
    );
}

function handleSocketMessage(message, router) {
    if (message.type === 'session_snapshot') {
        setSession(message.payload);
        syncRouteWithSession(router);
        return;
    }
    if (message.type === 'user_joined') {
        showNotification(`${message.payload.displayName} joined the voting party.`, 'info');
    }
    if (message.type === 'user_left') {
        showNotification(`${message.payload.displayName} left the voting party.`, 'info');
    }
    if (message.type === 'vote_submitted') {
        const state = getState();
        const voter = state.session.users.find((user) => user.userId === message.payload.userId);
        if (voter && state.currentUser && voter.userId !== state.currentUser.userId) {
            showNotification(`${voter.displayName} updated a vote.`, 'info');
        }
    }
    if (message.type === 'results_updated') {
        setSession({
            ...getState().session,
            results: message.payload.results,
        });
    }
    if (message.type === 'session_reset') {
        showNotification('The host reset the shared session.', 'info');
        resetIdentityAndRouteHome(router);
        return;
    }
    if (message.type === 'error') {
        showNotification(message.payload.message || 'Live connection error.');
    }
    syncRouteWithSession(router);
}

async function bootstrap() {
    const router = new Router(appRoot, {
        '/': () => createHomePage({
            navigate: (path) => router.navigate(path),
            onJoined: (user) => handleJoinedUser(user, router),
        }),
        '/lobby': () => createGuardedPage(() => createLobbyPage({
            state: getState(),
            reloadResults,
        }), router),
    });

    try {
        const contestantsPayload = await fetchContestants();
        setContestants(contestantsPayload.contestants);

        const persistedIdentity = loadPersistedIdentity();
        if (persistedIdentity.currentUser) {
            setCurrentLobbyCode(persistedIdentity.currentLobbyCode);
            setCurrentUser(persistedIdentity.currentUser);
            await reloadSession();
            connectSocketForCurrentUser(router);
        }
    } catch (error) {
        clearCurrentUser();
        resetSessionState();
        showNotification(error.message);
    }

    subscribe(() => {
        renderNavigation(router);
        router.render();
    });

    renderNavigation(router);
    router.start();
}

bootstrap();
