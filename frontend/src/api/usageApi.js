import api from "./axiosInstance";

export const getUsage = (simId) => api.get(`/usage/${simId}`);