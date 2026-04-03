import api from "./axiosInstance";

export const getAdminOverview = () => api.get("/admin/overview");
