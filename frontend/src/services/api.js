import axios from 'axios';

const API_BASE_URL = 'http://127.0.0.1:5000/api';

export const api = {
  // Auth APIs
  signup: (data) => axios.post(`${API_BASE_URL}/auth/signup`, data),
  signin: (data) => axios.post(`${API_BASE_URL}/auth/signin`, data),
  
  // Currency APIs
  convertCurrency: (data) => axios.post(`${API_BASE_URL}/currency/convert`, data),
  
  // Wallet APIs
  getWallet: (userId) => axios.get(`${API_BASE_URL}/wallet/${userId}`),
  updateWallet: (userId, data) => axios.put(`${API_BASE_URL}/wallet/${userId}/update`, data),
  transferMoney: (data) => axios.post(`${API_BASE_URL}/wallet/transfer`, data),
  
  // User APIs
  uploadPhoto: (userId, data) => axios.post(`${API_BASE_URL}/user/${userId}/profile-photo`, data),
  getUsers: () => axios.get(`${API_BASE_URL}/users`),
};
