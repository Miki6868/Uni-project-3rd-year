import { createRouter, createWebHistory } from 'vue-router'
import Job from '../components/Jobs/Job.vue'
import JobDisplay from '../components/Jobs/JobDisplay.vue'
import LogIn from '../components/User/LogIn.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    { path: '/', name: 'LogIn', component: LogIn },
    { path: '/jobs', name: 'JobDisplay', component: JobDisplay },
    { path: '/job', name: 'Job', component: Job }
  ]
})

export default router
