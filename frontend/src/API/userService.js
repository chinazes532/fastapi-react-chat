import axios from 'axios';

const apiUrl = "http://localhost:8000";

export default class UserService {
    
    static async register(username, password) {
        try {
            const response = await axios.post(`${apiUrl}/users/register`, {
                username: username,
                password: password
            });
            
            if (response.data.access_token) {
                localStorage.setItem("token", response.data.access_token);
            }
            return response.data;
        } catch (error) {
            throw error;
        }
    }

    static async login(username, password) {
        const params = new URLSearchParams();
        params.append('username', username);
        params.append('password', password);

        try {
            const response = await axios.post(`${apiUrl}/users/login`, params, {
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded'
                }
            });
            
            if (response.data.access_token) {
                localStorage.setItem("token", response.data.access_token);
            }
            return response.data;
        } catch (error) {
            throw error;
        }
    }

    static logout() {
        localStorage.removeItem("token");
    }
}
