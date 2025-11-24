import { createRouter, createWebHistory } from 'vue-router'
import CheckView from '@/views/CheckView.vue'
import RegisterView from '@/views/RegisterView.vue'
import AdminLoginView from '@/views/AdminLoginView.vue'
import AdminDashboardView from '@/views/AdminDashboardView.vue'
import AdminTableView from "@/views/AdminTableView.vue";

const routes = [
  { path: '/', name: 'check', component: CheckView },
  { path: '/register', name: 'register', component: RegisterView },
  { path: '/admin', name: 'admin-login', component: AdminLoginView },
  { path: '/admin/dashboard', name: 'admin-dashboard', component: AdminDashboardView, meta: { requiresAuth: true } },
  { path: "/admin/tabela", component: AdminTableView },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
