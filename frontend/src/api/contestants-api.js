import { API_ENDPOINTS } from '../utils/constants.js';
import { request } from './http.js';

export function fetchContestants() {
    return request(API_ENDPOINTS.CONTESTANTS);
}
