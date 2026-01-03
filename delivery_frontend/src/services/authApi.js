import baseApi from "./baseApi"

export const authApi = {
    login: async (credentials) => {
        const response = await baseApi.get('/token/', credentials);
        const {access_token, refresh_token} = response.data;
        localStorage.setItem('access_token', access_token);
        localStorage.setItem('refresh_token', refresh_token);
        return response
    },
    refreshToken: async (refresh) => {
        const response = await baseApi.get('/token/refresh/', { refresh });
        const refresh_token = response.data;
        localStorage.setItem('refresh_token', refresh_token);
        return response
    },
    logout: () => {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        return Promise.resolve();
    }
}