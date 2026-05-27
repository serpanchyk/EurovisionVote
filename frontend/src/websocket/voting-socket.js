import { setSocketConnected } from '../services/app-state.js';

export class VotingSocket {
    constructor() {
        this.socket = null;
    }

    connect(lobbyCode, userId, onMessage) {
        this.disconnect();
        const protocol = window.location.protocol === 'https:' ? 'wss' : 'ws';
        this.socket = new WebSocket(
            `${protocol}://${window.location.host}/ws/session?lobbyCode=${encodeURIComponent(lobbyCode)}&userId=${encodeURIComponent(userId)}`,
        );

        this.socket.addEventListener('open', () => {
            setSocketConnected(true);
        });

        this.socket.addEventListener('message', (event) => {
            const data = JSON.parse(event.data);
            onMessage(data);
        });

        this.socket.addEventListener('close', () => {
            setSocketConnected(false);
        });

        this.socket.addEventListener('error', () => {
            setSocketConnected(false);
        });
    }

    disconnect() {
        if (this.socket) {
            this.socket.close();
            this.socket = null;
        }
        setSocketConnected(false);
    }
}
