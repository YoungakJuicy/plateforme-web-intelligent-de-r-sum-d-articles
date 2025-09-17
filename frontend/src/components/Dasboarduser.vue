<template>
  <div id="app">
    <div class="dashboard-container">
      <!-- Sidebar -->
      <div class="sidebar">
        <div class="logo-section">
          <div class="logo">
            <i class="fas fa-newspaper"></i>
            <h2>JournalHub</h2>
          </div>
        </div>
        
        <nav class="nav-menu">
          <div class="nav-item" :class="{ active: activeTab === 'buy' }" @click="activeTab = 'buy'">
            <i class="fas fa-shopping-cart"></i>
            <span>Acheter un journal</span>
          </div>
          
          <div class="nav-item" :class="{ active: activeTab === 'subscribe' }" @click="activeTab = 'subscribe'">
            <i class="fas fa-crown"></i>
            <span>S'abonner</span>
          </div>
          
          <div class="nav-item" :class="{ active: activeTab === 'articles' }" @click="activeTab = 'articles'">
            <i class="fas fa-list"></i>
            <span>Consulter articles</span>
          </div>
          
          <div class="nav-item" :class="{ active: activeTab === 'evaluate' }" @click="activeTab = 'evaluate'">
            <i class="fas fa-star"></i>
            <span>Évaluer résumés</span>
          </div>
        </nav>
        
        <div class="user-profile">
          <div class="avatar">
            <i class="fas fa-user"></i>
          </div>
          <div class="user-info">
            <p class="username">{{ user.name }}</p>
            <p class="user-status">{{ user.status }}</p>
          </div>
        </div>
      </div>
      
      <!-- Main Content -->
      <div class="main-content">
        <!-- Buy Journal Page -->
        <div v-if="activeTab === 'buy'" class="page buy-page">
          <div class="page-header">
            <h1>Acheter un journal</h1>
            <p>Découvrez et achetez vos journaux préférés</p>
          </div>
          
          <div class="journals-grid">
            <div v-for="journal in journals" :key="journal.id" class="journal-card" @click="buyJournal(journal)">
              <div class="journal-image">
                <img :src="journal.image" :alt="journal.name">
              </div>
              <div class="journal-info">
                <h3>{{ journal.name }}</h3>
                <p class="journal-description">{{ journal.description }}</p>
                <div class="journal-price">{{ journal.price }}€</div>
                <button class="buy-btn">
                  <i class="fas fa-shopping-cart"></i>
                  Acheter maintenant
                </button>
              </div>
            </div>
          </div>
        </div>
        
        <!-- Subscribe Page -->
        <div v-if="activeTab === 'subscribe'" class="page subscribe-page">
          <div class="page-header">
            <h1>Abonnements</h1>
            <p>Choisissez votre formule d'abonnement</p>
          </div>
          
          <div class="subscription-plans">
            <div v-for="plan in subscriptionPlans" :key="plan.id" class="plan-card" :class="{ featured: plan.featured }">
              <div v-if="plan.featured" class="featured-badge">Populaire</div>
              <div class="plan-header">
                <h3>{{ plan.name }}</h3>
                <div class="plan-price">
                  <span class="price">{{ plan.price }}€</span>
                  <span class="period">/{{ plan.period }}</span>
                </div>
              </div>
              <ul class="plan-features">
                <li v-for="feature in plan.features" :key="feature">
                  <i class="fas fa-check"></i>
                  {{ feature }}
                </li>
              </ul>
              <button class="subscribe-btn" :class="{ featured: plan.featured }" @click="subscribe(plan)">
                S'abonner
              </button>
            </div>
          </div>
        </div>
        
        <!-- Articles Page -->
        <div v-if="activeTab === 'articles'" class="page articles-page">
          <div class="page-header">
            <h1>Articles par catégorie</h1>
            <p>Explorez les derniers articles</p>
          </div>
          
          <div class="categories-filter">
            <button 
              v-for="category in categories" 
              :key="category" 
              :class="{ active: selectedCategory === category }"
              @click="selectedCategory = category"
              class="category-btn"
            >
              {{ category }}
            </button>
          </div>
          
          <div class="articles-grid">
            <div v-for="article in filteredArticles" :key="article.id" class="article-card">
              <div class="article-image">
                <img :src="article.image" :alt="article.title">
                <div class="article-category">{{ article.category }}</div>
              </div>
              <div class="article-content">
                <h3>{{ article.title }}</h3>
                <p class="article-excerpt">{{ article.excerpt }}</p>
                <div class="article-meta">
                  <span class="article-date">{{ formatDate(article.date) }}</span>
                  <span class="article-author">par {{ article.author }}</span>
                </div>
                <button class="read-btn">Lire l'article</button>
              </div>
            </div>
          </div>
        </div>
        
        <!-- Evaluate Page -->
        <div v-if="activeTab === 'evaluate'" class="page evaluate-page">
          <div class="page-header">
            <h1>Évaluation des résumés</h1>
            <p>Aidez-nous à améliorer la qualité de nos résumés</p>
          </div>
          
          <div class="evaluation-container">
            <div v-for="summary in summaries" :key="summary.id" class="summary-card">
              <div class="summary-header">
                <h3>{{ summary.title }}</h3>
                <span class="summary-source">{{ summary.source }}</span>
              </div>
              
              <div class="summary-content">
                <p>{{ summary.content }}</p>
              </div>
              
              <div class="evaluation-section">
                <h4>Évaluez ce résumé :</h4>
                <div class="rating-criteria">
                  <div class="criteria-item">
                    <label>Précision :</label>
                    <div class="stars">
                      <i v-for="i in 5" :key="i" 
                         :class="['fas fa-star', { active: summary.ratings.accuracy >= i }]"
                         @click="rateSummary(summary, 'accuracy', i)"></i>
                    </div>
                  </div>
                  
                  <div class="criteria-item">
                    <label>Clarté :</label>
                    <div class="stars">
                      <i v-for="i in 5" :key="i" 
                         :class="['fas fa-star', { active: summary.ratings.clarity >= i }]"
                         @click="rateSummary(summary, 'clarity', i)"></i>
                    </div>
                  </div>
                  
                  <div class="criteria-item">
                    <label>Complétude :</label>
                    <div class="stars">
                      <i v-for="i in 5" :key="i" 
                         :class="['fas fa-star', { active: summary.ratings.completeness >= i }]"
                         @click="rateSummary(summary, 'completeness', i)"></i>
                    </div>
                  </div>
                </div>
                
                <button class="submit-rating-btn" @click="submitRating(summary)">
                  Soumettre l'évaluation
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'

