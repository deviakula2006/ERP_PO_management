const API_URL = 'http://localhost:8000';

const Auth = {
    login: async (username, password) => {
        try {
            const formData = new FormData();
            formData.append('username', username);
            formData.append('password', password);

            const response = await fetch(`${API_URL}/auth/login`, {
                method: 'POST',
                body: formData
            });

            if (response.ok) {
                const data = await response.json();
                localStorage.setItem('token', data.access_token);
                return true;
            }
            return false;
        } catch (error) {
            console.error('Login error:', error);
            return false;
        }
    },

    signup: async (username, email, password) => {
        try {
            const response = await fetch(`${API_URL}/auth/signup`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username, email, password })
            });
            return response.ok;
        } catch (error) {
            console.error('Signup error:', error);
            return false;
        }
    },

    mockLogin: (provider) => {
        // Just for demo purposes
        localStorage.setItem('token', 'mock-token-' + provider);
    },

    logout: () => {
        localStorage.removeItem('token');
        window.location.href = 'index.html';
    },

    getToken: () => localStorage.getItem('token'),

    isAuthenticated: () => !!localStorage.getItem('token')
};

const API = {
    fetch: async (endpoint, options = {}) => {
        const token = Auth.getToken();
        const headers = {
            'Content-Type': 'application/json',
            ...(token && { 'Authorization': `Bearer ${token}` }),
            ...options.headers
        };

        const response = await fetch(`${API_URL}${endpoint}`, {
            ...options,
            headers
        });

        if (response.status === 401) {
            Auth.logout();
            return null;
        }

        if (!response.ok) {
            const errorData = await response.json().catch(() => ({ detail: 'Unknown error' }));
            throw new Error(errorData.detail || 'API request failed');
        }

        return response.json();
    },

    getVendors: () => API.fetch('/vendors/'),
    getProducts: () => API.fetch('/products/'),
    getOrders: () => API.fetch('/orders/'),
    getOrder: (id) => API.fetch(`/orders/${id}`),
    createOrder: (data) => API.fetch('/orders/', {
        method: 'POST',
        body: JSON.stringify(data)
    }),
    createVendor: (data) => API.fetch('/vendors/', {
        method: 'POST',
        body: JSON.stringify(data)
    }),
    updateVendor: (id, data) => API.fetch(`/vendors/${id}`, {
        method: 'PUT',
        body: JSON.stringify(data)
    }),
    deleteVendor: (id) => API.fetch(`/vendors/${id}`, {
        method: 'DELETE'
    }),
    createProduct: (data) => API.fetch('/products/', {
        method: 'POST',
        body: JSON.stringify(data)
    }),
    updateProduct: (id, data) => API.fetch(`/products/${id}`, {
        method: 'PUT',
        body: JSON.stringify(data)
    }),
    deleteProduct: (id) => API.fetch(`/products/${id}`, {
        method: 'DELETE'
    }),
    deleteOrder: (id) => API.fetch(`/orders/${id}`, {
        method: 'DELETE'
    })
};

// Real-time Notifications Setup
const setupNotifications = () => {
    if (typeof io !== 'undefined') {
        const socket = io('http://localhost:3000');
        
        socket.on('notification', (data) => {
            showNotification(data.message);
        });
        
        socket.on('connect', () => console.log('Connected to notification service'));
    }
};

const showNotification = (message) => {
    const toastContainer = document.getElementById('toast-container') || createToastContainer();
    const toast = document.createElement('div');
    toast.className = 'toast show align-items-center text-white bg-primary border-0 mb-2';
    toast.role = 'alert';
    toast.innerHTML = `
        <div class="d-flex">
            <div class="toast-body">${message}</div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
        </div>
    `;
    toastContainer.appendChild(toast);
    setTimeout(() => toast.remove(), 5000);
};

const createToastContainer = () => {
    const container = document.createElement('div');
    container.id = 'toast-container';
    container.className = 'toast-container position-fixed bottom-0 end-0 p-3';
    document.body.appendChild(container);
    return container;
};

// Initialize notifications if on a protected page
if (!window.location.pathname.endsWith('index.html')) {
    setupNotifications();
}

// Check auth on protected pages
if (!window.location.pathname.endsWith('index.html') && !Auth.isAuthenticated()) {
    // Auth.logout(); // Commented out for easier testing without a running backend
}
