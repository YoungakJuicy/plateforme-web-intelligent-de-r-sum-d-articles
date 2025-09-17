<template>
  <div class="articles-admin">
    <!-- Message de succès -->
    <transition name="fade">
      <div v-if="successMessage" class="alert-success">
        <i class="fas fa-check-circle"></i>
        {{ successMessage }}
      </div>
    </transition>

    <!-- Header avec boutons -->
    <div class="header">
      <h1>Gestion des Articles</h1>
      <div class="header-actions">
        <button class="btn-add" @click="showForm = true">
          <i class="fas fa-plus"></i>
          Ajouter un article
        </button>
        <button class="btn-back" @click="retour">
          <i class="fas fa-arrow-left"></i>
          Retour
        </button>
      </div>
    </div>

    <!-- Formulaire Modal -->
    <transition name="modal">
      <div v-if="showForm" class="modal-overlay" @click.self="showForm = false">
        <div class="modal-container">
          <div class="modal-header">
            <h2 class="modal-title">
              <i class="fas fa-newspaper"></i>
              Ajouter un nouvel article
            </h2>
            <button class="modal-close" @click="showForm = false">
              <i class="fas fa-times"></i>
            </button>
          </div>
          
          <form @submit.prevent="ajouterArticle" class="modal-form">
            <div class="form-group">
              <label>
                <i class="fas fa-heading"></i>
                Titre
              </label>
              <input v-model="newArticle.titre" type="text" required placeholder="Entrez le titre de l'article">
            </div>
            
            <div class="form-group">
              <label>
                <i class="fas fa-tags"></i>
                Catégorie
              </label>
              <select v-model="newArticle.categorie" required>
                <option value="">Sélectionnez une catégorie</option>
                <option value="Technologie">Technologie</option>
                <option value="Santé">Santé</option>
                <option value="Sport">Sport</option>
                <option value="Économie">Économie</option>
                <option value="Culture">Culture</option>
                <option value="Politique">Politique</option>
              </select>
            </div>
            
            <div class="form-group">
              <label>
                <i class="fas fa-file-pdf"></i>
                Fichier PDF
              </label>
              <div class="file-upload">
                <input type="file" accept="application/pdf" @change="handlePdfUpload" id="pdf-upload">
                <label for="pdf-upload" class="file-label">
                  <i class="fas fa-cloud-upload-alt"></i>
                  Choisir un fichier PDF
                </label>
                <span v-if="newArticle.pdfName" class="file-name">{{ newArticle.pdfName }}</span>
              </div>
            </div>
            
            <div class="form-group">
              <label>
                <i class="fas fa-image"></i>
                Image de couverture
              </label>
              <div class="file-upload">
                <input type="file" accept="image/*" @change="handleImageUpload" id="image-upload">
                <label for="image-upload" class="file-label">
                  <i class="fas fa-camera"></i>
                  Choisir une image
                </label>
                <span v-if="newArticle.imageName" class="file-name">{{ newArticle.imageName }}</span>
              </div>
            </div>
            
            <div class="form-actions">
              <button type="submit" class="btn-submit">
                <i class="fas fa-save"></i>
                Enregistrer
              </button>
              <button type="button" class="btn-cancel" @click="showForm = false">
                <i class="fas fa-times"></i>
                Annuler
              </button>
            </div>
          </form>
        </div>
      </div>
    </transition>

    <!-- Tableau des articles -->
    <div class="table-container">
      <div class="table-header">
        <h3>
          <i class="fas fa-list"></i>
          Liste des Articles ({{ articles.length }})
        </h3>
      </div>
      
      <div class="table-wrapper">
        <table class="articles-table">
          <thead>
            <tr>
              <th><i class="fas fa-heading"></i> Titre</th>
              <th><i class="fas fa-tags"></i> Catégorie</th>
              <th><i class="fas fa-file-pdf"></i> PDF</th>
              <th><i class="fas fa-image"></i> Image</th>
              <th><i class="fas fa-calendar"></i> Date</th>
              <th><i class="fas fa-cogs"></i> Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="article in articles" :key="article.id" class="table-row">
              <td>
                <div class="title-cell">
                  <i class="fas fa-newspaper"></i>
                  {{ article.titre }}
                </div>
              </td>
              <td>
                <span class="category-badge" :class="getCategoryClass(article.categorie)">
                  {{ article.categorie }}
                </span>
              </td>
              <td>
                <a :href="article.pdf" target="_blank" class="pdf-link">
                  <i class="fas fa-file-pdf"></i>
                  Voir PDF
                </a>
              </td>
              <td>
                <div class="image-container">
                  <img :src="article.image" :alt="article.titre" class="table-image">
                </div>
              </td>
              <td>
                <div class="date-cell">
                  <i class="fas fa-clock"></i>
                  {{ formatDate(article.date) }}
                </div>
              </td>
              <td>
                <div class="actions-cell">
                  <button class="btn-action btn-details" title="Voir les détails">
                    <i class="fas fa-eye"></i>
                  </button>
                  <button class="btn-action btn-edit" title="Modifier">
                    <i class="fas fa-edit"></i>
                  </button>
                  <button class="btn-action btn-delete" title="Supprimer">
                    <i class="fas fa-trash"></i>
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue"

