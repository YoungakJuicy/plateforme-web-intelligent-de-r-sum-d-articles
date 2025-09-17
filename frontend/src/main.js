import { createApp } from 'vue'
import App from './App.vue'
import './assets/main.css'
import router from '../Routes'

const app = createApp(App)

app.use(router) // 👉 Ajoute le router à l'application
app.mount('#app')



