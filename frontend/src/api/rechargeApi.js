import api from "./axiosInstance";

export const rechargeSIM = (data) => api.post("/recharge/", data);
export const getHistory = (simId) => api.get(`/recharge/${simId}`);
export const requestRecharge = (data) => api.post("/recharge/request", data);
export const getRechargeRequests = () => api.get("/recharge/requests");
export const approveRechargeRequest = (requestId, admin_note = "") =>
  api.post(`/recharge/requests/${requestId}/approve`, { admin_note });
export const rejectRechargeRequest = (requestId, admin_note = "") =>
  api.post(`/recharge/requests/${requestId}/reject`, { admin_note });
