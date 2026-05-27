async function parseJson(response) {
    const payload = await response.json().catch(() => ({}));
    if (!response.ok) {
        throw new Error(payload.detail || 'Request failed.');
    }
    return payload;
}

export async function request(url, options = {}) {
    const response = await window.fetch(url, {
        headers: {
            'Content-Type': 'application/json',
            ...(options.headers || {}),
        },
        ...options,
    });
    return parseJson(response);
}
