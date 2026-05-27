import { clearElement } from '../utils/dom.js';

function normalize(path) {
    return path.startsWith('/') ? path : `/${path}`;
}

function matchUserRoute(path) {
    const match = path.match(/^\/users\/([^/]+)$/);
    return match ? { route: '/users/:id', params: { id: match[1] } } : null;
}

export class Router {
    constructor(root, routes) {
        this.root = root;
        this.routes = routes;
    }

    getPath() {
        const hash = window.location.hash.replace('#', '');
        return normalize(hash || '/');
    }

    navigate(path) {
        window.location.hash = normalize(path);
    }

    render() {
        const path = this.getPath();
        const dynamicMatch = matchUserRoute(path);
        const routeEntry = dynamicMatch
            ? this.routes[dynamicMatch.route]
            : this.routes[path] || this.routes['/'];

        clearElement(this.root);
        this.root.appendChild(routeEntry(dynamicMatch ? dynamicMatch.params : {}));
    }

    start() {
        window.addEventListener('hashchange', () => this.render());
        this.render();
    }
}
