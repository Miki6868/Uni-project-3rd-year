import { createApp } from 'vue'
import { createPinia } from 'pinia'
import './style.css'
import App from './App.vue'
import router from './router'
import './axios'
const app = createApp(App)

app.use(createPinia())
// app.use(VuePapaParse)
app.use(router)
// app.use(fontAwesome)
// app.use(plugin, defaultConfig)
app.mount('#app')
