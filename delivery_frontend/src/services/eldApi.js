import baseApi from "./baseApi";

export const eldLogsApi = {
    getAllEldLogs: () => baseApi.get('/delivery/eld_logss/'),
    getOneEld_log: (id) => baseApi.get(`/delivery/eld_logss/${id}/`),
    postEld_log: (eld_log) => baseApi.post('/delivery/eld_logss/', eld_log),
    putEld_log: (eld_log) => baseApi.put(`/delivery/eld_logss/${eld_log.id}/`, eld_log),
    delEld_log: (id) => baseApi.delete(`/delivery/eld_logss/${id}/`),
}