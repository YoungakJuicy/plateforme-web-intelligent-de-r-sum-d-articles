<template>
  <div class="app-container">
    <div class="forms-wrapper">
      <!-- Formulaire Maison d'Édition -->
      <div class="form-container publisher-form">
        <div class="form-header">
          <div class="header-icon">
            <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor" class="icon">
              <path stroke-linecap="round" stroke-linejoin="round" d="M12 7.5h1.5m-1.5 3h1.5m-7.5 3h7.5m-7.5 3h7.5M5.25 17.25h.75a3.75 3.75 0 0 0 1.125-7.5H5.25v7.5ZM21.75 12A9.75 9.75 0 1 1 12 2.25 9.75 9.75 0 0 1 21.75 12Z" />
            </svg>
          </div>
          <h2>Enregistrement Maison d'Édition</h2>
          <p>Créez votre profil éditorial</p>
        </div>

        <form @submit.prevent="submitPublisher" class="form">
          <div class="form-grid">
            <div class="input-group">
              <label for="pub-nom">Nom de l'entreprise</label>
              <input 
                type="text" 
                id="pub-nom" 
                v-model="publisherForm.nom" 
                placeholder="Ex: Foot Mercato"
                required
              />
            </div>

            <div class="input-group">
              <label for="pub-prenom">Prénom du responsable</label>
              <input 
                type="text" 
                id="pub-prenom" 
                v-model="publisherForm.prenom" 
                placeholder="Marie"
                required
              />
            </div>
          </div>

          <div class="input-group">
            <label for="pub-telephone">Téléphone</label>
            <input 
              type="tel" 
              id="pub-telephone" 
              v-model="publisherForm.telephone" 
              placeholder="+237 658 20 56 35"
              required
            />
          </div>



            <div class="input-group">
            <label for="pub-telephone">ville</label>
            <input 
              type="text" 
              id="text" 
              v-model="publisherForm.text" 
              placeholder="entrer votre ville "
              required
            />
          </div>

          <div class="input-group">
            <label for="pub-logo">Logo de l'entreprise</label>
            <div class="file-upload-wrapper">
              <input 
                type="file" 
                id="pub-logo" 
                @change="handleLogoUpload" 
                accept="image/*"
                class="file-input"
              />
              <label for="pub-logo" class="file-upload-label">
                <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor" class="upload-icon">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5m-13.5-9L12 3m0 0 4.5 4.5M12 3v13.5" />
                </svg>
                {{ publisherForm.logoName || 'Choisir un fichier' }}
              </label>
            </div>
          </div>

          <div class="input-group">
            <label for="pub-type">Catégorie éditoriale</label>
            <select id="pub-type" v-model="publisherForm.type" required>
              <option value="" disabled>Sélectionnez une catégorie</option>
              <option value="sante">Santé & Bien-être</option>
              <option value="politique">Politique & Société</option>
              <option value="culture">Culture & Arts</option>
              <option value="sport">Sport & Loisirs</option>
              <option value="technologie">Technologie & Innovation</option>
            </select>
          </div>

          <button type="submit" class="submit-btn publisher-btn">
            <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor" class="btn-icon">
              <path stroke-linecap="round" stroke-linejoin="round" d="M9 12.75 11.25 15 15 9.75M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z" />
            </svg>
            Créer la maison d'édition
          </button>
        </form>
      </div>

      <!-- Formulaire Personnel -->
     
    </div>
  </div>
</template>

<script>
export default {
  name: 'EditionForms',
  data() {
    return {
      publisherForm: {
        nom: '',
        prenom: '',
        telephone: '',
        logo: null,
        logoName: '',
        type: ''
      },
      staffForm: {
        nom: '',
        prenom: '',
        telephone: '',
        publisher: ''
      }
    }
  },
  methods: {
    handleLogoUpload(event) {
      const file = event.target.files[0];
      if (file) {
        this.publisherForm.logo = file;
        this.publisherForm.logoName = file.name;
      }
    },
    submitPublisher() {
      console.log('Formulaire maison d\'édition soumis:', this.publisherForm);
      alert('Maison d\'édition créée avec succès !');
      // Réinitialiser le formulaire
      this.publisherForm = {
        nom: '',
        prenom: '',
        telephone: '',
        logo: null,
        logoName: '',
        type: ''
      };
    },
    submitStaff() {
      console.log('Formulaire personnel soumis:', this.staffForm);
      alert('Collaborateur ajouté avec succès !');
      // Réinitialiser le formulaire
      this.staffForm = {
        nom: '',
        prenom: '',
        telephone: '',
        publisher: ''
      };
    }
  }
}


</script>

<style scoped>
* {
  box-sizing: border-box;
}

.app-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 2rem;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}