const showForm = ref(false)
const successMessage = ref("")

const articles = ref([
  { id: 1, titre: "L'Intelligence Artificielle en 2025", categorie: "Technologie", pdf: "/pdfs/article1.pdf", image: "https://via.placeholder.com/100x100/667eea/ffffff?text=AI", date: "2025-08-13" },
  { id: 2, titre: "Nouvelles Découvertes Médicales", categorie: "Santé", pdf: "/pdfs/article2.pdf", image: "https://via.placeholder.com/100x100/10b981/ffffff?text=MED", date: "2025-08-10" },
  { id: 3, titre: "Championnat Mondial de Football", categorie: "Sport", pdf: "/pdfs/article3.pdf", image: "https://via.placeholder.com/100x100/f59e0b/ffffff?text=SPORT", date: "2025-08-05" },
  { id: 4, titre: "Économie Numérique en France", categorie: "Économie", pdf: "/pdfs/article4.pdf", image: "https://via.placeholder.com/100x100/8b5cf6/ffffff?text=ECO", date: "2025-08-01" },
])

const newArticle = ref({
  titre: "",
  categorie: "",
  pdf: "",
  image: "",
  pdfName: "",
  imageName: "",
  date: new Date().toISOString().split("T")[0]
})

const handlePdfUpload = (event) => {
  const file = event.target.files[0]
  if (file) {
    newArticle.value.pdf = URL.createObjectURL(file)
    newArticle.value.pdfName = file.name
  }
}

const handleImageUpload = (event) => {
  const file = event.target.files[0]
  if (file) {
    newArticle.value.image = URL.createObjectURL(file)
    newArticle.value.imageName = file.name
  }
}

const ajouterArticle = () => {
  const id = articles.value.length + 1
  articles.value.push({ 
    id, 
    ...newArticle.value,
    image: newArticle.value.image || `https://via.placeholder.com/100x100/667eea/ffffff?text=NEW`
  })
  
  newArticle.value = { 
    titre: "", 
    categorie: "", 
    pdf: "", 
    image: "", 
    pdfName: "", 
    imageName: "", 
    date: new Date().toISOString().split("T")[0] 
  }
  
  showForm.value = false
  successMessage.value = "Article ajouté avec succès !"
  setTimeout(() => successMessage.value = "", 4000)
}

const retour = () => {
  window.history.back()
}

const getCategoryClass = (category) => {
  const classes = {
    'Technologie': 'tech',
    'Santé': 'health',
    'Sport': 'sport',
    'Économie': 'economy',
    'Culture': 'culture',
    'Politique': 'politics'
  }
  return classes[category] || 'default'
}

const formatDate = (dateString) => {
  const options = { year: 'numeric', month: 'short', day: 'numeric' }
  return new Date(dateString).toLocaleDateString('fr-FR', options)
}
</script>

