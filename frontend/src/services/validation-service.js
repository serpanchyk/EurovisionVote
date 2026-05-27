export function validateDisplayName(displayName) {
    if (!displayName || !displayName.trim()) {
        return 'Display name cannot be empty.';
    }
    return '';
}

export function validateUserForm({ username, password, confirmPassword }) {
    if (!username || !username.trim()) {
        return 'Username cannot be empty.';
    }
    if (!password) {
        return 'Password cannot be empty.';
    }
    if (password !== confirmPassword) {
        return 'Password and confirm password must match.';
    }
    return '';
}
