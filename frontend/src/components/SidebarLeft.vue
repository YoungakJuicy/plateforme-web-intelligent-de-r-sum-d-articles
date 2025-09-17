<template>
  <div class="dashboard-page">
    <!-- Sidebar -->
    <aside class="SidebarLeft">
      <div class="sidebar-header">
        <h2>Journal.Com</h2>
      </div>
      <nav class="sidebar-menu">
        <ul>
          <li class="active"><a href="#"><i class="fas fa-home"></i><span>Accueil</span></a></li>
          <li><a href="#"><i class="fas fa-user"></i><span>Profil</span></a></li>
          <li><router-link to="/articles"><i class="fas fa-envelope"></i><span>Articles</span></router-link></li>
          <li><a href="#"><i class="fas fa-cog"></i><span>Paramètres</span></a></li>
          <li><a href="#"><i class="fas fa-sign-out-alt"></i><span>Déconnexion</span></a></li>
        </ul>
      </nav>
    </aside>

    <!-- Main content -->
    <div class="main-content">
      <!-- Topbar -->
      <div class="topbar">
        <div class="topbar-left">
          <h1>Dashboard</h1>
        </div>
        <div class="topbar-right">
          <button class="icon-btn"><i class="fas fa-bell"></i></button>
          <!-- Bouton déconnexion rouge stylé -->
          <button class="icon-btn logout-btn"><i class="fas fa-sign-out-alt"></i></button>
        </div>
      </div>

      <!-- Stats cards -->
      <div class="stats-cards">
        <div class="card card-sales">
          <h3>Ventes</h3>
          <p class="number">10</p>
          <p class="amount">$1200</p>
        </div>
        <div class="card card-subscriptions">
          <h3>Abonnements</h3>
          <p class="number">5</p>
          <p class="amount">$500</p>
        </div>
        <div class="card card-total-sales">
          <h3>Total Ventes</h3>
          <p class="number">60</p>
          <p class="amount">$7200</p>
        </div>
        <div class="card card-total-subscriptions">
          <h3>Total Abonnements</h3>
          <p class="number">25</p>
          <p class="amount">$2500</p>
        </div>
      </div>

      <!-- Chart container with Chart.js -->
      <div class="chart-container">
        <h3>Statistiques par période</h3>
        
        <!-- Sélecteur de période -->
        <div class="period-selector">
          <button 
            v-for="period in periods" 
            :key="period.value"
            :class="{ active: selectedPeriod === period.value }"
            @click="changePeriod(period.value)"
          >
            {{ period.label }}
          </button>
        </div>

        <!-- Canvas pour le graphique -->
        <div class="chart-wrapper">
          <canvas ref="chartCanvas"></canvas>
        </div>

        <!-- Statistiques résumées -->
        <div class="chart-stats">
          <div class="stat-item">
            <span class="stat-label">Total:</span>
            <span class="stat-value">{{ totalValue }}</span>
          </div>
          <div class="stat-item">
            <span class="stat-label">Moyenne:</span>
            <span class="stat-value">{{ averageValue }}</span>
          </div>
          <div class="stat-item">
            <span class="stat-label">Maximum:</span>
            <span class="stat-value">{{ maxValue }}</span>
          </div>
          <div class="stat-item">
            <span class="stat-label">Croissance:</span>
            <span class="stat-value" :class="{ positive: growth > 0, negative: growth < 0 }">
              {{ growth > 0 ? '+' : '' }}{{ growth }}%
            </span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch, nextTick } from 'vue'
import Chart from 'chart.js/auto'

const chartCanvas = ref(null)
let chartInstance = null
const selectedPeriod = ref('month')

// Périodes disponibles
const periods = ref([
  { label: 'Semaine', value: 'week' },
  { label: 'Mois', value: 'month' },
  { label: 'Trimestre', value: 'quarter' },
  { label: 'Année', value: 'year' }
])

// Données exemple pour différentes périodes
const chartData = {
  week: {
    labels: ['Lun', 'Mar', 'Mer', 'Jeu', 'Ven', 'Sam', 'Dim'],
    data: [120, 190, 300, 500, 200, 300, 450],
    backgroundColor: 'rgba(66, 185, 131, 0.2)',
    borderColor: 'rgba(66, 185, 131, 1)'
  },
  month: {
    labels: ['Jan', 'Fév', 'Mar', 'Avr', 'Mai', 'Jun', 'Jul', 'Aoû', 'Sep', 'Oct', 'Nov', 'Déc'],
    data: [650, 590, 800, 810, 560, 550, 400, 700, 850, 900, 750, 820],
    backgroundColor: 'rgba(106, 17, 203, 0.2)',
    borderColor: 'rgba(106, 17, 203, 1)'
  },
  quarter: {
    labels: ['Q1', 'Q2', 'Q3', 'Q4'],
    data: [2040, 1870, 2150, 2420],
    backgroundColor: 'rgba(37, 117, 252, 0.2)',
    borderColor: 'rgba(37, 117, 252, 1)'
  },
  year: {
    labels: ['2020', '2021', '2022', '2023', '2024'],
    data: [5200, 6800, 7500, 8200, 8480],
    backgroundColor: 'rgba(255, 65, 108, 0.2)',
    borderColor: 'rgba(255, 65, 108, 1)'
  }
}

