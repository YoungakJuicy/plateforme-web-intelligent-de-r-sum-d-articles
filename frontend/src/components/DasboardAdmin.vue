<template>
  <div class="dashboard-container">
    <!-- Éléments décoratifs animés -->
    <div class="background-effects">
      <div class="floating-orb orb-1"></div>
      <div class="floating-orb orb-2"></div>
      <div class="floating-orb orb-3"></div>
      <div class="stars"></div>
    </div>

    <div class="main-content">
      <!-- En-tête élégant avec animations -->
      <div class="header-card">
        <h1 class="main-title">
          Dashboard Administrateur
        </h1>
        <div class="title-bars">
          <div class="animated-bar bar-1"></div>
          <div class="animated-bar bar-2"></div>
          <div class="animated-bar bar-3"></div>
          <div class="animated-bar bar-4"></div>
        </div>
        <p class="subtitle">Interface de gestion moderne</p>
      </div>

      <!-- Navigation avec effets sophistiqués -->
      <div class="navigation-container">
        <button
          v-for="tab in tabs"
          :key="tab.key"
          @click="setActiveTab(tab.key)"
          :class="[
            'nav-button',
            activeTab === tab.key ? 'nav-button-active' : 'nav-button-inactive'
          ]"
        >
          <div class="nav-content">
            <span class="nav-icon">{{ tab.icon }}</span>
            <span class="nav-text">{{ tab.label }}</span>
          </div>
          <div class="nav-glow" :class="{ 'nav-glow-active': activeTab === tab.key }"></div>
        </button>
      </div>

      <!-- Contenu principal avec animations -->
      <div class="content-card">
        
        <!-- Gestion des Utilisateurs -->
        <div v-if="activeTab === 'users'" class="tab-content">
          <div class="section-header">
            <h2 class="section-title">Gestion des Utilisateurs</h2>
            <div class="section-divider"></div>
          </div>

          <!-- Stats Cards -->
          <div class="stats-grid">
            <div class="stat-card stat-card-users">
              <div class="stat-icon">
                <i class="fas fa-users"></i>
              </div>
              <div class="stat-content">
                <div class="stat-number">{{ users.length }}</div>
                <div class="stat-label">Total Utilisateurs</div>
              </div>
            </div>
            <div class="stat-card stat-card-admins">
              <div class="stat-icon">
                <i class="fas fa-crown"></i>
              </div>
              <div class="stat-content">
                <div class="stat-number">{{ adminCount }}</div>
                <div class="stat-label">Administrateurs</div>
              </div>
            </div>
            <div class="stat-card stat-card-active">
              <div class="stat-icon">
                <i class="fas fa-pulse"></i>
              </div>
              <div class="stat-content">
                <div class="stat-number">{{ activeUsersCount }}</div>
                <div class="stat-label">Utilisateurs Actifs</div>
              </div>
            </div>
          </div>

          <!-- Table des utilisateurs -->
          <div class="table-container">
            <div class="table-header">
              <h3 class="table-title">
                <i class="fas fa-table"></i>
                Liste des Utilisateurs
              </h3>
            </div>
            <div class="table-content">
              <table class="data-table">
                <thead>
                  <tr class="table-header-row">
                    <th v-for="header in ['ID','Nom','Email','Rôle','Actions']" :key="header" class="table-th">
                      {{ header }}
                    </th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="(user, index) in users" :key="user.id"
                      class="table-row"
                      :style="{ animationDelay: index * 100 + 'ms' }">
                    <td class="table-td">
                      <div class="user-id">{{ user.id }}</div>
                    </td>
                    <td class="table-td">
                      <div class="user-info">
                        <div class="user-avatar">
                          {{ user.name.charAt(0) }}
                        </div>
                        <span class="user-name">{{ user.name }}</span>
                      </div>
                    </td>
                    <td class="table-td">
                      <span class="user-email">{{ user.email }}</span>
                    </td>
                    <td class="table-td">
                      <span :class="[
                        'role-badge',
                        user.role === 'Admin' ? 'role-admin' : 'role-user'
                      ]">
                        {{ user.role }}
                      </span>
                    </td>
                    <td class="table-td">
                      <div class="action-buttons">
                        <button class="action-btn action-edit">
                          <i class="fas fa-edit"></i>
                        </button>
                        <button class="action-btn action-delete">
                          <i class="fas fa-trash"></i>
                        </button>
                      </div>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>

          <!-- Bouton d'ajout -->
          <div class="add-button-container">
            <button class="add-user-btn">
              <i class="fas fa-plus"></i>
              Ajouter un Utilisateur
            </button>
          </div>
        </div>

        <!-- Gestion des Abonnements -->
        <div v-if="activeTab === 'subscriptions'" class="tab-content">
          <div class="section-header">
            <h2 class="section-title">Gestion des Abonnements</h2>
            <div class="section-divider section-divider-purple"></div>
          </div>

          <!-- Revenue Stats -->
          <div class="stats-grid">
            <div class="stat-card stat-card-revenue">
              <div class="stat-icon">
                <i class="fas fa-euro-sign"></i>
              </div>
              <div class="stat-content">
                <div class="stat-number">€15,420</div>
                <div class="stat-label">Revenus Mensuels</div>
              </div>
            </div>
            <div class="stat-card stat-card-premium">
              <div class="stat-icon">
                <i class="fas fa-gem"></i>
              </div>
              <div class="stat-content">
                <div class="stat-number">{{ premiumCount }}</div>
                <div class="stat-label">Abonnements Premium</div>
              </div>
            </div>
            <div class="stat-card stat-card-growth">
              <div class="stat-icon">
                <i class="fas fa-chart-line"></i>
              </div>
              <div class="stat-content">
                <div class="stat-number">+23%</div>
                <div class="stat-label">Croissance</div>
              </div>
            </div>
          </div>

          <!-- Table des abonnements -->
          <div class="table-container">
            <div class="table-header">
              <h3 class="table-title">
                <i class="fas fa-credit-card"></i>
                Abonnements Actifs
              </h3>
            </div>
            <div class="table-content">
              <table class="data-table">
                <thead>
                  <tr class="table-header-row">
                    <th v-for="header in ['ID','Utilisateur','Type','Expiration','Statut']" :key="header" class="table-th">
                      {{ header }}
                    </th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="(sub, index) in subscriptions" :key="sub.id"
                      class="table-row"
                      :style="{ animationDelay: index * 100 + 'ms' }">
                    <td class="table-td">
                      <div class="subscription-id">{{ sub.id }}</div>
                    </td>
                    <td class="table-td">
                      <div class="user-info">
                        <div class="user-avatar">
                          {{ sub.user.charAt(0) }}
                        </div>
                        <span class="user-name">{{ sub.user }}</span>
                      </div>
                    </td>
                    <td class="table-td">
                      <span :class="[
                        'subscription-type',
                        sub.type.includes('Premium Plus') ? 'type-premium-plus' : 
                        sub.type.includes('Premium') ? 'type-premium' : 'type-standard'
                      ]">
                        {{ sub.type }}
                      </span>
                    </td>
                    <td class="table-td">
                      <span class="expiry-date">{{ sub.expiryDate }}</span>
                    </td>
                    <td class="table-td">
                      <span :class="[
                        'status-badge',
                        sub.status === 'Actif' ? 'status-active' : 'status-expired'
                      ]">
                        {{ sub.status }}
                      </span>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>

        <!-- Supervision Qualité -->
        <div v-if="activeTab === 'quality'" class="tab-content">
          <div class="section-header">
            <h2 class="section-title">Supervision Qualité Résumé</h2>
            <div class="section-divider section-divider-green"></div>
          </div>

          <!-- Quality Metrics -->
          <div class="quality-grid">
            <!-- Score Global -->
            <div class="quality-card">
              <div class="quality-header">
                <span class="quality-emoji">🎯</span>
                <h3 class="quality-title">Score Global</h3>
              </div>
              <div class="quality-score">8.5<span class="quality-score-max">/10</span></div>
              <div class="quality-bar-container">
                <div class="quality-bar"></div>
              </div>
              <p class="quality-description">Excellente performance globale</p>
            </div>

            <!-- Résumés Analysés -->
            <div class="analytics-card">
              <div class="analytics-header">
                <span class="analytics-emoji">📊</span>
                <h3 class="analytics-title">Analyses</h3>
              </div>
              <div class="analytics-grid">
                <div class="analytics-item">
                  <div class="analytics-number">{{ qualityStats.totalAnalyzed }}</div>
                  <div class="analytics-label">Résumés Analysés</div>
                </div>
                <div class="analytics-item">
                  <div class="analytics-number">{{ qualityStats.todayAnalyzed }}</div>
                  <div class="analytics-label">Aujourd'hui</div>
                </div>
              </div>
            </div>
          </div>

          <!-- Graphique de tendance -->
          <div class="chart-container">
            <div class="chart-header">
              <h3 class="chart-title">
                <i class="fas fa-chart-line"></i>
                Évolution des Scores de Qualité
              </h3>
            </div>
            <div class="chart-content">
              <div class="chart-bars">
                <div
                  v-for="(score, index) in qualityScores"
                  :key="index"
                  class="chart-bar"
                  :style="{ 
                    height: score * 20 + 'px',
                    animationDelay: index * 100 + 'ms'
                  }"
                  @mouseenter="showTooltip(score, index)"
                  @mouseleave="hideTooltip"
                >
                  <div class="chart-bar-glow"></div>
                </div>
              </div>
              <div class="chart-labels">
                <span v-for="(label, index) in chartLabels" :key="index" class="chart-label">
                  {{ label }}
                </span>
              </div>
            </div>
          </div>

          <!-- Quality Categories -->
          <div class="quality-categories">
            <div v-for="category in qualityCategories" :key="category.name" class="quality-category-card">
              <div class="category-icon" :style="{ background: category.gradient }">
                <span>{{ category.emoji }}</span>
              </div>
              <div class="category-content">
                <h4 class="category-name">{{ category.name }}</h4>
                <div class="category-percentage">{{ category.percentage }}%</div>
                <div class="category-progress">
                  <div class="category-progress-bar" 
                       :style="{ 
                         width: category.percentage + '%',
                         background: category.gradient 
                       }"></div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Tooltip -->
    <div v-if="tooltip.show" class="tooltip" :style="{ left: tooltip.x + 'px', top: tooltip.y + 'px' }">
      Score: {{ tooltip.value }}/10
    </div>
  </div>
