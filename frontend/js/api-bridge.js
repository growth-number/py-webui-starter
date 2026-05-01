const API = {
    baseURL: 'http://127.0.0.1:8000/api',

    async request(endpoint, method, body) {
        const options = {
            method: method || 'GET',
            headers: { 'Content-Type': 'application/json' }
        };
        if (body) options.body = JSON.stringify(body);

        const response = await fetch(`${this.baseURL}${endpoint}`, options);
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        return await response.json();
    },

    health() { return this.request('/health', 'GET'); },
    formatJSON(jsonStr) { return this.request('/format-json', 'POST', { json: jsonStr }); },
    minifyJSON(jsonStr) { return this.request('/minify-json', 'POST', { json: jsonStr }); }
};
