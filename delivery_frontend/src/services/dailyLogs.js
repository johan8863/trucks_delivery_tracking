import baseApi from "./baseApi";

export const dalilyLogsApi = {
    getAllDalilyLogs: () => baseApi.get('/delivery/dalily_logs/'),
    getOneDalilyLogs: (id) => baseApi.get(`/delivery/dalily_logs/${id}/`),
    postDalilyLogs: (dalily_log) => baseApi.post('/delivery/dalily_logs/', dalily_log),
    putDalilyLogs: (dalily_log) => baseApi.put(`/delivery/dalily_logs/${dalily_log.id}/`, dalily_log),
    delDalilyLogs: (id) => baseApi.delete(`/delivery/dalily_logs/${id}/`),
}