<style scoped>
/* Container principal */
.articles-admin {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 2rem;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

/* Animations */
.fade-enter-active, .fade-leave-active { 
  transition: all 0.5s ease; 
}
.fade-enter-from, .fade-leave-to { 
  opacity: 0; 
  transform: translateY(-20px); 
}

.modal-enter-active, .modal-leave-active { 
  transition: all 0.3s ease; 
}
.modal-enter-from, .modal-leave-to { 
  opacity: 0; 
  transform: scale(0.9); 
}

/* Message succès */
.alert-success {
  background: linear-gradient(135deg, #10b981, #059669);
  color: white;
  padding: 1rem 1.5rem;
  border-radius: 15px;
  margin-bottom: 2rem;
  font-weight: 600;
  box-shadow: 0 10px 30px rgba(16, 185, 129, 0.3);
  text-align: center;
  font-size: 1.1rem;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}

/* Header */
.header {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  padding: 2rem;
  border-radius: 25px;
  margin-bottom: 2rem;
  box-shadow: 0 15px 35px rgba(0,0,0,0.1);
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.header h1 {
  font-size: 2.2rem;
  font-weight: 700;
  color: #2d3748;
  text-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.header-actions {
  display: flex;
  gap: 1rem;
}

.btn-add, .btn-back {
  padding: 0.8rem 1.5rem;
  border-radius: 25px;
  font-weight: 600;
  font-size: 1rem;
  cursor: pointer;
  border: none;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  box-shadow: 0 8px 25px rgba(0,0,0,0.15);
}

.btn-add {
  background: linear-gradient(135deg, #ff6b9d, #ff8a95);
  color: white;
}

.btn-add:hover {
  background: linear-gradient(135deg, #ff5085, #ff7085);
  transform: translateY(-3px);
  box-shadow: 0 12px 35px rgba(255, 107, 157, 0.4);
}

.btn-back {
  background: linear-gradient(135deg, #a0aec0, #718096);
  color: white;
}

.btn-back:hover {
  background: linear-gradient(135deg, #718096, #4a5568);
  transform: translateY(-3px);
}

/* Modal */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.7);
  backdrop-filter: blur(5px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal-container {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  padding: 0;
  border-radius: 30px;
  width: 600px;
  max-width: 95%;
  box-shadow: 0 25px 50px rgba(0,0,0,0.25);
  overflow: hidden;
}

.modal-header {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  padding: 1.5rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.modal-title {
  font-size: 1.5rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.modal-close {
  background: rgba(255,255,255,0.2);
  border: none;
  color: white;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  cursor: pointer;
  transition: all 0.3s;
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-close:hover {
  background: rgba(255,255,255,0.3);
  transform: rotate(90deg);
}

.modal-form {
  padding: 2rem;
}

/* Formulaire */
.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 0.5rem;
  font-weight: 600;
  color: #2d3748;
  font-size: 1rem;
}

.form-group input, .form-group select {
  width: 100%;
  padding: 1rem;
  border: 2px solid #e2e8f0;
  border-radius: 15px;
  font-size: 1rem;
  transition: all 0.3s;
  background: rgba(255,255,255,0.8);
}

.form-group input:focus, .form-group select:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 20px rgba(102, 126, 234, 0.2);
  background: white;
}

/* Upload de fichiers */
.file-upload {
  position: relative;
}

.file-upload input[type="file"] {
  display: none;
}

.file-label {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 1rem;
  border: 2px dashed #cbd5e0;
  border-radius: 15px;
  cursor: pointer;
  transition: all 0.3s;
  background: #f7fafc;
  color: #4a5568;
  font-weight: 600;
}

.file-label:hover {
  border-color: #667eea;
  background: rgba(102, 126, 234, 0.05);
  color: #667eea;
}

.file-name {
  display: block;
  margin-top: 0.5rem;
  font-size: 0.9rem;
  color: #10b981;
  font-weight: 600;
}

/* Boutons du formulaire */
.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
  margin-top: 2rem;
}

.btn-submit, .btn-cancel {
  padding: 0.8rem 1.5rem;
  border: none;
  border-radius: 25px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 1rem;
}

.btn-submit {
  background: linear-gradient(135deg, #10b981, #059669);
  color: white;
  box-shadow: 0 8px 25px rgba(16, 185, 129, 0.3);
}

.btn-submit:hover {
  transform: translateY(-3px);
  box-shadow: 0 12px 35px rgba(16, 185, 129, 0.4);
}

.btn-cancel {
  background: linear-gradient(135deg, #ef4444, #dc2626);
  color: white;
  box-shadow: 0 8px 25px rgba(239, 68, 68, 0.3);
}

.btn-cancel:hover {
  transform: translateY(-3px);
  box-shadow: 0 12px 35px rgba(239, 68, 68, 0.4);
}

/* Container du tableau */
.table-container {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border-radius: 25px;
  overflow: hidden;
  box-shadow: 0 15px 35px rgba(0,0,0,0.1);
}

.table-header {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  padding: 1.5rem 2rem;
}

.table-header h3 {
  font-size: 1.3rem;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.table-wrapper {
  overflow-x: auto;
}

/* Tableau */
.articles-table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  min-width: 800px;
}

.articles-table th {
  background: linear-gradient(135deg, #4c51bf, #667eea);
  color: white;
  padding: 1.2rem 1rem;
  font-weight: 600;
  text-align: left;
  border-bottom: none;
}

.articles-table th i {
  margin-right: 0.5rem;
}

.table-row {
  background: white;
  transition: all 0.3s ease;
  border-bottom: 1px solid #e2e8f0;
}

.table-row:hover {
  background: linear-gradient(135deg, #f0f4ff, #e0edff);
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(102, 126, 234, 0.1);
}

.articles-table td {
  padding: 1.2rem 1rem;
  vertical-align: middle;
}

/* Cellules spéciales */
.title-cell {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-weight: 600;
  color: #2d3748;
}

.title-cell i {
  color: #667eea;
}

.category-badge {
  padding: 0.3rem 0.8rem;
  border-radius: 20px;
  font-size: 0.85rem;
  font-weight: 600;
  text-align: center;
  display: inline-block;
}

.category-badge.tech { background: linear-gradient(135deg, #667eea, #764ba2); color: white; }
.category-badge.health { background: linear-gradient(135deg, #10b981, #059669); color: white; }
.category-badge.sport { background: linear-gradient(135deg, #f59e0b, #d97706); color: white; }
.category-badge.economy { background: linear-gradient(135deg, #8b5cf6, #7c3aed); color: white; }
.category-badge.culture { background: linear-gradient(135deg, #ec4899, #be185d); color: white; }
.category-badge.politics { background: linear-gradient(135deg, #6b7280, #4b5563); color: white; }
.category-badge.default { background: linear-gradient(135deg, #a0aec0, #718096); color: white; }

.pdf-link {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #ef4444;
  text-decoration: none;
  font-weight: 600;
  padding: 0.5rem 1rem;
  border-radius: 10px;
  transition: all 0.3s;
}

.pdf-link:hover {
  background: rgba(239, 68, 68, 0.1);
  transform: scale(1.05);
}

.image-container {
  display: flex;
  justify-content: center;
}

.table-image {
  width: 60px;
  height: 60px;
  border-radius: 15px;
  object-fit: cover;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  transition: transform 0.3s;
}

.table-image:hover {
  transform: scale(1.1);
}

.date-cell {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #4a5568;
  font-weight: 500;
}

.date-cell i {
  color: #a0aec0;
}

/* Actions */
.actions-cell {
  display: flex;
  gap: 0.5rem;
  justify-content: center;
}

.btn-action {
  width: 40px;
  height: 40px;
  border: none;
  border-radius: 50%;
  cursor: pointer;
  transition: all 0.3s;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.9rem;
}

.btn-details {
  background: linear-gradient(135deg, #3b82f6, #1d4ed8);
  color: white;
  box-shadow: 0 4px 15px rgba(59, 130, 246, 0.3);
}

.btn-details:hover {
  transform: scale(1.1);
  box-shadow: 0 6px 20px rgba(59, 130, 246, 0.4);
}

.btn-edit {
  background: linear-gradient(135deg, #f59e0b, #d97706);
  color: white;
  box-shadow: 0 4px 15px rgba(245, 158, 11, 0.3);
}

.btn-edit:hover {
  transform: scale(1.1);
  box-shadow: 0 6px 20px rgba(245, 158, 11, 0.4);
}

.btn-delete {
  background: linear-gradient(135deg, #ef4444, #dc2626);
  color: white;
  box-shadow: 0 4px 15px rgba(239, 68, 68, 0.3);
}

.btn-delete:hover {
  transform: scale(1.1);
  box-shadow: 0 6px 20px rgba(239, 68, 68, 0.4);
}

/* Responsive */
@media (max-width: 768px) {
  .articles-admin {
    padding: 1rem;
  }

  .header {
    flex-direction: column;
    gap: 1rem;
    text-align: center;
  }

  .header-actions {
    width: 100%;
    justify-content: center;
  }

  .modal-container {
    width: 95%;
    margin: 1rem;
  }

  .modal-form {
    padding: 1rem;
  }

  .table-wrapper {
    border-radius: 15px;
  }

  .articles-table {
    font-size: 0.9rem;
  }

  .articles-table th,
  .articles-table td {
    padding: 0.8rem 0.5rem;
  }

  .actions-cell {
    flex-direction: column;
    gap: 0.3rem;
  }

  .btn-action {
    width: 35px;
    height: 35px;
    font-size: 0.8rem;
  }
}

@media (max-width: 480px) {
  .header h1 {
    font-size: 1.8rem;
  }

  .header-actions {
    flex-direction: column;
    width: 100%;
  }

  .btn-add, .btn-back {
    width: 100%;
    justify-content: center;
  }
}
</style>