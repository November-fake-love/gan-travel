import axios from 'axios'

const request = axios.create({
  baseURL: import.meta.env.VITE_API_BASE || '/api',
  timeout: 15000,
})

request.interceptors.response.use(
  (response) => response.data,
  (error) => {
    console.error('请求失败:', error.message)
    return Promise.reject(error)
  },
)

export default request
