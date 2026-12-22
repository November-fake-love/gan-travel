import request from './request'

export const getCities = () => request.get('/spots/cities')
export const getSpots = (city) =>
  request.get('/spots/list', { params: city ? { city } : {} })
export const getSpotDetail = (id) => request.get(`/spots/${id}`)
export const suggestSpots = (q) =>
  request.get('/spots/suggest', { params: { q } })

export const planIntra = (params) =>
  request.get('/routes/intra', { params })
export const planIntercity = (start, goal) =>
  request.get('/routes/intercity', { params: { start, goal } })

export const getReviews = (spotId) => request.get(`/reviews/${spotId}`)
export const postReview = (data) => request.post('/reviews', data)
export const likeReview = (id) => request.post(`/reviews/${id}/like`)
export const deleteReview = (id) => request.delete(`/reviews/${id}`)

export const getVideoFeed = (limit = 10) =>
  request.get('/videos/feed', { params: { limit } })
export const getTopVideos = (k = 5) =>
  request.get('/videos/top', { params: { k } })
export const likeVideo = (id) => request.post(`/videos/${id}/like`)
export const favoriteVideo = (id) =>
  request.post(`/videos/${id}/favorite`)
export const getVideoComments = (id) =>
  request.get(`/videos/${id}/comments`)
export const postVideoComment = (id, content) =>
  request.post(`/videos/${id}/comments`, { content })
