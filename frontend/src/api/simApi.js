import api from "./axiosInstance";

export const activateSIM = (data) => api.post("/sims/", data);
export const getMySIMs = () => api.get("/sims/my");