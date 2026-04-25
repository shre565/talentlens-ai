import axios from 'axios'

const API_BASE = '/api'

const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  },
})

export const searchProfiles = async (name, company) => {
  const response = await api.get('/search/', {
    params: { name, company }
  })
  return response.data
}

export const chatSearch = async (query) => {
  const response = await api.post('/chat/', {
    message: query,
    session_id: 'default'
  })
  return response.data
}

export const getInsights = async () => {
  const response = await api.get('/insights/dashboard/')
  return response.data
}

export const matchResume = async (resumeText) => {
  const response = await api.post('/match-resume/', { resume_text: resumeText })
  return response.data
}

export default api

