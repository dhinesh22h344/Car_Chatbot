import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  headers: { 'Content-Type': 'application/json' },
  timeout: 15000,
})

export const sendMessage = (message) => api.post('/chat/', { message })
export const getSuggestions = () => api.get('/suggestions/')
export const lookupCar = (number) => api.get(`/cars/${number}/`)
export const getTips = () => api.get('/tips/')
export const getWarningLights = () => api.get('/warning-lights/')
export const getIssues = () => api.get('/issues/')