.form-container {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border-radius: 24px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.1);
  overflow: hidden;
  transition: all 0.3s ease;
  
}

.form-container:hover {
  transform: translateY(-5px);
  box-shadow: 0 30px 80px rgba(0, 0, 0, 0.15);
}

.publisher-form {
  border-top: 4px solid #4f46e5;
}

.staff-form {
  border-top: 4px solid #059669;
}

.form-header {
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  padding: 2.5rem 2rem 2rem;
  text-align: center;
  position: relative;
}

.header-icon {
  width: 64px;
  height: 64px;
  background: linear-gradient(135deg, #4f46e5, #7c3aed);
  border-radius: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 1.5rem;
  box-shadow: 0 8px 32px rgba(79, 70, 229, 0.3);
}

.staff-form .header-icon {
  background: linear-gradient(135deg, #059669, #10b981);
  box-shadow: 0 8px 32px rgba(5, 150, 105, 0.3);
}

.icon {
  width: 32px;
  height: 32px;
  color: white;
}

.form-header h2 {
  font-size: 1.75rem;
  font-weight: 700;
  color: #1e293b;
  margin: 0 0 0.5rem;
  letter-spacing: -0.025em;
}

.form-header p {
  color: #64748b;
  margin: 0;
  font-size: 1rem;
  font-weight: 500;
}

.form {
  padding: 2rem;
}

.form-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.5rem;
  margin-bottom: 1.5rem;
}

.input-group {
  margin-bottom: 1.5rem;
}

.input-group label {
  display: block;
  font-weight: 600;
  color: #374151;
  margin-bottom: 0.75rem;
  font-size: 0.95rem;
  letter-spacing: 0.01em;
}

.input-group input,
.input-group select {
  width: 100%;
  padding: 1rem 1.25rem;
  border: 2px solid #e5e7eb;
  border-radius: 16px;
  font-size: 1rem;
  transition: all 0.2s ease;
  background-color: #fafafa;
}

.input-group input:focus,
.input-group select:focus {
  outline: none;
  border-color: #4f46e5;
  background-color: #fff;
  box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.1);
}

.staff-form .input-group input:focus,
.staff-form .input-group select:focus {
  border-color: #059669;
  box-shadow: 0 0 0 3px rgba(5, 150, 105, 0.1);
}

.file-upload-wrapper {
  position: relative;
}

.file-input {
  position: absolute;
  opacity: 0;
  width: 100%;
  height: 100%;
  cursor: pointer;
}

.file-upload-label {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem 1.25rem;
  border: 2px dashed #d1d5db;
  border-radius: 16px;
  background-color: #fafafa;
  cursor: pointer;
  transition: all 0.2s ease;
  color: #6b7280;
  font-weight: 500;
}

.file-upload-label:hover {
  border-color: #4f46e5;
  background-color: #f8fafc;
}

.upload-icon {
  width: 20px;
  height: 20px;
}

.submit-btn {
  width: 100%;
  padding: 1.25rem 2rem;
  border: none;
  border-radius: 16px;
  font-size: 1.1rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.75rem;
  letter-spacing: 0.025em;
}

.publisher-btn {
  background: linear-gradient(135deg, #4f46e5, #7c3aed);
  color: white;
  box-shadow: 0 8px 32px rgba(79, 70, 229, 0.3);
}

.publisher-btn:hover {
  background: linear-gradient(135deg, #4338ca, #6d28d9);
  transform: translateY(-2px);
  box-shadow: 0 12px 40px rgba(79, 70, 229, 0.4);
}

.staff-btn {
  background: linear-gradient(135deg, #059669, #10b981);
  color: white;
  box-shadow: 0 8px 32px rgba(5, 150, 105, 0.3);
}

.staff-btn:hover {
  background: linear-gradient(135deg, #047857, #059669);
  transform: translateY(-2px);
  box-shadow: 0 12px 40px rgba(5, 150, 105, 0.4);
}

.btn-icon {
  width: 20px;
  height: 20px;
}

/* Responsive */
@media (max-width: 1024px) {
  .forms-wrapper {
    grid-template-columns: 1fr;
    gap: 2rem;
  }
}

@media (max-width: 768px) {
  .app-container {
    padding: 1rem;
  }
  
  .form-grid {
    grid-template-columns: 1fr;
    gap: 1rem;
  }
  
  .form-header {
    padding: 2rem 1.5rem 1.5rem;
  }
  
  .form {
    padding: 1.5rem;
  }
}

@media (max-width: 480px) {
  .form-header h2 {
    font-size: 1.5rem;
  }
  
  .input-group input,
  .input-group select {
    padding: 0.875rem 1rem;
  }
  
  .submit-btn {
    padding: 1rem 1.5rem;
    font-size: 1rem;
  }
}
</style>