// Statistiques calculées
const totalValue = ref(0)
const averageValue = ref(0)
const maxValue = ref(0)
const growth = ref(0)

// Calculer les statistiques
const calculateStats = () => {
  const data = chartData[selectedPeriod.value].data
  totalValue.value = data.reduce((sum, value) => sum + value, 0).toLocaleString()
  averageValue.value = Math.round(data.reduce((sum, value) => sum + value, 0) / data.length).toLocaleString()
  maxValue.value = Math.max(...data).toLocaleString()
  
  // Calcul de la croissance (comparaison premier et dernier point)
  const firstValue = data[0]
  const lastValue = data[data.length - 1]
  growth.value = Math.round(((lastValue - firstValue) / firstValue) * 100)
}

// Créer ou mettre à jour le graphique
const createChart = () => {
  if (chartInstance) {
    chartInstance.destroy()
  }

  const currentData = chartData[selectedPeriod.value]
  
  chartInstance = new Chart(chartCanvas.value, {
    type: 'line',
    data: {
      labels: currentData.labels,
      datasets: [{
        label: 'Statistiques',
        data: currentData.data,
        backgroundColor: currentData.backgroundColor,
        borderColor: currentData.borderColor,
        borderWidth: 3,
        fill: true,
        tension: 0.4,
        pointBackgroundColor: currentData.borderColor,
        pointBorderColor: '#fff',
        pointBorderWidth: 2,
        pointRadius: 5,
        pointHoverRadius: 7
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          display: false
        },
        tooltip: {
          backgroundColor: 'rgba(0, 0, 0, 0.8)',
          titleColor: '#fff',
          bodyColor: '#fff',
          borderColor: currentData.borderColor,
          borderWidth: 1,
          cornerRadius: 8
        }
      },
      scales: {
        y: {
          beginAtZero: true,
          grid: {
            color: 'rgba(0, 0, 0, 0.1)',
            drawBorder: false
          },
          ticks: {
            color: '#666',
            font: {
              size: 11
            }
          }
        },
        x: {
          grid: {
            display: false
          },
          ticks: {
            color: '#666',
            font: {
              size: 11
            }
          }
        }
      },
      animation: {
        duration: 600,
        easing: 'easeInOutQuart'
      }
    }
  })
}

// Changer de période
const changePeriod = (period) => {
  selectedPeriod.value = period
}

// Watchers
watch(selectedPeriod, () => {
  nextTick(() => {
    createChart()
    calculateStats()
  })
})

// Lifecycle
onMounted(() => {
  nextTick(() => {
    createChart()
    calculateStats()
  })
})
</script>

<style scoped>
/* Page layout */
.dashboard-page {
  display: flex;
  min-height: 100vh;
  font-family: 'Segoe UI', sans-serif;
  background: linear-gradient(to right, #f0f2f5, #d9e4f5);
}

/* Sidebar */
/* Sidebar sombre longue et fluide */
.SidebarLeft {
  width: 260px;
  background: linear-gradient(180deg, #0f172a, #1e293b);
  color: #f1f5f9;
  position: fixed;
  top: 0;
  left: 0;
  height: 100vh;
  padding-top: 30px;
  display: flex;
  flex-direction: column;
  box-shadow: 4px 0 15px rgba(0, 0, 0, 0.6);
  transition: all 0.4s ease;
  backdrop-filter: blur(6px);
  z-index: 1000;
}

.sidebar-header h2 {
  text-align: center;
  font-size: 26px;
  font-weight: bold;
  background: linear-gradient(90deg, #60a5fa, #a78bfa);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  margin-bottom: 40px;
  letter-spacing: 1px;
}

.sidebar-menu ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

.sidebar-menu li {
  margin-bottom: 10px;
}

.sidebar-menu a {
  display: flex;
  align-items: center;
  padding: 14px 20px;
  color: #cbd5e1;
  font-size: 16px;
  border-radius: 12px;
  text-decoration: none;
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
}

.sidebar-menu a i {
  margin-right: 15px;
  font-size: 18px;
  min-width: 22px;
  text-align: center;
}

.sidebar-menu a:hover,
.sidebar-menu li.active a {
  color: #fff;
  background: linear-gradient(90deg, #2563eb, #7c3aed);
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.4);
  transform: translateX(5px);
}

.sidebar-menu a::before {
  content: "";
  position: absolute;
  left: -100%;
  top: 0;
  height: 100%;
  width: 100%;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,0.15), transparent);
  transition: all 0.4s ease;
}

.sidebar-menu a:hover::before {
  left: 100%;
}

/* reste du style : inchangé */
.main-content {
  margin-left: 260px;
  padding: 20px 40px;
  flex: 1;
}

/* Main content */
.main-content {
  margin-left: 260px;
  padding: 20px 40px;
  flex: 1;
}

/* Topbar */
.topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

.topbar-left h1 {
  font-size: 30px;
  color: #333;
  text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
}

.topbar-right .icon-btn {
  background: #42b983;
  border: none;
  font-size: 20px;
  color: #fff;
  cursor: pointer;
  margin-left: 15px;
  padding: 10px 12px;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.2);
  transition: transform 0.2s, background 0.3s;
}

