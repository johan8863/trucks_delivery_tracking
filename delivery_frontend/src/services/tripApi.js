import baseApi from "./baseApi";

export const tripApi = {
    getAllTrips: () => baseApi.get('/delivery/trips/'),
    getOneTrip: (id) => baseApi.get(`/delivery/trips/${id}/`),
    postTrip: (trip) => baseApi.post('/delivery/trips/', trip),
    putTrip: (trip) => baseApi.put(`/delivery/trips/${trip.id}/`, trip),
    delTrip: (id) => baseApi.delete(`/delivery/trips/${id}/`),
}