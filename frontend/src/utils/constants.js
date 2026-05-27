export const ROUTES = {
    HOME: '/',
    LOBBY: '/lobby',
};

export const GLOBAL_LOBBY_CODE = 'GLOBAL';

export const API_ENDPOINTS = {
    CONTESTANTS: '/api/contestants',
    SESSION: '/api/session',
    SESSION_CREATE: '/api/session/create',
    SESSION_JOIN: '/api/session/join',
    SESSION_VOTE: '/api/session/vote',
    SESSION_RESET: '/api/session/reset',
    SESSION_RESULTS: '/api/session/results',
    USERS: '/api/users',
};

export const SESSION_STATUSES = {
    VOTING: 'voting',
    CLOSED: 'closed',
};

export const LOCAL_STORAGE_KEYS = {
    CURRENT_USER: 'eurovote-current-user',
    CURRENT_LOBBY_CODE: 'eurovote-current-lobby-code',
};

export const CONTESTANT_FLAGS = {
    denmark: '🇩🇰',
    germany: '🇩🇪',
    israel: '🇮🇱',
    belgium: '🇧🇪',
    albania: '🇦🇱',
    greece: '🇬🇷',
    ukraine: '🇺🇦',
    australia: '🇦🇺',
    serbia: '🇷🇸',
    malta: '🇲🇹',
    czechia: '🇨🇿',
    bulgaria: '🇧🇬',
    croatia: '🇭🇷',
    'united-kingdom': '🇬🇧',
    france: '🇫🇷',
    moldova: '🇲🇩',
    finland: '🇫🇮',
    poland: '🇵🇱',
    lithuania: '🇱🇹',
    sweden: '🇸🇪',
    cyprus: '🇨🇾',
    italy: '🇮🇹',
    norway: '🇳🇴',
    romania: '🇷🇴',
    austria: '🇦🇹',
};