.topbar-right .icon-btn:hover {
  background: #2a9d6f;
  transform: scale(1.1);
}

/* Bouton déconnexion rouge stylé */
.logout-btn {
  background: linear-gradient(135deg, #ff4b2b, #ff416c);
}

.logout-btn:hover {
  background: linear-gradient(135deg, #ff1e00, #ff1744);
  transform: scale(1.15);
}

/* Stats cards */
.stats-cards {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  margin-bottom: 40px;
}

.card {
  flex: 1 1 200px;
  min-width: 200px;
  padding: 20px;
  border-radius: 20px;
  box-shadow: 0 10px 25px rgba(0,0,0,0.1);
  color: #fff;
  transition: transform 0.3s;
}

.card:hover {
  transform: translateY(-8px);
}

.card h3 {
  margin-bottom: 12px;
  font-size: 18px;
}

/* Individual card colors */
.card-sales {
  background: linear-gradient(135deg, #ff9a9e 0%, #fad0c4 100%);
  color: #333;
}

.card-subscriptions {
  background: linear-gradient(135deg, #a18cd1 0%, #fbc2eb 100%);
  color: #333;
}

.card-total-sales {
  background: linear-gradient(135deg, #f6d365 0%, #fda085 100%);
  color: #333;
}

.card-total-subscriptions {
  background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
  color: #333;
}

.card .number {
  font-size: 28px;
  font-weight: bold;
  margin-bottom: 5px;
}

.card .amount {
  font-size: 16px;
}

/* Chart container avec Chart.js intégré */
.chart-container {
  background: white;
  padding: 25px;
  border-radius: 20px;
  box-shadow: 0 10px 25px rgba(0,0,0,0.1);
}

.chart-container h3 {
  margin-bottom: 20px;
  color: #333;
  font-size: 20px;
}

/* Sélecteur de période */
.period-selector {
  display: flex;
  justify-content: center;
  gap: 10px;
  margin-bottom: 25px;
  flex-wrap: wrap;
}

.period-selector button {
  padding: 8px 16px;
  border: 2px solid #e2e8f0;
  background: white;
  color: #666;
  border-radius: 20px;
  cursor: pointer;
  transition: all 0.3s ease;
  font-weight: 600;
  font-size: 0.85rem;
}

.period-selector button:hover {
  border-color: #42b983;
  color: #42b983;
  transform: translateY(-2px);
}

.period-selector button.active {
  background: linear-gradient(135deg, #6a11cb 0%, #2575fc 100%);
  color: white;
  border-color: transparent;
  box-shadow: 0 4px 12px rgba(106, 17, 203, 0.3);
}

/* Wrapper du graphique */
.chart-wrapper {
  height: 300px;
  margin-bottom: 20px;
}

/* Statistiques résumées */
.chart-stats {
  display: flex;
  justify-content: space-around;
  flex-wrap: wrap;
  gap: 15px;
  padding-top: 20px;
  border-top: 1px solid #e2e8f0;
}

.stat-item {
  text-align: center;
}

.stat-label {
  display: block;
  font-size: 0.9rem;
  color: #666;
  margin-bottom: 5px;
}

.stat-value {
  font-size: 1.2rem;
  font-weight: bold;
  color: #333;
}

.stat-value.positive {
  color: #42b983;
}

.stat-value.negative {
  color: #ff416c;
}

/* Responsive */
@media(max-width: 992px){
  .main-content {
    margin-left: 220px;
  }
}

@media(max-width: 768px){
  .main-content {
    margin-left: 200px;
  }
  
  .chart-stats {
    justify-content: center;
  }
  
  .period-selector {
    gap: 5px;
  }
  
  .period-selector button {
    padding: 6px 12px;
    font-size: 0.8rem;
  }
}

@media(max-width: 576px){
  .SidebarLeft {
    display: none;
  }
  .main-content {
    margin-left: 0;
    padding: 20px;
  }
  .stats-cards {
    flex-direction: column;
  }
  
  .chart-wrapper {
    height: 250px;
  }
  
  .chart-stats {
    flex-direction: column;
    align-items: center;
  }
}
</style>