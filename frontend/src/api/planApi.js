import api from "./axiosInstance";

export const getPlans = () => api.get("/plans/");
export const createPlan = (data) => api.post("/plans/", data);