</template>

<script>
export default {
  name: "AdminDashboardStylized",
  data() {
    return {
      activeTab: "users",
      tabs: [
        { key: "users", label: "Utilisateurs", icon: "👥" },
        { key: "subscriptions", label: "Abonnements", icon: "💳" },
        { key: "quality", label: "Qualité", icon: "⭐" },
      ],
      users: [
        { id: 1, name: "Vanold Tcheunjio", email: "vanold@example.com", role: "Admin" },
        { id: 2, name: "Alice Dupont", email: "alice@example.com", role: "Utilisateur" },
        { id: 3, name: "Jean Martin", email: "jean@example.com", role: "Utilisateur" },
        { id: 4, name: "Sophie Bernard", email: "sophie@example.com", role: "Admin" },
        { id: 5, name: "Pierre Leroy", email: "pierre@example.com", role: "Utilisateur" },
      ],
      subscriptions: [
        { id: 1, user: "Vanold Tcheunjio", type: "Premium Plus", expiryDate: "2025-12-31", status: "Actif" },
        { id: 2, user: "Alice Dupont", type: "Standard", expiryDate: "2025-10-31", status: "Actif" },
        { id: 3, user: "Jean Martin", type: "Standard", expiryDate: "2025-09-30", status: "Expiré" },
        { id: 4, user: "Sophie Bernard", type: "Premium", expiryDate: "2025-11-15", status: "Actif" },
        { id: 5, user: "Pierre Leroy", type: "Premium Plus", expiryDate: "2025-08-20", status: "Expiré" },
      ],
      qualityScores: [7.5, 8.2, 9.1, 8.7, 9.3, 7.8, 9.8, 8.5, 9.2, 8.5, 9.0, 8.8],
      chartLabels: ['Jan', 'Fév', 'Mar', 'Avr', 'Mai', 'Jun', 'Jul', 'Aoû', 'Sep', 'Oct', 'Nov', 'Déc'],
      qualityStats: {
        totalAnalyzed: 1247,
        todayAnalyzed: 42
      },
      qualityCategories: [
        { 
          name: 'Excellent', 
          percentage: 65, 
          emoji: '🌟', 
          gradient: 'linear-gradient(135deg, #10b981 0%, #059669 100%)' 
        },
        { 
          name: 'Bon', 
          percentage: 25, 
          emoji: '👍', 
          gradient: 'linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%)' 
        },
        { 
          name: 'Moyen', 
          percentage: 8, 
          emoji: '🤔', 
          gradient: 'linear-gradient(135deg, #f59e0b 0%, #d97706 100%)' 
        },
        { 
          name: 'Faible', 
          percentage: 2, 
          emoji: '⚠️', 
          gradient: 'linear-gradient(135deg, #ef4444 0%, #dc2626 100%)' 
        }
      ],
      tooltip: {
        show: false,
        x: 0,
        y: 0,
        value: 0
      }
    };
  },
  computed: {
    adminCount() {
      return this.users.filter(user => user.role === 'Admin').length;
    },
    activeUsersCount() {
      return this.users.length - 1;
    },
    premiumCount() {
      return this.subscriptions.filter(sub => sub.type.includes('Premium')).length;
    }
  },
  methods: {
    setActiveTab(tab) {
      this.activeTab = tab;
    },
    showTooltip(value, index) {
      this.tooltip.show = true;
      this.tooltip.value = value;
      this.tooltip.x = index * 50 + 100;
      this.tooltip.y = 200;
    },
    hideTooltip() {
      this.tooltip.show = false;
    }
  },
  mounted() {
    setTimeout(() => {
      const elements = document.querySelectorAll('.header-card, .navigation-container, .content-card');
      elements.forEach((el, index) => {
        el.style.animationDelay = index * 200 + 'ms';
        el.classList.add('animate');
      });
    }, 100);
  }
};
</script>

