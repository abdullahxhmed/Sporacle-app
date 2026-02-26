export const fetchApi = async (endpoint: string, options: RequestInit = {}) => {
    try {
        const res = await fetch(`/api${endpoint}`, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers,
            },
            ...options,
        });
        if (!res.ok) throw new Error(`API Error: ${res.statusText}`);
        return await res.json();
    } catch (err) {
        console.error(`Failed to fetch ${endpoint}:`, err);
        throw err;
    }
};
