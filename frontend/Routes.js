import { createRouter, createWebHistory } from 'vue-router';
//import Contact from '../components/User/Contact.vue'; // adapte le chemin si nécessaire
//import Home from '../components/User/Home.vue'; // ou App.vue si tu veux
import Register from './src/components/Register.vue';
import Login from './src/components/Login.vue';
import SidebarLeft from './src/components/SidebarLeft.vue';
import Articles from './src/components/Articles.vue'
import Home from './src/components/Home.vue'
import DasboardAdmin from './src/components/DasboardAdmin.vue'
import Dasboarduser from './src/components/Dasboarduser.vue'
import Form from './src/components/Form.vue'
import Form2 from './src/components/Form2.vue'



const routes = [
  //{ path: '/', name: 'Home', component: Home },
  { path: '/register', name: 'Register', component: Register },
  { path: '/login', name: 'Login', component: Login },
  { path: '/sidebarleft', name: 'SidebarLeft', component: SidebarLeft },
  { path: '/articles', component: Articles },
  { path: '/', component: Home },
  { path: '/dasboardadmin', component:DasboardAdmin},
  { path: '/dasboarduser', component:Dasboarduser},
   { path: '/form', component:Form},
    { path: '/form2', component:Form2},
  
  
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;