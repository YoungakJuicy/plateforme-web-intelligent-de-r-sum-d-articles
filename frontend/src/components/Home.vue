<template>
  <div class="landing-page">
    <!-- Header Navigation Spectaculaire -->
    <header class="header" :class="{ 'scrolled': isScrolled }">
      <nav class="nav-container">
        <div class="logo">
          <i class="fas fa-newspaper"></i>
          <span>JournalHub</span>
        </div>
        
        <ul class="nav-links">
          <li><a href="#" @click="setActiveSection('solution')" :class="{ 'active': activeSection === 'solution' }">Solution</a></li>
          <li><a href="#" @click="setActiveSection('clients')" :class="{ 'active': activeSection === 'clients' }">Clients</a></li>
          <li><a href="#" @click="setActiveSection('tarifs')" :class="{ 'active': activeSection === 'tarifs' }">Tarifs</a></li>
          <li><a href="#" @click="setActiveSection('entreprise')" :class="{ 'active': activeSection === 'entreprise' }">Entreprise</a></li>
          <li><a href="#" @click="setActiveSection('ressources')" :class="{ 'active': activeSection === 'ressources' }">Ressources</a></li>
        </ul>
        
        <div class="nav-actions">
          <div class="language-selector">
            <div class="flag-fr"></div>
            <span>FR</span>
          </div>
          <button class="btn-secondary">
            <span>Se connecter</span>
          </button>
          <button class="btn-primary">
            <span>S'inscrire</span>
          </button>
        </div>
        
        <!-- Mobile Menu Button -->
        <button class="mobile-menu-btn" @click="toggleMobileMenu">
          <i class="fas fa-bars"></i>
        </button>
      </nav>
    </header>

    <!-- Hero Section -->
    <section class="hero">
      <div class="hero-container">
        <!-- Left Content -->
        <div class="hero-content">
          <div class="hero-text" data-aos="fade-right">
            <h1 class="hero-title">
              Créer une plateforme
              <span class="gradient-text">intelligente</span>
              gratuitement
            </h1>
            
            <p class="hero-description">
              Créer une plateforme de résumé d'articles devrait toujours
              être simple, agréable et très abordable.
              Bienvenue chez Journal.com.
            </p>
            
            <button class="cta-button" @click="startNow">
              <span>Démarrer</span>
              <i class="fas fa-rocket"></i>
            </button>
          </div>
        </div>
        
        <!-- Right Visual -->
        <div class="hero-visual" data-aos="fade-left">
          <!-- Main Circle -->
          <div class="main-circle">
            <!-- Person Image -->
            <div class="person-container">
              <div class="person-image">
                <div class="person-avatar">
                  <i class="fas fa-user-graduate"></i>
                </div>
              </div>
            </div>
            
            <!-- Floating Interface -->
            <div class="floating-interface">
              <div class="interface-header">
                <div class="interface-dots">
                  <span class="dot red"></span>
                  <span class="dot yellow"></span>
                  <span class="dot green"></span>
                </div>
                <div class="interface-title">Journal.com Dashboard</div>
              </div>
              
              <div class="interface-content">
                <div class="article-preview">
                  <div class="article-line long"></div>
                  <div class="article-line medium"></div>
                  <div class="article-line short"></div>
                </div>
                
                <div class="summary-box">
                  <div class="summary-icon">
                    <i class="fas fa-brain"></i>
                  </div>
                  <div class="summary-text">Résumé IA généré</div>
                </div>
              </div>
            </div>
          </div>
          
          <!-- Decorative Elements -->
          <div class="decorative-elements">
            <div class="floating-element element-1">
              <i class="fas fa-file-alt"></i>
              <span>Articles</span>
            </div>
            
            <div class="floating-element element-2">
              <i class="fas fa-chart-line"></i>
              <span>Analytics</span>
            </div>
            
            <div class="floating-element element-3">
              <i class="fas fa-users"></i>
              <span>Équipe</span>
            </div>
          </div>
          
          <!-- Geometric Shapes -->
          <div class="geometric-shapes">
            <div class="shape shape-1"></div>
            <div class="shape shape-2"></div>
            <div class="shape shape-3"></div>
            <div class="shape shape-4"></div>
          </div>
        </div>
      </div>
      
      <!-- Wave Bottom -->
      <div class="wave-bottom">
        <svg viewBox="0 0 1440 320" xmlns="http://www.w3.org/2000/svg">
          <path fill="url(#waveGradient)" fill-opacity="1" d="M0,96L48,112C96,128,192,160,288,160C384,160,480,128,576,122.7C672,117,768,139,864,128C960,117,1056,75,1152,80C1248,85,1344,139,1392,165.3L1440,192L1440,320L1392,320C1344,320,1248,320,1152,320C1056,320,960,320,864,320C768,320,672,320,576,320C480,320,384,320,288,320C192,320,96,320,48,320L0,320Z"></path>
          <defs>
            <linearGradient id="waveGradient" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" style="stop-color:#667eea;stop-opacity:1" />
              <stop offset="100%" style="stop-color:#764ba2;stop-opacity:1" />
            </linearGradient>
          </defs>
        </svg>
      </div>
    </section>

    <!-- Bottom Badge -->
    <div class="bottom-badge" data-aos="fade-up">
      <div class="badge-content">
        <i class="fas fa-shield-alt"></i>
        <span>Plateforme 100% française</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'

