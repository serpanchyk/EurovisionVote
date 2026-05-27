export function createElement(tagName, options = {}) {
    const element = document.createElement(tagName);
    const {
        className,
        text,
        html,
        attrs,
    } = options;

    if (className) {
        element.className = className;
    }
    if (typeof text === 'string') {
        element.textContent = text;
    }
    if (typeof html === 'string') {
        element.innerHTML = html;
    }
    if (attrs) {
        Object.entries(attrs).forEach(([key, value]) => {
            if (value !== undefined && value !== null) {
                element.setAttribute(key, value);
            }
        });
    }

    return element;
}

export function clearElement(element) {
    while (element.firstChild) {
        element.removeChild(element.firstChild);
    }
}

export function createButton(label, className, onClick, attrs = {}) {
    const button = createElement('button', {
        className,
        text: label,
        attrs: {
            type: 'button',
            ...attrs,
        },
    });
    button.addEventListener('click', onClick);
    return button;
}