<style scoped>


* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
  font-family: 'Inter', sans-serif;
}

/* Main container */
.dashboard-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #1e1b4b 0%, #7c3aed 25%, #3730a3 75%, #1e40af 100%);
  position: relative;
  overflow: hidden;
}

.background-effects {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  z-index: 1;
}

.main-content {
  position: relative;
  z-index: 10;
  padding: 24px;
  max-width: 1400px;
  margin: 0 auto;
}

/* Floating orbs animation */
.floating-orb {
  position: absolute;
  border-radius: 50%;
  opacity: 0.6;
  animation: float 20s infinite ease-in-out;
  filter: blur(2px);
}

.orb-1 {
  top: 10%;
  left: 10%;
  width: 300px;
  height: 300px;
  background: linear-gradient(45deg, #8b5cf6, #a855f7);
  animation-delay: 0s;
}

.orb-2 {
  top: 60%;
  right: 10%;
  width: 250px;
  height: 250px;
  background: linear-gradient(45deg, #06b6d4, #3b82f6);
  animation-delay: -7s;
}

.orb-3 {
  bottom: 10%;
  left: 40%;
  width: 200px;
  height: 200px;
  background: linear-gradient(45deg, #f472b6, #ec4899);
  animation-delay: -14s;
}

@keyframes float {
  0%, 100% {
    transform: translateY(0) scale(1) rotate(0deg);
  }
  33% {
    transform: translateY(-30px) scale(1.1) rotate(120deg);
  }
  66% {
    transform: translateY(30px) scale(0.9) rotate(240deg);
  }
}

/* Stars background */
.stars {
  position: absolute;
  width: 100%;
  height: 100%;
  background-image: 
    radial-gradient(2px 2px at 20px 30px, rgba(255,255,255,0.3), transparent),
    radial-gradient(2px 2px at 40px 70px, rgba(255,255,255,0.2), transparent),
    radial-gradient(1px 1px at 90px 40px, rgba(255,255,255,0.4), transparent);
  animation: sparkle 3s linear infinite;
}

@keyframes sparkle {
  0% { opacity: 0.3; }
  50% { opacity: 0.8; }
  100% { opacity: 0.3; }
}

/* Header card */
.header-card {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 24px;
  padding: 48px;
  margin-bottom: 32px;
  text-align: center;
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
  transition: all 0.5s ease;
  opacity: 0;
  transform: translateY(30px);
  animation: slideIn 0.8s ease-out forwards;
}

.header-card:hover {
  transform: translateY(-4px) scale(1.02);
}

.main-title {
  font-size: 4rem;
  font-weight: 900;
  margin-bottom: 24px;
  background: linear-gradient(135deg, #06b6d4 0%, #8b5cf6 50%, #ec4899 100%);
  background-clip: text;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-size: 400% 400%;
  animation: gradient 3s ease infinite;
}

@keyframes gradient {
  0% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}

.title-bars {
  display: flex;
  justify-content: center;
  gap: 12px;
  margin-bottom: 16px;
}

.animated-bar {
  height: 4px;
  border-radius: 2px;
  animation: bar-grow 2s ease-in-out infinite alternate;
}

.bar-1 {
  width: 60px;
  background: linear-gradient(90deg, #06b6d4, #3b82f6);
  animation-delay: 0s;
}

.bar-2 {
  width: 40px;
  background: linear-gradient(90deg, #8b5cf6, #a855f7);
  animation-delay: 0.2s;
}

.bar-3 {
  width: 50px;
  background: linear-gradient(90deg, #ec4899, #f472b6);
  animation-delay: 0.4s;
}

.bar-4 {
  width: 30px;
  background: linear-gradient(90deg, #f59e0b, #f97316);
  animation-delay: 0.6s;
}

@keyframes bar-grow {
  0% { transform: scaleX(0.8); opacity: 0.7; }
  100% { transform: scaleX(1.2); opacity: 1; }
}

.subtitle {
  color: rgba(255, 255, 255, 0.9);
  font-weight: 600;
  font-size: 1.2rem;
  animation: pulse 2s ease-in-out infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

/* Navigation */
.navigation-container {
  display: flex;
  justify-content: center;
  margin-bottom: 40px;
  gap: 24px;
  opacity: 0;
  transform: translateY(30px);
  animation: slideIn 0.8s ease-out 0.3s forwards;
}

.nav-button {
  position: relative;
  padding: 16px 24px;
  border-radius: 16px;
  border: none;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  overflow: hidden;
  background: transparent;
}

.nav-button-active {
  background: linear-gradient(135deg, #8b5cf6 0%, #ec4899 50%, #06b6d4 100%);
  color: white;
  transform: translateY(-2px);
  box-shadow: 0 20px 40px -12px rgba(139, 92, 246, 0.4);
}

.nav-button-inactive {
  background: rgba(255, 255, 255, 0.1);
  color: rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.nav-button-inactive:hover {
  background: rgba(255, 255, 255, 0.2);
  color: white;
  transform: translateY(-1px);
  box-shadow: 0 10px 25px -8px rgba(255, 255, 255, 0.1);
}

.nav-content {
  display: flex;
  align-items: center;
  gap: 12px;
}

.nav-icon {
  font-size: 1.5rem;
  transition: transform 0.3s ease;
}

.nav-button:hover .nav-icon {
  transform: scale(1.1);
}

.nav-text {
  font-weight: 700;
  font-size: 1rem;
}

.nav-glow {
  position: absolute;
  top: 50%;
  left: 50%;
  width: 0;
  height: 0;
  background: radial-gradient(circle, rgba(139, 92, 246, 0.4) 0%, transparent 70%);
  border-radius: 50%;
  transform: translate(-50%, -50%);
  transition: all 0.6s ease;
}

.nav-glow-active {
  width: 150px;
  height: 150px;
}

/* Content card */
.content-card {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 24px;
  padding: 40px;
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
  opacity: 0;
  transform: translateY(50px);
  animation: slideIn 1s ease-out 0.6s forwards;
}

@keyframes slideIn {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.tab-content {
  display: flex;
  flex-direction: column;
  gap: 32px;
}

/* Section headers */
.section-header {
  text-align: center;
  margin-bottom: 40px;
}

.section-title {
  font-size: 3rem;
  font-weight: 900;
  color: white;
  margin-bottom: 16px;
  text-shadow: 0 0 20px rgba(255, 255, 255, 0.5);
}

.section-divider {
  width: 128px;
  height: 4px;
  background: linear-gradient(90deg, #06b6d4 0%, #8b5cf6 100%);
  margin: 0 auto;
  border-radius: 2px;
}

.section-divider-purple {
  background: linear-gradient(90deg, #8b5cf6 0%, #ec4899 100%);
}

.section-divider-green {
  background: linear-gradient(90deg, #10b981 0%, #3b82f6 100%);
}

/* Stats grid */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 24px;
  margin-bottom: 32px;
}

.stat-card {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(15px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 20px;
  padding: 24px;
  display: flex;
  align-items: center;
  gap: 20px;
  transition: all 0.4s ease;
  position: relative;
  overflow: hidden;
}

.stat-card:hover {
  transform: translateY(-8px) scale(1.02);
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.3);
}

.stat-card-users {
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.15) 0%, rgba(147, 51, 234, 0.15) 100%);
  border-color: rgba(59, 130, 246, 0.3);
}

.stat-card-admins {
  background: linear-gradient(135deg, rgba(236, 72, 153, 0.15) 0%, rgba(168, 85, 247, 0.15) 100%);
  border-color: rgba(236, 72, 153, 0.3);
}

.stat-card-active {
  background: linear-gradient(135deg, rgba(16, 185, 129, 0.15) 0%, rgba(6, 182, 212, 0.15) 100%);
  border-color: rgba(16, 185, 129, 0.3);
}

.stat-card-revenue {
  background: linear-gradient(135deg, rgba(34, 197, 94, 0.15) 0%, rgba(16, 185, 129, 0.15) 100%);
  border-color: rgba(34, 197, 94, 0.3);
}

.stat-card-premium {
  background: linear-gradient(135deg, rgba(168, 85, 247, 0.15) 0%, rgba(236, 72, 153, 0.15) 100%);
  border-color: rgba(168, 85, 247, 0.3);
}

.stat-card-growth {
  background: linear-gradient(135deg, rgba(251, 191, 36, 0.15) 0%, rgba(245, 158, 11, 0.15) 100%);
  border-color: rgba(251, 191, 36, 0.3);
}

.stat-icon {
  width: 60px;
  height: 60px;
  background: linear-gradient(135deg, #8b5cf6 0%, #ec4899 100%);
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 1.5rem;
  animation: pulse-glow 2s ease-in-out infinite alternate;
  flex-shrink: 0;
}

@keyframes pulse-glow {
  0% { box-shadow: 0 0 20px rgba(139, 92, 246, 0.4); }
  100% { box-shadow: 0 0 40px rgba(236, 72, 153, 0.6); }
}

.stat-content {
  flex: 1;
}

.stat-number {
  font-size: 2.5rem;
  font-weight: 900;
  color: white;
  line-height: 1;
  margin-bottom: 8px;
  text-shadow: 0 0 20px rgba(255, 255, 255, 0.3);
}

.stat-label {
  color: rgba(255, 255, 255, 0.8);
  font-weight: 600;
  font-size: 0.95rem;
}

/* Table styles */
.table-container {
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
}

.table-header {
  background: linear-gradient(135deg, rgba(139, 92, 246, 0.2) 0%, rgba(236, 72, 153, 0.2) 100%);
  padding: 24px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.table-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: white;
  display: flex;
  align-items: center;
  gap: 12px;
}

.table-title i {
  color: #06b6d4;
}

.table-content {
  overflow-x: auto;
}

.data-table {
  width: 100%;
  border-collapse: collapse;
}

.table-header-row {
  background: rgba(255, 255, 255, 0.05);
}

.table-th {
  padding: 16px 24px;
  text-align: left;
  font-weight: 700;
  color: rgba(255, 255, 255, 0.9);
  font-size: 0.85rem;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.table-row {
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  transition: all 0.3s ease;
  animation: fadeInUp 0.6s ease-out forwards;
  opacity: 0;
  transform: translateY(20px);
}

.table-row:hover {
  background: rgba(255, 255, 255, 0.08);
  transform: translateX(4px);
}

@keyframes fadeInUp {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.table-td {
  padding: 16px 24px;
  vertical-align: middle;
}

/* User elements */
.user-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.user-avatar {
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, #06b6d4 0%, #8b5cf6 100%);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-weight: 700;
  animation: avatar-glow 3s ease-in-out infinite alternate;
  flex-shrink: 0;
}

@keyframes avatar-glow {
  0% { box-shadow: 0 0 15px rgba(6, 182, 212, 0.4); }
  100% { box-shadow: 0 0 25px rgba(139, 92, 246, 0.6); }
}

.user-name {
  font-weight: 600;
  color: white;
  font-size: 1rem;
}

.user-email {
  color: rgba(255, 255, 255, 0.8);
  font-size: 0.9rem;
}

.user-id {
  background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
  color: white;
  padding: 8px 16px;
  border-radius: 10px;
  font-weight: 700;
  font-size: 0.85rem;
  display: inline-block;
}

.subscription-id {
  background: linear-gradient(135deg, #8b5cf6 0%, #ec4899 100%);
  color: white;
  padding: 8px 16px;
  border-radius: 10px;
  font-weight: 700;
  font-size: 0.85rem;
  display: inline-block;
}

.expiry-date {
  color: rgba(255, 255, 255, 0.8);
  font-weight: 500;
}

/* Badges */
.role-badge {
  padding: 6px 16px;
  border-radius: 20px;
  font-weight: 600;
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  display: inline-block;
}

.role-admin {
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  color: white;
  box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3);
}

.role-user {
  background: linear-gradient(135deg, #6b7280 0%, #4b5563 100%);
  color: white;
  box-shadow: 0 4px 15px rgba(107, 114, 128, 0.3);
}

.status-badge {
  padding: 6px 16px;
  border-radius: 20px;
  font-weight: 600;
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  display: inline-block;
}

.status-active {
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  color: white;
  animation: pulse-success 2s ease-in-out infinite;
}

.status-expired {
  background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
  color: white;
}

@keyframes pulse-success {
  0%, 100% { box-shadow: 0 0 10px rgba(16, 185, 129, 0.4); }
  50% { box-shadow: 0 0 20px rgba(16, 185, 129, 0.8); }
}

.subscription-type {
  padding: 6px 16px;
  border-radius: 20px;
  font-weight: 600;
  font-size: 0.8rem;
  display: inline-block;
}

.type-premium-plus {
  background: linear-gradient(135deg, #fbbf24 0%, #f59e0b 100%);
  color: #92400e;
  box-shadow: 0 4px 15px rgba(251, 191, 36, 0.3);
}

.type-premium {
  background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%);
  color: white;
  box-shadow: 0 4px 15px rgba(139, 92, 246, 0.3);
}

.type-standard {
  background: linear-gradient(135deg, #64748b 0%, #475569 100%);
  color: white;
  box-shadow: 0 4px 15px rgba(100, 116, 139, 0.3);
}

/* Action buttons */
.action-buttons {
  display: flex;
  gap: 8px;
}

.action-btn {
  width: 36px;
  height: 36px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
  border: none;
  cursor: pointer;
  font-size: 0.9rem;
}

.action-edit {
  background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
  color: white;
}

.action-edit:hover {
  transform: scale(1.1);
  box-shadow: 0 8px 25px rgba(59, 130, 246, 0.4);
}

.action-delete {
  background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
  color: white;
}

.action-delete:hover {
  transform: scale(1.1);
  box-shadow: 0 8px 25px rgba(239, 68, 68, 0.4);
}

/* Add button */
.add-button-container {
  text-align: center;
}

.add-user-btn {
  background: linear-gradient(135deg, #8b5cf6 0%, #ec4899 50%, #06b6d4 100%);
  color: white;
  padding: 16px 32px;
  border-radius: 16px;
  font-weight: 700;
  font-size: 1.1rem;
  border: none;
  cursor: pointer;
  transition: all 0.4s ease;
  box-shadow: 0 10px 30px rgba(139, 92, 246, 0.3);
  position: relative;
  overflow: hidden;
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.add-user-btn::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
  transition: left 0.6s ease;
}

.add-user-btn:hover::before {
  left: 100%;
}

.add-user-btn:hover {
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 20px 40px rgba(139, 92, 246, 0.4);
}

/* Quality grid */
.quality-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 32px;
  margin-bottom: 40px;
}

.quality-card {
  background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(5, 150, 105, 0.1) 100%);
  backdrop-filter: blur(15px);
  border: 1px solid rgba(16, 185, 129, 0.2);
  border-radius: 24px;
  padding: 32px;
  text-align: center;
  transition: all 0.4s ease;
  position: relative;
  overflow: hidden;
}

.quality-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 25px 50px rgba(16, 185, 129, 0.2);
}

.quality-header {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 20px;
}

.quality-emoji {
  font-size: 3rem;
  margin-bottom: 12px;
}

.quality-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: white;
}

.quality-score {
  font-size: 4rem;
  font-weight: 900;
  color: #10b981;
  margin-bottom: 16px;
  text-shadow: 0 0 30px rgba(16, 185, 129, 0.5);
}

.quality-score-max {
  font-size: 1.5rem;
  opacity: 0.8;
}

.quality-bar-container {
  width: 100%;
  height: 8px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 4px;
  overflow: hidden;
  margin-bottom: 16px;
}

.quality-bar {
  height: 100%;
  width: 85%;
  background: linear-gradient(90deg, #10b981 0%, #059669 100%);
  border-radius: 4px;
  animation: fill-bar 2s ease-out;
  position: relative;
}

.quality-bar::after {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
  animation: shine 3s ease-in-out infinite;
}

@keyframes fill-bar {
  from { width: 0%; }
}

@keyframes shine {
  0% { transform: translateX(-100%); }
  100% { transform: translateX(100%); }
}

.quality-description {
  color: rgba(255, 255, 255, 0.8);
  font-weight: 500;
}

/* Analytics card */
.analytics-card {
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.1) 0%, rgba(29, 78, 216, 0.1) 100%);
  backdrop-filter: blur(15px);
  border: 1px solid rgba(59, 130, 246, 0.2);
  border-radius: 24px;
  padding: 32px;
  transition: all 0.4s ease;
}

.analytics-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 25px 50px rgba(59, 130, 246, 0.2);
}

.analytics-header {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 24px;
}

.analytics-emoji {
  font-size: 3rem;
  margin-bottom: 12px;
}

.analytics-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: white;
}

.analytics-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}

.analytics-item {
  text-align: center;
  padding: 16px;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 12px;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.analytics-number {
  font-size: 2rem;
  font-weight: 900;
  color: #3b82f6;
  margin-bottom: 8px;
  text-shadow: 0 0 20px rgba(59, 130, 246, 0.4);
}

.analytics-label {
  color: rgba(255, 255, 255, 0.8);
  font-weight: 600;
  font-size: 0.85rem;
}

/* Chart container */
.chart-container {
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 24px;
  padding: 32px;
  margin-bottom: 32px;
}

.chart-header {
  margin-bottom: 32px;
  text-align: center;
}

.chart-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
}

.chart-title i {
  color: #06b6d4;
}

.chart-content {
  position: relative;
}

.chart-bars {
  display: flex;
  justify-content: center;
  align-items: flex-end;
  gap: 8px;
  height: 200px;
  padding: 20px;
  background: linear-gradient(180deg, rgba(255,255,255,0.02) 0%, rgba(255,255,255,0.08) 100%);
  border-radius: 12px;
  margin-bottom: 16px;
}

.chart-bar {
  width: 24px;
  background: linear-gradient(180deg, #06b6d4 0%, #8b5cf6 50%, #ec4899 100%);
  border-radius: 4px 4px 0 0;
  transition: all 0.4s ease;
  cursor: pointer;
  animation: bar-rise 1s ease-out forwards;
  transform-origin: bottom;
  position: relative;
  margin: 0 2px;
}

.chart-bar::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(180deg, rgba(255,255,255,0.3) 0%, transparent 100%);
  border-radius: 4px 4px 0 0;
}

.chart-bar:hover {
  transform: scaleY(1.1);
  box-shadow: 0 0 20px rgba(6, 182, 212, 0.6);
}

@keyframes bar-rise {
  from { transform: scaleY(0); }
  to { transform: scaleY(1); }
}

.chart-labels {
  display: flex;
  justify-content: center;
  gap: 8px;
}

.chart-label {
  color: rgba(255, 255, 255, 0.7);
  font-size: 0.8rem;
  font-weight: 600;
  width: 28px;
  text-align: center;
}

/* Quality categories */
.quality-categories {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 24px;
}

.quality-category-card {
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(15px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 20px;
  padding: 24px;
  transition: all 0.4s ease;
  position: relative;
  overflow: hidden;
}

.quality-category-card:hover {
  transform: translateY(-6px);
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
}

.category-icon {
  width: 64px;
  height: 64px;
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 20px;
  animation: icon-float 4s ease-in-out infinite;
  font-size: 2rem;
}

@keyframes icon-float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-8px); }
}

.category-content {
  text-align: center;
}

.category-name {
  font-size: 1.25rem;
  font-weight: 700;
  color: white;
  margin-bottom: 12px;
}

.category-percentage {
  font-size: 3rem;
  font-weight: 900;
  color: white;
  margin-bottom: 16px;
  text-shadow: 0 0 20px rgba(255, 255, 255, 0.3);
}

.category-progress {
  width: 100%;
  height: 8px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 4px;
  overflow: hidden;
  margin-bottom: 12px;
}

.category-progress-bar {
  height: 100%;
  border-radius: 4px;
  animation: progress-fill 2s ease-out;
  position: relative;
}

.category-progress-bar::after {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,0.4), transparent);
  animation: progress-shine 2s ease-in-out infinite;
}

@keyframes progress-fill {
  from { width: 0% !important; }
}

@keyframes progress-shine {
  0% { transform: translateX(-100%); }
  100% { transform: translateX(100%); }
}

/* Tooltip */
.tooltip {
  position: fixed;
  background: rgba(0, 0, 0, 0.9);
  color: white;
  padding: 8px 12px;
  border-radius: 8px;
  font-size: 0.85rem;
  font-weight: 600;
  z-index: 1000;
  pointer-events: none;
  animation: tooltip-appear 0.3s ease;
}

@keyframes tooltip-appear {
  from { opacity: 0; transform: scale(0.8); }
  to { opacity: 1; transform: scale(1); }
}

/* Responsive design */
@media (max-width: 768px) {
  .main-content {
    padding: 16px;
  }
  
  .navigation-container {
    flex-direction: column;
    align-items: center;
    gap: 12px;
  }
  
  .nav-button {
    width: 100%;
    max-width: 300px;
  }
  
  .stats-grid {
    grid-template-columns: 1fr;
  }
  
  .stat-card {
    flex-direction: column;
    text-align: center;
  }
  
  .stat-icon {
    margin-bottom: 16px;
  }
  
  .table-container {
    overflow-x: auto;
  }
  
  .table-th, .table-td {
    padding: 12px 16px;
    font-size: 0.85rem;
  }
  
  .quality-score {
    font-size: 3rem;
  }
  
  .main-title {
    font-size: 2.5rem;
  }
  
  .section-title {
    font-size: 2rem;
  }
}

/* Smooth scrolling */
html {
  scroll-behavior: smooth;
}

/* Custom scrollbar */
::-webkit-scrollbar {
  width: 8px;
}

::-webkit-scrollbar-track {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 4px;
}

::-webkit-scrollbar-thumb {
  background: linear-gradient(180deg, #8b5cf6, #ec4899);
  border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
  background: linear-gradient(180deg, #7c3aed, #db2777);
}:before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
  transition: left 0.6s ease;
}

.stat-card:hover::before {
  left: 100%;
}

</style>