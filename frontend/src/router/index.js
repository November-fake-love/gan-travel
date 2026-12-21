import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/', name: 'home', component: () => import('../views/HomeView.vue') },
  { path: '/map', name: 'map', component: () => import('../views/MapView.vue') },
  { path: '/route', name: 'route',
    component: () => import('../views/RoutePlanView.vue') },
  { path: '/spot/:id', name: 'spot',
    component: () => import('../views/SpotDetailView.vue') },
  { path: '/review', name: 'review',
    component: () => import('../views/ReviewListView.vue') },
  { path: '/video', name: 'video',
    component: () => import('../views/VideoFeedView.vue') },
  { path: '/user', name: 'user',
    component: () => import('../views/UserView.vue') },
]

export default createRouter({
  history: createWebHistory(),
  routes,
})