const isScrolled = ref(false)
const activeSection = ref('solution')
const isMobileMenuOpen = ref(false)

const handleScroll = () => {
  isScrolled.value = window.scrollY > 50
}

const setActiveSection = (section) => {
  activeSection.value = section
}

const toggleMobileMenu = () => {
  isMobileMenuOpen.value = !isMobileMenuOpen.value
}

const startNow = () => {
  console.log('Démarrage de la plateforme...')
  // Logique de redirection ou d'action
}

onMounted(() => {
  window.addEventListener('scroll', handleScroll)
  
  // Animation on load
  setTimeout(() => {
    document.querySelectorAll('[data-aos]').forEach((el, index) => {
      setTimeout(() => {
        el.classList.add('aos-animate')
      }, index * 200)
    })
  }, 100)
})

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll)
})
</script>

<style scoped>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

/* Variables CSS Spectaculaires */
:root {
  --primary-gradient: linear-gradient(135deg, #ff0844 0%, #ffb199 25%, #ff6b9d 50%, #c471ed 75%, #12c2e9 100%);
  --secondary-gradient: linear-gradient(135deg, #f093fb 0%, #f5576c 25%, #4facfe 50%, #00f2fe 100%);
  --accent-gradient: linear-gradient(135deg, #fa709a 0%, #fee140 25%, #a8edea 50%, #fed6e3 100%);
  --success-gradient: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
  --warning-gradient: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
  --neon-pink: #ff0080;
  --neon-cyan: #00ffff;
  --neon-yellow: #ffff00;
  --neon-green: #39ff14;
  --glassmorphism: rgba(255, 255, 255, 0.15);
  --shadow-neon: 0 0 30px rgba(255, 0, 128, 0.3), 0 0 60px rgba(0, 255, 255, 0.2);
  --shadow-light: 0 10px 40px rgba(0,0,0,0.1);
  --shadow-medium: 0 20px 60px rgba(0,0,0,0.15);
  --shadow-heavy: 0 30px 80px rgba(0,0,0,0.2);
}

/* Landing Page Container */
.landing-page {
  min-height: 100vh;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  overflow-x: hidden;
}

/* Header Spectaculaire */
.header {
  position: fixed;
  top: 0;
  width: 100%;
  z-index: 1000;
  background: linear-gradient(135deg, rgba(255, 8, 68, 0.95) 0%, rgba(255, 177, 153, 0.9) 25%, rgba(255, 107, 157, 0.95) 50%, rgba(196, 113, 237, 0.9) 75%, rgba(18, 194, 233, 0.95) 100%);
  backdrop-filter: blur(25px) saturate(180%);
  border-bottom: 2px solid rgba(255, 255, 255, 0.3);
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: var(--shadow-neon), inset 0 1px 0 rgba(255, 255, 255, 0.2);
  animation: headerGlow 3s ease-in-out infinite alternate;
}

@keyframes headerGlow {
  0% {
    box-shadow: 0 0 20px rgba(255, 0, 128, 0.4), 0 0 40px rgba(0, 255, 255, 0.3), inset 0 1px 0 rgba(255, 255, 255, 0.2);
  }
  100% {
    box-shadow: 0 0 40px rgba(255, 0, 128, 0.6), 0 0 80px rgba(0, 255, 255, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.3);
  }
}

.header.scrolled {
  background: linear-gradient(135deg, rgba(255, 8, 68, 0.98) 0%, rgba(255, 177, 153, 0.95) 25%, rgba(255, 107, 157, 0.98) 50%, rgba(196, 113, 237, 0.95) 75%, rgba(18, 194, 233, 0.98) 100%);
  backdrop-filter: blur(30px) saturate(200%);
  transform: translateY(-2px);
}

.nav-container {
  max-width: 1400px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1.2rem 2rem;
  position: relative;
}

/* Effets de particules flottantes */
.nav-container::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: 
    radial-gradient(circle at 20% 80%, rgba(255, 0, 128, 0.3) 0%, transparent 50%),
    radial-gradient(circle at 80% 20%, rgba(0, 255, 255, 0.3) 0%, transparent 50%),
    radial-gradient(circle at 40% 40%, rgba(255, 255, 0, 0.2) 0%, transparent 50%);
  animation: particleFloat 6s ease-in-out infinite alternate;
  pointer-events: none;
  z-index: -1;
}

@keyframes particleFloat {
  0% {
    opacity: 0.3;
    transform: translateY(0px) rotate(0deg);
  }
  100% {
    opacity: 0.6;
    transform: translateY(-10px) rotate(5deg);
  }
}

/* Logo Spectaculaire */
.logo {
  display: flex;
  align-items: center;
  gap: 0.8rem;
  font-size: 2.2rem;
  font-weight: 900;
  background: linear-gradient(45deg, #fff 0%, #ffff00 25%, #00ffff 50%, #ff0080 75%, #fff 100%);
  background-size: 400% 400%;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  animation: logoShimmer 2s ease-in-out infinite alternate;
  text-shadow: 0 0 30px rgba(255, 255, 255, 0.5);
  position: relative;
  cursor: pointer;
  transition: all 0.3s ease;
}

@keyframes logoShimmer {
  0% {
    background-position: 0% 50%;
    filter: hue-rotate(0deg);
  }
  100% {
    background-position: 100% 50%;
    filter: hue-rotate(90deg);
  }
}

.logo::before {
  content: '';
  position: absolute;
  inset: -5px;
  background: var(--primary-gradient);
  border-radius: 15px;
  opacity: 0;
  filter: blur(15px);
  transition: opacity 0.3s ease;
  z-index: -1;
}

.logo:hover::before {
  opacity: 0.7;
}

.logo i {
  background: linear-gradient(45deg, #ff0080 0%, #00ffff 50%, #ffff00 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  animation: iconSpin 3s linear infinite;
  filter: drop-shadow(0 0 10px rgba(255, 0, 128, 0.8));
}

@keyframes iconSpin {
  0% { transform: rotate(0deg) scale(1); }
  25% { transform: rotate(90deg) scale(1.1); }
  50% { transform: rotate(180deg) scale(1); }
  75% { transform: rotate(270deg) scale(1.1); }
  100% { transform: rotate(360deg) scale(1); }
}

/* Navigation Links Spectaculaires */
.nav-links {
  display: flex;
  list-style: none;
  gap: 2.5rem;
  align-items: center;
}

.nav-links a {
  text-decoration: none;
  color: white;
  font-weight: 700;
  font-size: 1.1rem;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  padding: 0.8rem 1.2rem;
  border-radius: 25px;
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  text-transform: uppercase;
  letter-spacing: 1px;
}

.nav-links a::before {
  content: '';
  position: absolute;
  inset: 0;
  background: var(--accent-gradient);
  border-radius: 25px;
  opacity: 0;
  transition: opacity 0.3s ease;
  z-index: -1;
}

.nav-links a::after {
  content: '';
  position: absolute;
  bottom: -8px;
  left: 50%;
  transform: translateX(-50%);
  width: 0;
  height: 4px;
  background: var(--secondary-gradient);
  transition: width 0.3s ease;
  border-radius: 2px;
  box-shadow: 0 0 15px rgba(255, 0, 128, 0.8);
}

.nav-links a:hover,
.nav-links a.active {
  transform: translateY(-3px) scale(1.05);
  color: white;
  text-shadow: 0 0 20px rgba(255, 255, 255, 0.8);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3), 0 0 50px rgba(255, 0, 128, 0.4);
}

.nav-links a:hover::before,
.nav-links a.active::before {
  opacity: 1;
}

.nav-links a:hover::after,
.nav-links a.active::after {
  width: 120%;
}

/* Actions Spectaculaires */
.nav-actions {
  display: flex;
  align-items: center;
  gap: 1.5rem;
}

.language-selector {
  display: flex;
  align-items: center;
  gap: 0.8rem;
  padding: 0.8rem 1.2rem;
  border-radius: 20px;
  cursor: pointer;
  transition: all 0.3s ease;
  background: rgba(255, 255, 255, 0.15);
  backdrop-filter: blur(15px);
  border: 2px solid rgba(255, 255, 255, 0.3);
  position: relative;
  overflow: hidden;
}

.language-selector::before {
  content: '';
  position: absolute;
  inset: 0;
  background: var(--primary-gradient);
  opacity: 0;
  transition: opacity 0.3s ease;
}

.language-selector:hover {
  transform: translateY(-2px);
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3), 0 0 30px rgba(0, 255, 255, 0.4);
}

.language-selector:hover::before {
  opacity: 0.8;
}

.language-selector span {
  color: white;
  font-weight: 700;
  position: relative;
  z-index: 1;
  text-shadow: 0 0 10px rgba(255, 255, 255, 0.8);
}

.flag-fr {
  width: 28px;
  height: 20px;
  background: linear-gradient(to bottom, #002395 33%, white 33%, white 66%, #ed2939 66%);
  border-radius: 4px;
  box-shadow: 0 0 15px rgba(255, 255, 255, 0.3);
  position: relative;
  z-index: 1;
}

/* Boutons Spectaculaires */
.btn-secondary, .btn-primary {
  padding: 1rem 2rem;
  border-radius: 50px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  border: none;
  font-size: 1rem;
  text-transform: uppercase;
  letter-spacing: 1px;
  position: relative;
  overflow: hidden;
}

.btn-secondary {
  background: rgba(255, 255, 255, 0.2);
  color: white;
  border: 2px solid rgba(255, 255, 255, 0.5);
  backdrop-filter: blur(15px);
}

.btn-secondary::before {
  content: '';
  position: absolute;
  inset: 0;
  background: var(--secondary-gradient);
  opacity: 0;
  transition: opacity 0.3s ease;
}

.btn-secondary:hover {
  transform: translateY(-4px) scale(1.05);
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3), 0 0 60px rgba(255, 255, 0, 0.4);
  text-shadow: 0 0 15px rgba(255, 255, 255, 1);
}

.btn-secondary:hover::before {
  opacity: 0.9;
}

.btn-secondary span {
  position: relative;
  z-index: 1;
}

.btn-primary {
  background: var(--accent-gradient);
  color: white;
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3);
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
  animation: buttonPulse 2s ease-in-out infinite;
}

@keyframes buttonPulse {
  0%, 100% {
    box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3), 0 0 30px rgba(255, 0, 128, 0.4);
  }
  50% {
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.4), 0 0 50px rgba(255, 0, 128, 0.6);
    transform: translateY(-2px);
  }
}

