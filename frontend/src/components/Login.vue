<template>
  <div class="page-container">
    <div class="container">
      <h2>Connexion</h2>
      <form @submit.prevent="handleLogin">
        <div class="form-group">
          <label for="email">Email</label>
          <input type="email" id="email" v-model="email" placeholder="exemple@email.com" required />
        </div>

        <div class="form-group">
          <label for="password">Mot de passe</label>
          <input 
            :type="showPassword ? 'text' : 'password'" 
            id="password" 
            v-model="password" 
            placeholder="Votre mot de passe" 
            required 
          />
          <div class="checkbox-group">
            <input type="checkbox" id="togglePassword" v-model="showPassword" />
            <label for="togglePassword">Afficher le mot de passe</label>
          </div>
        </div>

        <button type="submit">
          <span>Se connecter</span>
        </button>
      </form>
      <p class="register-link">
        Vous n'avez pas encore de compte ? <a href="/register">Créer un compte</a>
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue"

const email = ref("")
const password = ref("")
const showPassword = ref(false)

const handleLogin = () => {
  alert(`Connexion avec ${email.value}`)
  // Ici tu peux ajouter la logique pour le login avec backend
}
</script>

<style scoped>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

.page-container {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  font-family: 'Arial', sans-serif;
  padding: 20px;
}

.container {
  background: rgba(255, 255, 255, 0.95);
  padding: 40px;
  border-radius: 30px;
  backdrop-filter: blur(20px);
  max-width: 400px;
  width: 100%;
  margin: 20px;
  box-shadow: 0 8px 25px rgba(0,0,0,0.2);
}

h2 {
  font-size: 2rem;
  font-weight: 600;
  color: #2d3748;
  text-align: center;
  margin-bottom: 30px;
  text-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.form-group {
  margin-bottom: 25px;
}

label {
  display: block;
  margin-bottom: 8px;
  font-weight: 600;
  color: #4a5568;
  font-size: 1rem;
}

input[type="email"],
input[type="password"],
input[type="text"] {
  width: 100%;
  padding: 12px;
  border: none;
  border-radius: 25px;
  font-size: 1rem;
  background: rgba(255, 255, 255, 0.8);
  color: #2d3748;
  transition: all 0.3s ease;
}

input[type="email"]:focus,
input[type="password"]:focus,
input[type="text"]:focus {
  outline: none;
  background: rgba(255, 255, 255, 1);
  box-shadow: 0 5px 15px rgba(0,0,0,0.2);
}

.checkbox-group {
  display: flex;
  align-items: center;
  margin-top: 15px;
  color: #718096;
}

.checkbox-group input {
  margin-right: 10px;
  cursor: pointer;
}

.checkbox-group label {
  margin-bottom: 0;
  font-weight: 500;
  cursor: pointer;
  font-size: 0.9rem;
}

button {
  width: 100%;
  background: linear-gradient(45deg, #ff6b9d, #00d4aa);
  border: none;
  color: white;
  padding: 15px;
  border-radius: 50px;
  font-size: 1.1rem;
  font-weight: bold;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  transition: all 0.3s ease;
  box-shadow: 0 8px 25px rgba(255, 107, 157, 0.4);
}

button:hover {
  transform: translateY(-3px);
  box-shadow: 0 12px 35px rgba(255, 107, 157, 0.6);
}

.register-link {
  text-align: center;
  margin-top: 25px;
  color: #718096;
  font-size: 0.9rem;
}

.register-link a {
  color: #00d4aa;
  text-decoration: none;
  font-weight: 600;
  transition: all 0.3s ease;
}

.register-link a:hover {
  color: #ff6b9d;
  text-decoration: underline;
}

@media (max-width: 768px) {
  .container {
    margin: 10px;
    padding: 20px;
  }
  h2 {
    font-size: 1.5rem;
  }
  button {
    padding: 12px;
    font-size: 1rem;
  }
}
</style>
