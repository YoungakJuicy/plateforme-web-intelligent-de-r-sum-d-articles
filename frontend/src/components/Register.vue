<template>
  <div class="page-container">
    <div class="container">
      <h2>Créer un compte</h2>
      <form @submit.prevent="handleRegister">
        <div class="form-group">
          <label for="name">Nom</label>
          <input type="text" id="name" v-model="nom" placeholder="Votre nom" required />
          
          <label for="prenom">Prénom</label>
          <input type="text" id="prenom" v-model="prenom" placeholder="Votre prénom" required />
        </div>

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
            placeholder="Minimum 6 caractères" 
            required 
            @input="validatePassword"
          />
          <div class="error-message" v-if="passwordError">
            Le mot de passe doit contenir au moins 6 caractères
          </div>
        </div>

        <div class="form-group">
          <label for="password_confirmation">Confirmer le mot de passe</label>
          <input 
            :type="showPassword ? 'text' : 'password'" 
            id="password_confirmation" 
            v-model="passwordConfirmation" 
            placeholder="Minimum 6 caractères" 
            required 
            @input="checkPasswordMatch"
          />
          <div class="password-match" :class="{ valid: passwordsMatch }" v-if="passwordConfirmation">
            {{ passwordsMatch ? 'Les mots de passe correspondent ✓' : 'Les mots de passe ne correspondent pas' }}
          </div>
        </div>

        <div class="checkbox-group">
          <input type="checkbox" id="togglePassword" v-model="showPassword" />
          <label for="togglePassword">Afficher le mot de passe</label>
        </div>

        <button type="submit">
          <span>S'inscrire</span>
          <i class="fas fa-user-plus"></i>
        </button>
      </form>
      <p class="login-link">
        Déjà un compte ? <a href="/login">Se connecter</a>
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const nom = ref('')
const prenom = ref('')
const email = ref('')
const password = ref('')
const passwordConfirmation = ref('')
const showPassword = ref(false)

const passwordError = ref(false)
const passwordsMatch = ref(false)

const validatePassword = () => {
  passwordError.value = password.value.length > 0 && password.value.length < 6
  checkPasswordMatch()
}

const checkPasswordMatch = () => {
  passwordsMatch.value = password.value === passwordConfirmation.value && passwordConfirmation.value.length >= 6
}

const handleRegister = () => {
  validatePassword()
  checkPasswordMatch()

  if (passwordError.value || !passwordsMatch.value) {
    alert('Veuillez corriger les erreurs avant de vous inscrire.')
    return
  }

  alert(`Compte créé pour ${prenom.value} ${nom.value} avec l'email ${email.value}`)
  // Ici tu peux envoyer les données au backend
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

input[type="text"],
input[type="email"],
input[type="password"] {
  width: 100%;
  padding: 12px;
  border: none;
  border-radius: 25px;
  font-size: 1rem;
  background: rgba(255, 255, 255, 0.8);
  color: #2d3748;
  transition: all 0.3s ease;
}

input:focus {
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

input[type="checkbox"] {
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

.password-match {
  font-size: 0.85rem;
  margin-top: 8px;
  color: #ff6b9d;
}

.password-match.valid {
  color: #00d4aa;
}

.error-message {
  font-size: 0.85rem;
  margin-top: 8px;
  color: #ff6b9d;
}

.login-link {
  text-align: center;
  margin-top: 25px;
  color: #718096;
  font-size: 0.9rem;
}

.login-link a {
  color: #00d4aa;
  text-decoration: none;
  font-weight: 600;
  transition: all 0.3s ease;
}

.login-link a:hover {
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