.btn-primary::before {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(45deg, #ff0080, #00ffff, #ffff00, #ff0080);
  background-size: 400% 400%;
  opacity: 0;
  transition: opacity 0.3s ease;
  animation: gradientShift 2s linear infinite;
}

@keyframes gradientShift {
  0% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}

.btn-primary:hover {
  transform: translateY(-5px) scale(1.08);
  box-shadow: 0 25px 60px rgba(0, 0, 0, 0.4), 0 0 80px rgba(0, 255, 255, 0.6);
}

.btn-primary:hover::before {
  opacity: 0.8;
}

.btn-primary span {
  position: relative;
  z-index: 1;
}

/* Mobile Menu Button Spectaculaire */
.mobile-menu-btn {
  display: none;
  background: var(--primary-gradient);
  border: none;
  font-size: 1.8rem;
  color: white;
  cursor: pointer;
  padding: 1rem;
  border-radius: 15px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
  transition: all 0.3s ease;
}

.mobile-menu-btn:hover {
  transform: rotate(90deg) scale(1.1);
  box-shadow: 0 15px 40px rgba(0, 0, 0, 0.4), 0 0 30px rgba(255, 0, 128, 0.6);
}

/* Hero Section */
.hero {
  min-height: 100vh;
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 25%, #4facfe 50%, #00f2fe 100%);
  background-size: 400% 400%;
  animation: gradientShift 8s ease infinite;
  position: relative;
  display: flex;
  align-items: center;
  padding-top: 80px;
}

@keyframes gradientShift {
  0% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}

.hero-container {
  max-width: 1400px;
  margin: 0 auto;
  padding: 2rem;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 4rem;
  align-items: center;
  min-height: 80vh;
}

.hero-content {
  z-index: 2;
}

.hero-title {
  font-size: 4rem;
  font-weight: 900;
  line-height: 1.1;
  color: white;
  margin-bottom: 2rem;
  text-shadow: 0 10px 30px rgba(0,0,0,0.3);
}

.gradient-text {
  background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.hero-description {
  font-size: 1.3rem;
  line-height: 1.6;
  color: rgba(255, 255, 255, 0.9);
  margin-bottom: 3rem;
  text-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.cta-button {
  display: inline-flex;
  align-items: center;
  gap: 1rem;
  padding: 1.2rem 3rem;
  background: linear-gradient(135deg, #ff6b9d 0%, #ff8e88 100%);
  color: white;
  border: none;
  border-radius: 60px;
  font-size: 1.2rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: var(--shadow-medium);
  text-transform: uppercase;
  letter-spacing: 1px;
}

.cta-button:hover {
  transform: translateY(-5px) scale(1.05);
  box-shadow: var(--shadow-heavy);
  background: linear-gradient(135deg, #ff5085 0%, #ff7575 100%);
}

/* Hero Visual */
.hero-visual {
  position: relative;
  display: flex;
  justify-content: center;
  align-items: center;
  height: 600px;
}

.main-circle {
  width: 400px;
  height: 400px;
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.25) 0%, rgba(255, 255, 255, 0.1) 100%);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 50%;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: var(--shadow-heavy);
  animation: float 6s ease-in-out infinite;
}

@keyframes float {
  0%, 100% { transform: translateY(0px) rotate(0deg); }
  50% { transform: translateY(-20px) rotate(5deg); }
}

.person-container {
  position: relative;
}

.person-image {
  width: 200px;
  height: 250px;
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.3) 0%, rgba(255, 255, 255, 0.1) 100%);
  backdrop-filter: blur(15px);
  border-radius: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.person-avatar {
  font-size: 4rem;
  color: rgba(255, 255, 255, 0.8);
  text-shadow: 0 5px 15px rgba(0,0,0,0.2);
}

.floating-interface {
  position: absolute;
  top: -50px;
  right: -100px;
  width: 280px;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border-radius: 15px;
  box-shadow: var(--shadow-medium);
  border: 1px solid rgba(255, 255, 255, 0.3);
  animation: slideIn 1s ease-out 0.5s both;
}

@keyframes slideIn {
  from {
    transform: translateX(100px);
    opacity: 0;
  }
  to {
    transform: translateX(0);
    opacity: 1;
  }
}

.interface-header {
  padding: 1rem;
  border-bottom: 1px solid rgba(0,0,0,0.1);
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.interface-dots {
  display: flex;
  gap: 0.5rem;
}

.dot {
  width: 12px;
  height: 12px;
  border-radius: 50%;
}

.dot.red { background: #ff5f57; }
.dot.yellow { background: #ffbd2e; }
.dot.green { background: #28ca42; }

.interface-title {
  font-size: 0.9rem;
  font-weight: 600;
  color: #4a5568;
}

.interface-content {
  padding: 1.5rem;
}

.article-preview {
  margin-bottom: 1rem;
}

.article-line {
  height: 8px;
  background: linear-gradient(90deg, #e2e8f0 0%, #cbd5e0 100%);
  border-radius: 4px;
  margin-bottom: 0.5rem;
}

.article-line.long { width: 100%; }
.article-line.medium { width: 75%; }
.article-line.short { width: 50%; }

.summary-box {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem;
  background: var(--success-gradient);
  border-radius: 10px;
  color: white;
}

.summary-icon {
  font-size: 1.5rem;
}

.summary-text {
  font-weight: 600;
}

/* Decorative Elements */
.decorative-elements {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
}

.floating-element {
  position: absolute;
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(10px);
  padding: 1rem;
  border-radius: 15px;
  box-shadow: var(--shadow-light);
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-weight: 600;
  color: #4a5568;
  border: 1px solid rgba(255, 255, 255, 0.3);
  animation: floatElement 4s ease-in-out infinite;
}

.element-1 {
  top: 10%;
  left: -20%;
  animation-delay: 0s;
  background: var(--accent-gradient);
  color: white;
}

.element-2 {
  bottom: 20%;
  right: -15%;
  animation-delay: 2s;
  background: var(--warning-gradient);
  color: white;
}

.element-3 {
  top: 60%;
  left: -25%;
  animation-delay: 4s;
  background: var(--success-gradient);
  color: white;
}

@keyframes floatElement {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-15px); }
}

.geometric-shapes {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
}

.shape {
  position: absolute;
  border-radius: 50%;
  animation: pulse 4s ease-in-out infinite;
}

.shape-1 {
  width: 80px;
  height: 80px;
  background: rgba(255, 107, 157, 0.3);
  top: 15%;
  left: 10%;
  animation-delay: 0s;
}

.shape-2 {
  width: 120px;
  height: 120px;
  background: rgba(79, 172, 254, 0.3);
  bottom: 10%;
  right: 15%;
  animation-delay: 1s;
}

.shape-3 {
  width: 60px;
  height: 60px;
  background: rgba(56, 239, 125, 0.3);
  top: 70%;
  left: 5%;
  animation-delay: 2s;
}

.shape-4 {
  width: 100px;
  height: 100px;
  background: rgba(255, 235, 59, 0.3);
  top: 30%;
  right: 5%;
  animation-delay: 3s;
}

@keyframes pulse {
  0%, 100% { transform: scale(1); opacity: 0.7; }
  50% { transform: scale(1.2); opacity: 0.4; }
}

/* Wave Bottom */
.wave-bottom {
  position: absolute;
  bottom: 0;
  left: 0;
  width: 100%;
  height: 100px;
  overflow: hidden;
  line-height: 0;
}

.wave-bottom svg {
  position: relative;
  display: block;
  width: calc(100% + 1.3px);
  height: 100px;
}

/* Bottom Badge */
.bottom-badge {
  position: fixed;
  bottom: 2rem;
  left: 2rem;
  z-index: 999;
}

.badge-content {
  background: var(--primary-gradient);
  color: white;
  padding: 1rem 1.5rem;
  border-radius: 50px;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-weight: 600;
  box-shadow: var(--shadow-medium);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

/* AOS Animations */
[data-aos] {
  opacity: 0;
  transform: translateY(30px);
  transition: all 0.8s cubic-bezier(0.4, 0, 0.2, 1);
}

[data-aos].aos-animate {
  opacity: 1;
  transform: translateY(0);
}

[data-aos="fade-right"] {
  transform: translateX(-30px);
}

[data-aos="fade-right"].aos-animate {
  transform: translateX(0);
}

[data-aos="fade-left"] {
  transform: translateX(30px);
}

[data-aos="fade-left"].aos-animate {
  transform: translateX(0);
}

/* Responsive Design */
@media (max-width: 1024px) {
  .hero-container {
    grid-template-columns: 1fr;
    text-align: center;
    gap: 2rem;
  }
  
  .hero-visual {
    height: 500px;
  }
  
  .main-circle {
    width: 350px;
    height: 350px;
  }
  
  .nav-container {
    padding: 1rem;
  }
  
  .logo {
    font-size: 2rem;
  }
}

@media (max-width: 768px) {
  .nav-links {
    display: none;
  }
  
  .mobile-menu-btn {
    display: block;
  }
  
  .hero-title {
    font-size: 3rem;
  }
  
  .hero-description {
    font-size: 1.1rem;
  }
  
  .main-circle {
    width: 300px;
    height: 300px;
  }
  
  .floating-interface {
    display: none;
  }
  
  .floating-element {
    display: none;
  }
  
  .nav-actions {
    gap: 1rem;
  }
  
  .btn-secondary, .btn-primary {
    padding: 0.8rem 1.5rem;
    font-size: 0.9rem;
  }
  
  .language-selector {
    padding: 0.6rem 1rem;
  }
}

@media (max-width: 480px) {
  .hero-container {
    padding: 1rem;
  }
  
  .hero-title {
    font-size: 2.5rem;
  }
  
  .cta-button {
    padding: 1rem 2rem;
    font-size: 1rem;
  }
  
  .main-circle {
    width: 250px;
    height: 250px;
  }
  
  .bottom-badge {
    left: 1rem;
    right: 1rem;
    bottom: 1rem;
  }
  
  .badge-content {
    justify-content: center;
    text-align: center;
  }
  
  .nav-container {
    padding: 1rem;
  }
  
  .logo {
    font-size: 1.8rem;
  }
  
  .btn-secondary, .btn-primary {
    padding: 0.7rem 1.2rem;
    font-size: 0.8rem;
  }
  
  .language-selector {
    padding: 0.5rem 0.8rem;
  }
}

/* Animations d'entrée pour la navbar */
@keyframes fadeInDown {
  from {
    opacity: 0;
    transform: translateY(-30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.header {
  animation: fadeInDown 1s ease-out;
}

/* Effet de brillance sur les éléments interactifs */
@keyframes shine {
  0% {
    background-position: -200px 0;
  }
  100% {
    background-position: 200px 0;
  }
}

.nav-links a:hover::before,
.btn-primary:hover::before {
  background: linear-gradient(
    90deg,
    transparent,
    rgba(255, 255, 255, 0.4),
    transparent
  );
  background-size: 200px 100%;
  animation: shine 1.5s infinite;
}
</style>