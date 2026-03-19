import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'Dashboard',
    component: () => import('../views/Dashboard.vue')
  },
  {
    path: '/scanner',
    name: 'Scanner',
    component: () => import('../views/Scanner.vue')
  },
  {
    path: '/organizer',
    name: 'Organizer',
    component: () => import('../views/Organizer.vue')
  },
  {
    path: '/browser',
    name: 'Browser',
    component: () => import('../views/Browser.vue')
  },
  {
    path: '/categories',
    name: 'Categories',
    component: () => import('../views/Categories.vue')
  },
  {
    path: '/rules',
    name: 'Rules',
    component: () => import('../views/Rules.vue')
  },
  {
    path: '/ai-settings',
    name: 'AISettings',
    component: () => import('../views/AISettings.vue')
  },
  {
    path: '/settings',
    name: 'Settings',
    component: () => import('../views/Settings.vue')
  },
  {
    path: '/reports',
    name: 'Reports',
    component: () => import('../views/Reports.vue')
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