export default {
  name: 'JournalDashboard',
  setup() {
    const activeTab = ref('buy')
    const selectedCategory = ref('Toutes')
    
    const user = ref({
      name: 'Jean Dupont',
      status: 'Abonné Premium'
    })
    
    const journals = ref([
      {
        id: 1,
        name: 'Le Monde',
        description: 'Journal d\'actualité française et internationale',
        price: 2.50,
        image: 'https://via.placeholder.com/200x250/4F46E5/ffffff?text=Le+Monde'
      },
      {
        id: 2,
        name: 'Le Figaro',
        description: 'Quotidien français d\'information',
        price: 2.20,
        image: 'https://via.placeholder.com/200x250/DC2626/ffffff?text=Le+Figaro'
      },
      {
        id: 3,
        name: 'Libération',
        description: 'Journal français d\'actualité générale',
        price: 2.00,
        image: 'https://via.placeholder.com/200x250/059669/ffffff?text=Libération'
      },
      {
        id: 4,
        name: 'L\'Équipe',
        description: 'Quotidien sportif français',
        price: 1.80,
        image: 'https://via.placeholder.com/200x250/EA580C/ffffff?text=L\'Équipe'
      }
    ])
    
    const subscriptionPlans = ref([
      {
        id: 1,
        name: 'Basique',
        price: 9.99,
        period: 'mois',
        featured: false,
        features: ['Accès à 3 journaux', '50 articles par mois', 'Support email']
      },
      {
        id: 2,
        name: 'Premium',
        price: 19.99,
        period: 'mois',
        featured: true,
        features: ['Accès illimité', 'Tous les journaux', 'Articles premium', 'Support prioritaire', 'Archives complètes']
      },
      {
        id: 3,
        name: 'Pro',
        price: 39.99,
        period: 'mois',
        featured: false,
        features: ['Tout Premium +', 'API access', 'Analyses personnalisées', 'Support 24/7', 'Rapports exportables']
      }
    ])
    
    const categories = ref(['Toutes', 'Politique', 'Économie', 'Sport', 'Culture', 'Tech', 'Santé'])
    
    const articles = ref([
      {
        id: 1,
        title: 'Les dernières nouvelles économiques',
        excerpt: 'Analyse des marchés financiers et des tendances économiques actuelles...',
        category: 'Économie',
        author: 'Marie Martin',
        date: new Date('2024-03-15'),
        image: 'https://via.placeholder.com/300x200/3B82F6/ffffff?text=Économie'
      },
      {
        id: 2,
        title: 'Championnat de football : résultats',
        excerpt: 'Retour sur les matchs de la semaine et classement mis à jour...',
        category: 'Sport',
        author: 'Pierre Dubois',
        date: new Date('2024-03-14'),
        image: 'https://via.placeholder.com/300x200/10B981/ffffff?text=Sport'
      },
      {
        id: 3,
        title: 'Nouvelle découverte technologique',
        excerpt: 'Une innovation qui pourrait révolutionner le secteur de la tech...',
        category: 'Tech',
        author: 'Sophie Laurent',
        date: new Date('2024-03-13'),
        image: 'https://via.placeholder.com/300x200/8B5CF6/ffffff?text=Tech'
      }
    ])
    
    const summaries = ref([
      {
        id: 1,
        title: 'Résumé : Élections municipales 2024',
        source: 'Le Monde',
        content: 'Les élections municipales de 2024 montrent une tendance vers les candidats indépendants avec une participation en hausse de 5% par rapport aux précédentes élections...',
        ratings: {
          accuracy: 0,
          clarity: 0,
          completeness: 0
        }
      },
      {
        id: 2,
        title: 'Résumé : Crise énergétique européenne',
        source: 'Le Figaro',
        content: 'L\'Europe fait face à une crise énergétique sans précédent. Les prix de l\'énergie ont augmenté de 40% cette année, poussant les gouvernements à chercher des alternatives...',
        ratings: {
          accuracy: 0,
          clarity: 0,
          completeness: 0
        }
      }
    ])
    
    const filteredArticles = computed(() => {
      if (selectedCategory.value === 'Toutes') {
        return articles.value
      }
      return articles.value.filter(article => article.category === selectedCategory.value)
    })
    
    const buyJournal = (journal) => {
      alert(`Achat de "${journal.name}" pour ${journal.price}€`)
    }
    
    const subscribe = (plan) => {
      alert(`Abonnement "${plan.name}" pour ${plan.price}€/${plan.period}`)
    }
    
    const rateSummary = (summary, criteria, rating) => {
      summary.ratings[criteria] = rating
    }
    
    const submitRating = (summary) => {
      alert('Évaluation soumise avec succès!')
    }
    
    const formatDate = (date) => {
      return new Intl.DateTimeFormat('fr-FR', { 
        year: 'numeric', 
        month: 'long', 
        day: 'numeric' 
      }).format(date)
    }
    
    return {
      activeTab,
      selectedCategory,
      user,
      journals,
      subscriptionPlans,
      categories,
      articles,
      summaries,
      filteredArticles,
      buyJournal,
      subscribe,
      rateSummary,
      submitRating,
      formatDate
    }
  }
}
</script>

