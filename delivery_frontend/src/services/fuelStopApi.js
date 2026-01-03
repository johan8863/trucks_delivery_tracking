import baseApi from "./baseApi";

export const fuelStopApi = {
    getAllFuelStops: () => baseApi.get('/delivery/fuel_stops/'),
    getOneFuelStop: (id) => baseApi.get(`/delivery/fuel_stops/${id}/`),
    postFuelStop: (fuelStop) => baseApi.post('/delivery/fuel_stops/', fuelStop),
    putFuelStop: (fuelStop) => baseApi.put(`/delivery/fuel_stops/${fuelStop.id}/`, fuelStop),
    delFuelStop: (id) => baseApi.delete(`/delivery/fuel_stops/${id}/`),
}