<style scoped>
@import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css');

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

.dashboard-container {
  display: flex;
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

/* Sidebar Styles */
.sidebar {
  width: 280px;
  background: linear-gradient(180deg, #1e1b4b 0%, #312e81 100%);
  color: white;
  display: flex;
  flex-direction: column;
  box-shadow: 4px 0 20px rgba(0, 0, 0, 0.1);
}

.logo-section {
  padding: 2rem;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.logo {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.logo i {
  font-size: 2rem;
  color: #fbbf24;
}

.logo h2 {
  font-size: 1.5rem;
  font-weight: 700;
  background: linear-gradient(45deg, #fbbf24, #f59e0b);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.nav-menu {
  flex: 1;
  padding: 2rem 1rem;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem 1.5rem;
  margin: 0.5rem 0;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
}

.nav-item::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(45deg, #3b82f6, #1d4ed8);
  transition: left 0.3s ease;
  z-index: 1;
}

.nav-item:hover::before,
.nav-item.active::before {
  left: 0;
}

.nav-item i,
.nav-item span {
  position: relative;
  z-index: 2;
}

.nav-item:hover {
  transform: translateX(5px);
}

.nav-item.active {
  background: linear-gradient(45deg, #3b82f6, #1d4ed8);
  box-shadow: 0 4px 15px rgba(59, 130, 246, 0.3);
}

.nav-item i {
  font-size: 1.2rem;
  width: 20px;
}

.user-profile {
  padding: 2rem;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  display: flex;
  align-items: center;
  gap: 1rem;
}

.avatar {
  width: 50px;
  height: 50px;
  background: linear-gradient(45deg, #f59e0b, #fbbf24);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
}

.user-info {
  flex: 1;
}

.username {
  font-weight: 600;
  margin-bottom: 0.25rem;
}

.user-status {
  font-size: 0.875rem;
  color: #a1a1aa;
}

/* Main Content Styles */
.main-content {
  flex: 1;
  padding: 2rem;
  overflow-y: auto;
}

.page {
  animation: fadeIn 0.5s ease-in-out;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.page-header {
  margin-bottom: 3rem;
  text-align: center;
}

.page-header h1 {
  font-size: 3rem;
  font-weight: 700;
  background: linear-gradient(45deg, #1e1b4b, #312e81);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  margin-bottom: 1rem;
}

.page-header p {
  font-size: 1.25rem;
  color: #64748b;
}

/* Buy Journal Page */
.journals-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
}

.journal-card {
  background: white;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
  transition: all 0.3s ease;
  cursor: pointer;
}

.journal-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.15);
}

.journal-image img {
  width: 100%;
  height: 200px;
  object-fit: cover;
}

.journal-info {
  padding: 2rem;
}

.journal-info h3 {
  font-size: 1.5rem;
  font-weight: 700;
  margin-bottom: 1rem;
  color: #1e1b4b;
}

.journal-description {
  color: #64748b;
  margin-bottom: 1.5rem;
  line-height: 1.6;
}

.journal-price {
  font-size: 2rem;
  font-weight: 700;
  color: #059669;
  margin-bottom: 1.5rem;
}

.buy-btn {
  width: 100%;
  padding: 1rem;
  background: linear-gradient(45deg, #3b82f6, #1d4ed8);
  color: white;
  border: none;
  border-radius: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.buy-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(59, 130, 246, 0.3);
}

/* Subscribe Page */
.subscription-plans {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: 2rem;
}

.plan-card {
  background: white;
  border-radius: 20px;
  padding: 2rem;
  text-align: center;
  position: relative;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
  transition: all 0.3s ease;
}

.plan-card.featured {
  transform: scale(1.05);
  border: 3px solid #fbbf24;
}

.featured-badge {
  position: absolute;
  top: -15px;
  left: 50%;
  transform: translateX(-50%);
  background: linear-gradient(45deg, #fbbf24, #f59e0b);
  color: white;
  padding: 0.5rem 2rem;
  border-radius: 25px;
  font-weight: 600;
  font-size: 0.875rem;
}

.plan-header h3 {
  font-size: 1.5rem;
  font-weight: 700;
  margin-bottom: 1rem;
  color: #1e1b4b;
}

.plan-price {
  margin-bottom: 2rem;
}

.plan-price .price {
  font-size: 3rem;
  font-weight: 700;
  color: #059669;
}

.plan-price .period {
  font-size: 1rem;
  color: #64748b;
}

.plan-features {
  list-style: none;
  text-align: left;
  margin-bottom: 2rem;
}

.plan-features li {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.75rem 0;
  color: #374151;
}

.plan-features i {
  color: #059669;
}

.subscribe-btn {
  width: 100%;
  padding: 1rem;
  background: linear-gradient(45deg, #6b7280, #374151);
  color: white;
  border: none;
  border-radius: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.subscribe-btn.featured {
  background: linear-gradient(45deg, #fbbf24, #f59e0b);
}

.subscribe-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
}

/* Articles Page */
.categories-filter {
  display: flex;
  gap: 1rem;
  margin-bottom: 3rem;
  flex-wrap: wrap;
  justify-content: center;
}

.category-btn {
  padding: 0.75rem 1.5rem;
  background: white;
  border: 2px solid #e5e7eb;
  border-radius: 25px;
  cursor: pointer;
  transition: all 0.3s ease;
  font-weight: 500;
}

.category-btn.active,
.category-btn:hover {
  background: linear-gradient(45deg, #3b82f6, #1d4ed8);
  color: white;
  border-color: transparent;
}

.articles-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 2rem;
}

.article-card {
  background: white;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
  transition: all 0.3s ease;
}

.article-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.15);
}

.article-image {
  position: relative;
  height: 200px;
  overflow: hidden;
}

.article-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.article-category {
  position: absolute;
  top: 1rem;
  right: 1rem;
  background: rgba(59, 130, 246, 0.9);
  color: white;
  padding: 0.5rem 1rem;
  border-radius: 15px;
  font-size: 0.875rem;
  font-weight: 600;
}

.article-content {
  padding: 2rem;
}

.article-content h3 {
  font-size: 1.25rem;
  font-weight: 700;
  margin-bottom: 1rem;
  color: #1e1b4b;
  line-height: 1.4;
}

.article-excerpt {
  color: #64748b;
  margin-bottom: 1.5rem;
  line-height: 1.6;
}

.article-meta {
  display: flex;
  justify-content: space-between;
  margin-bottom: 1.5rem;
  font-size: 0.875rem;
  color: #9ca3af;
}

.read-btn {
  width: 100%;
  padding: 0.75rem;
  background: linear-gradient(45deg, #059669, #047857);
  color: white;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.read-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(5, 150, 105, 0.3);
}

/* Evaluate Page */
.evaluation-container {
  max-width: 800px;
  margin: 0 auto;
}

.summary-card {
  background: white;
  border-radius: 20px;
  padding: 2rem;
  margin-bottom: 2rem;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
}

.summary-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}

.summary-header h3 {
  font-size: 1.25rem;
  font-weight: 700;
  color: #1e1b4b;
}

.summary-source {
  background: linear-gradient(45deg, #8b5cf6, #7c3aed);
  color: white;
  padding: 0.5rem 1rem;
  border-radius: 15px;
  font-size: 0.875rem;
  font-weight: 600;
}

.summary-content {
  margin-bottom: 2rem;
  padding: 1.5rem;
  background: #f8fafc;
  border-radius: 12px;
  line-height: 1.6;
  color: #374151;
}

.evaluation-section h4 {
  margin-bottom: 1.5rem;
  color: #1e1b4b;
  font-weight: 600;
}

.rating-criteria {
  margin-bottom: 2rem;
}

.criteria-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
  padding: 1rem;
  background: #f8fafc;
  border-radius: 8px;
}

.criteria-item label {
  font-weight: 600;
  color: #374151;
}

.stars {
  display: flex;
  gap: 0.25rem;
}

.stars i {
  font-size: 1.5rem;
  color: #d1d5db;
  cursor: pointer;
  transition: all 0.2s ease;
}

.stars i.active {
  color: #fbbf24;
}

.stars i:hover {
  color: #fbbf24;
  transform: scale(1.1);
}

.submit-rating-btn {
  width: 100%;
  padding: 1rem;
  background: linear-gradient(45deg, #8b5cf6, #7c3aed);
  color: white;
  border: none;
  border-radius: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.submit-rating-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(139, 92, 246, 0.3);
}

/* Responsive Design */
@media (max-width: 1024px) {
  .dashboard-container {
    flex-direction: column;
  }
  
  .sidebar {
    width: 100%;
    height: auto;
    flex-direction: row;
    overflow-x: auto;
  }
  
  .logo-section {
    min-width: 200px;
  }
  
  .nav-menu {
    display: flex;
    padding: 1rem;
    min-width: 600px;
  }
  
  .nav-item {
    white-space: nowrap;
    min-width: 180px;
  }
  
  .user-profile {
    min-width: 200px;
  }
}

@media (max-width: 768px) {
  .main-content {
    padding: 1rem;
  }
  
  .page-header h1 {
    font-size: 2rem;
  }
  
  .journals-grid,
  .subscription-plans,
  .articles-grid {
    grid-template-columns: 1fr;
  }
  
  .categories-filter {
    justify-content: flex-start;
    overflow-x: auto;
    padding-bottom: 1rem;
  }
  
  .category-btn {
    white-space: nowrap;
  }
  
  .article-meta {
    flex-direction: column;
    gap: 0.5rem;
  }
  
  .summary-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 1rem;
  }
  
  .criteria-item {
    flex-direction: column;
    gap: 1rem;
    text-align: center;
  }
}

/* Loading Animation */
.loading {
  display: inline-block;
  width: 20px;
  height: 20px;
  border: 3px solid rgba(255, 255, 255, 0.3);
  border-radius: 50%;
  border-top-color: #fff;
  animation: spin 1s ease-in-out infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

/* Success Message */
.success-message {
  position: fixed;
  top: 2rem;
  right: 2rem;
  background: linear-gradient(45deg, #059669, #047857);
  color: white;
  padding: 1rem 2rem;
  border-radius: 12px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
  animation: slideIn 0.3s ease-out;
  z-index: 1000;
}

@keyframes slideIn {
  from {
    transform: translateX(100%);
    opacity: 0;
  }
  to {
    transform: translateX(0);
    opacity: 1;
  }
}

/* Hover Effects */
.journal-card:hover .journal-image img,
.article-card:hover .article-image img {
  transform: scale(1.05);
  transition: transform 0.3s ease;
}

.plan-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.15);
}

.plan-card.featured:hover {
  transform: translateY(-5px) scale(1.05);
}

/* Custom Scrollbar */
.main-content::-webkit-scrollbar {
  width: 8px;
}

.main-content::-webkit-scrollbar-track {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 4px;
}

.main-content::-webkit-scrollbar-thumb {
  background: rgba(255, 255, 255, 0.3);
  border-radius: 4px;
}

.main-content::-webkit-scrollbar-thumb:hover {
  background: rgba(255, 255, 255, 0.5);
}

/* Glassmorphism Effect */
.glass-effect {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

/* Pulse Animation for Interactive Elements */
.pulse {
  animation: pulse 2s infinite;
}

@keyframes pulse {
  0% {
    box-shadow: 0 0 0 0 rgba(59, 130, 246, 0.7);
  }
  70% {
    box-shadow: 0 0 0 10px rgba(59, 130, 246, 0);
  }
  100% {
    box-shadow: 0 0 0 0 rgba(59, 130, 246, 0);
  }
}

/* Dark mode support */
@media (prefers-color-scheme: dark) {
  .dashboard-container {
    background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
  }
  
  .journal-card,
  .plan-card,
  .article-card,
  .summary-card {
    background: rgba(30, 41, 59, 0.8);
    color: white;
  }
  
  .journal-info h3,
  .plan-header h3,
  .article-content h3,
  .summary-header h3 {
    color: white;
  }
}

/* Print Styles */
@media print {
  .sidebar {
    display: none;
  }
  
  .main-content {
    padding: 0;
  }
  
  .page-header {
    margin-bottom: 1rem;
  }
  
  .journal-card,
  .plan-card,
  .article-card,
  .summary-card {
    box-shadow: none;
    border: 1px solid #e5e7eb;
    margin-bottom: 1rem;
  }
}
</style>