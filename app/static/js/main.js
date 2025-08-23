// ♻️ EcoSort AI - Modern JavaScript Functionality

class EcoSortApp {
    constructor() {
        this.init();
        this.bindEvents();
        this.userStats = this.loadUserStats();
    }

    init() {
        this.elements = {
            uploadArea: document.querySelector('.upload-area'),
            fileInput: document.querySelector('.file-input'),
            imagePreview: document.querySelector('.image-preview'),
            previewImage: document.querySelector('.preview-image'),
            classifyBtn: document.querySelector('.classify-btn'),
            resultsSection: document.querySelector('.results-section'),
            loadingSection: document.querySelector('.loading'),
            themeToggle: document.querySelector('.theme-toggle'),
            header: document.querySelector('.header')
        };

        this.initTheme();
        this.initScrollEffects();
    }

    bindEvents() {
        // File upload events
        if (this.elements.uploadArea) {
            this.elements.uploadArea.addEventListener('dragover', (e) => this.handleDragOver(e));
            this.elements.uploadArea.addEventListener('dragleave', (e) => this.handleDragLeave(e));
            this.elements.uploadArea.addEventListener('drop', (e) => this.handleDrop(e));
            this.elements.uploadArea.addEventListener('click', () => this.elements.fileInput?.click());
        }

        if (this.elements.fileInput) {
            this.elements.fileInput.addEventListener('change', (e) => this.handleFileSelect(e));
        }

        // Theme toggle
        if (this.elements.themeToggle) {
            this.elements.themeToggle.addEventListener('click', () => this.toggleTheme());
        }

        // Form submission
        const form = document.querySelector('form');
        if (form) {
            form.addEventListener('submit', (e) => this.handleFormSubmit(e));
        }

        // Window events
        window.addEventListener('scroll', () => this.handleScroll());
        window.addEventListener('resize', () => this.handleResize());
    }

    // Drag and Drop functionality
    handleDragOver(e) {
        e.preventDefault();
        this.elements.uploadArea.classList.add('dragover');
    }

    handleDragLeave(e) {
        e.preventDefault();
        this.elements.uploadArea.classList.remove('dragover');
    }

    handleDrop(e) {
        e.preventDefault();
        this.elements.uploadArea.classList.remove('dragover');
        
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            this.processFile(files[0]);
        }
    }

    handleFileSelect(e) {
        const file = e.target.files[0];
        if (file) {
            this.processFile(file);
        }
    }

    processFile(file) {
        // Validate file type
        if (!file.type.startsWith('image/')) {
            this.showNotification('Please select a valid image file', 'error');
            return;
        }

        // Validate file size (max 5MB)
        if (file.size > 5 * 1024 * 1024) {
            this.showNotification('File size must be less than 5MB', 'error');
            return;
        }

        // Show preview
        this.showImagePreview(file);
        
        // Enable classify button
        if (this.elements.classifyBtn) {
            this.elements.classifyBtn.disabled = false;
            this.elements.classifyBtn.classList.add('btn-ready');
        }
    }

    showImagePreview(file) {
        const reader = new FileReader();
        reader.onload = (e) => {
            if (this.elements.previewImage) {
                this.elements.previewImage.src = e.target.result;
                this.elements.previewImage.alt = file.name;
            }
            
            if (this.elements.imagePreview) {
                this.elements.imagePreview.style.display = 'block';
                this.animateElement(this.elements.imagePreview, 'fadeIn');
            }

            // Update upload area
            this.updateUploadArea(file.name);
        };
        reader.readAsDataURL(file);
    }

    updateUploadArea(fileName) {
        const uploadText = this.elements.uploadArea?.querySelector('.upload-text');
        const uploadSubtext = this.elements.uploadArea?.querySelector('.upload-subtext');
        
        if (uploadText) uploadText.textContent = 'Image Ready for Classification';
        if (uploadSubtext) uploadSubtext.textContent = fileName;
        
        this.elements.uploadArea?.classList.add('file-selected');
    }

    // Form submission and AI classification
    async handleFormSubmit(e) {
        e.preventDefault();
        
        if (!this.elements.fileInput?.files[0]) {
            this.showNotification('Please select an image first', 'warning');
            return;
        }

        this.showLoading();
        
        try {
            const formData = new FormData(e.target);
            const response = await fetch('/', {
                method: 'POST',
                body: formData
            });
            
            const result = await response.text();
            
            // Parse the response to extract prediction data
            const parser = new DOMParser();
            const doc = parser.parseFromString(result, 'text/html');
            const predictionElement = doc.querySelector('[data-prediction]');
            
            if (predictionElement) {
                const prediction = predictionElement.dataset.prediction;
                const harmData = JSON.parse(predictionElement.dataset.harm || '{}');
                
                this.displayResults(prediction, harmData);
                this.updateUserStats(prediction, harmData);
            } else {
                // Fallback for demo purposes
                this.simulateClassification();
            }
            
        } catch (error) {
            console.error('Classification error:', error);
            this.showNotification('Classification failed. Please try again.', 'error');
        } finally {
            this.hideLoading();
        }
    }

    // Demo simulation for development
    simulateClassification() {
        const categories = ['Plastic', 'Glass', 'Organic', 'Metal', 'Paper', 'E-Waste'];
        const harmScores = {
            'Plastic': { decomposition: '400 years', eco_score: 9, advice: 'Recycle at collection center' },
            'Glass': { decomposition: '1M years', eco_score: 8, advice: 'Reuse bottles' },
            'Organic': { decomposition: '2 weeks', eco_score: 2, advice: 'Compost it' },
            'Metal': { decomposition: '50 years', eco_score: 7, advice: 'Recycle scrap' },
            'Paper': { decomposition: '2-6 weeks', eco_score: 3, advice: 'Recycle or reuse' },
            'E-Waste': { decomposition: '1000 years', eco_score: 10, advice: 'Dispose at e-waste bins' }
        };
        
        const randomCategory = categories[Math.floor(Math.random() * categories.length)];
        const harmData = harmScores[randomCategory];
        
        setTimeout(() => {
            this.displayResults(randomCategory, harmData);
            this.updateUserStats(randomCategory, harmData);
        }, 2000);
    }

    showLoading() {
        if (this.elements.loadingSection) {
            this.elements.loadingSection.style.display = 'block';
            this.animateElement(this.elements.loadingSection, 'fadeIn');
        }
        
        if (this.elements.resultsSection) {
            this.elements.resultsSection.style.display = 'none';
        }
    }

    hideLoading() {
        if (this.elements.loadingSection) {
            this.elements.loadingSection.style.display = 'none';
        }
    }

    // Results display with animations
    displayResults(prediction, harmData) {
        this.hideLoading();
        
        if (!this.elements.resultsSection) return;
        
        // Update result content
        this.updateResultContent(prediction, harmData);
        
        // Show results with animation
        this.elements.resultsSection.style.display = 'block';
        this.animateElement(this.elements.resultsSection, 'slideInUp');
        
        // Scroll to results
        setTimeout(() => {
            this.elements.resultsSection.scrollIntoView({ 
                behavior: 'smooth', 
                block: 'start' 
            });
        }, 300);
    }

    updateResultContent(prediction, harmData) {
        // Update category
        const categoryElement = document.querySelector('.result-category');
        if (categoryElement) {
            categoryElement.textContent = prediction;
            categoryElement.className = `result-category category-${prediction.toLowerCase()}`;
        }

        // Update decomposition time
        const decompositionElement = document.querySelector('.decomposition-value');
        if (decompositionElement) {
            decompositionElement.textContent = harmData.decomposition;
        }

        // Update eco score
        const ecoScoreElement = document.querySelector('.score-value');
        const scoreCircle = document.querySelector('.score-circle');
        if (ecoScoreElement && scoreCircle) {
            ecoScoreElement.textContent = `${harmData.eco_score}/10`;
            scoreCircle.style.setProperty('--score', harmData.eco_score);
            this.animateScore(harmData.eco_score);
        }

        // Update advice
        const adviceElement = document.querySelector('.advice-text');
        if (adviceElement) {
            adviceElement.textContent = harmData.advice;
        }

        // Update impact icons
        this.updateImpactIcons(prediction);
    }

    updateImpactIcons(category) {
        const iconMap = {
            'Plastic': '🏭',
            'Glass': '🍶',
            'Organic': '🌱',
            'Metal': '⚙️',
            'Paper': '📄',
            'E-Waste': '💻'
        };

        const impactIcon = document.querySelector('.impact-icon');
        if (impactIcon) {
            impactIcon.textContent = iconMap[category] || '♻️';
            impactIcon.className = `impact-icon category-${category.toLowerCase()}`;
        }
    }

    animateScore(score) {
        const scoreElement = document.querySelector('.score-value');
        if (!scoreElement) return;

        let currentScore = 0;
        const increment = score / 30; // 30 frames animation
        
        const animate = () => {
            currentScore += increment;
            if (currentScore >= score) {
                currentScore = score;
                scoreElement.textContent = `${score}/10`;
                return;
            }
            
            scoreElement.textContent = `${Math.floor(currentScore)}/10`;
            requestAnimationFrame(animate);
        };
        
        animate();
    }

    // Gamification system
    updateUserStats(category, harmData) {
        this.userStats.totalClassifications++;
        this.userStats.ecoPoints += this.calculatePoints(harmData.eco_score);
        
        // Update category stats
        if (!this.userStats.categories[category]) {
            this.userStats.categories[category] = 0;
        }
        this.userStats.categories[category]++;
        
        // Check for badges
        const newBadge = this.checkForBadges();
        
        // Save stats
        this.saveUserStats();
        
        // Display gamification
        this.displayGamification(newBadge);
    }

    calculatePoints(ecoScore) {
        // Higher eco score = more environmental harm = more points for proper disposal
        return Math.max(10, ecoScore * 5);
    }

    checkForBadges() {
        const badges = [
            { name: 'Eco Beginner', requirement: 1, icon: '🌱' },
            { name: 'Eco Enthusiast', requirement: 10, icon: '🌿' },
            { name: 'Eco Warrior', requirement: 50, icon: '🌳' },
            { name: 'Eco Hero', requirement: 100, icon: '🌍' }
        ];

        for (let badge of badges.reverse()) {
            if (this.userStats.totalClassifications >= badge.requirement && 
                !this.userStats.badges.includes(badge.name)) {
                this.userStats.badges.push(badge.name);
                return badge;
            }
        }
        return null;
    }

    displayGamification(newBadge) {
        const gamificationSection = document.querySelector('.gamification');
        if (!gamificationSection) return;

        // Update points
        const pointsElement = document.querySelector('.points-earned');
        if (pointsElement) {
            pointsElement.textContent = `+${this.calculatePoints(9)} Eco Points`;
        }

        // Show new badge if earned
        if (newBadge) {
            const badgeElement = document.querySelector('.badge-earned');
            if (badgeElement) {
                badgeElement.innerHTML = `
                    <span>${newBadge.icon}</span>
                    <span>New Badge: ${newBadge.name}!</span>
                `;
                badgeElement.style.display = 'inline-flex';
                this.animateElement(badgeElement, 'pulse');
            }
        }

        // Show gamification section
        gamificationSection.style.display = 'block';
        this.animateElement(gamificationSection, 'slideInUp');
    }

    // User stats persistence
    loadUserStats() {
        const defaultStats = {
            totalClassifications: 0,
            ecoPoints: 0,
            categories: {},
            badges: []
        };
        
        try {
            const saved = localStorage.getItem('ecosort-stats');
            return saved ? { ...defaultStats, ...JSON.parse(saved) } : defaultStats;
        } catch {
            return defaultStats;
        }
    }

    saveUserStats() {
        try {
            localStorage.setItem('ecosort-stats', JSON.stringify(this.userStats));
        } catch (error) {
            console.warn('Could not save user stats:', error);
        }
    }

    // Theme management
    initTheme() {
        const savedTheme = localStorage.getItem('ecosort-theme') || 'light';
        document.documentElement.setAttribute('data-theme', savedTheme);
        this.updateThemeIcon(savedTheme);
    }

    toggleTheme() {
        const currentTheme = document.documentElement.getAttribute('data-theme');
        const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
        
        document.documentElement.setAttribute('data-theme', newTheme);
        localStorage.setItem('ecosort-theme', newTheme);
        this.updateThemeIcon(newTheme);
        
        // Add transition effect
        document.body.style.transition = 'background-color 0.3s ease, color 0.3s ease';
        setTimeout(() => {
            document.body.style.transition = '';
        }, 300);
    }

    updateThemeIcon(theme) {
        const themeToggle = this.elements.themeToggle;
        if (themeToggle) {
            themeToggle.innerHTML = theme === 'dark' ? '☀️' : '🌙';
            themeToggle.setAttribute('aria-label', `Switch to ${theme === 'dark' ? 'light' : 'dark'} theme`);
        }
    }

    // Scroll effects
    initScrollEffects() {
        this.handleScroll(); // Initial call
    }

    handleScroll() {
        const scrolled = window.scrollY > 50;
        
        if (this.elements.header) {
            this.elements.header.classList.toggle('scrolled', scrolled);
        }

        // Parallax effect for hero section
        const hero = document.querySelector('.hero');
        if (hero) {
            const scrolled = window.pageYOffset;
            const rate = scrolled * -0.5;
            hero.style.transform = `translateY(${rate}px)`;
        }

        // Reveal animations for elements
        this.revealOnScroll();
    }

    revealOnScroll() {
        const elements = document.querySelectorAll('[data-reveal]');
        
        elements.forEach(element => {
            const elementTop = element.getBoundingClientRect().top;
            const elementVisible = 150;
            
            if (elementTop < window.innerHeight - elementVisible) {
                element.classList.add('revealed');
            }
        });
    }

    handleResize() {
        // Handle responsive adjustments
        this.updateLayout();
    }

    updateLayout() {
        // Mobile menu toggle logic could go here
        const isMobile = window.innerWidth < 768;
        document.body.classList.toggle('mobile', isMobile);
    }

    // Utility functions
    animateElement(element, animationClass) {
        element.classList.add(animationClass);
        element.addEventListener('animationend', () => {
            element.classList.remove(animationClass);
        }, { once: true });
    }

    showNotification(message, type = 'info') {
        // Create notification element
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.innerHTML = `
            <span class="notification-message">${message}</span>
            <button class="notification-close">&times;</button>
        `;

        // Add to page
        document.body.appendChild(notification);

        // Auto remove after 5 seconds
        setTimeout(() => {
            this.removeNotification(notification);
        }, 5000);

        // Close button
        notification.querySelector('.notification-close').addEventListener('click', () => {
            this.removeNotification(notification);
        });
    }

    removeNotification(notification) {
        notification.classList.add('notification-exit');
        setTimeout(() => {
            if (notification.parentNode) {
                notification.parentNode.removeChild(notification);
            }
        }, 300);
    }
}

// Initialize app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new EcoSortApp();
});

// Add notification styles dynamically
const notificationStyles = `
    .notification {
        position: fixed;
        top: 20px;
        right: 20px;
        background: white;
        padding: 1rem 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        display: flex;
        align-items: center;
        gap: 1rem;
        z-index: 1000;
        animation: slideInRight 0.3s ease;
        max-width: 400px;
    }

    .notification-error {
        border-left: 4px solid #ef4444;
    }

    .notification-warning {
        border-left: 4px solid #f59e0b;
    }

    .notification-success {
        border-left: 4px solid #10b981;
    }

    .notification-info {
        border-left: 4px solid #3b82f6;
    }

    .notification-close {
        background: none;
        border: none;
        font-size: 1.5rem;
        cursor: pointer;
        opacity: 0.5;
        transition: opacity 0.2s;
    }

    .notification-close:hover {
        opacity: 1;
    }

    .notification-exit {
        animation: slideOutRight 0.3s ease forwards;
    }

    @keyframes slideInRight {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }

    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }

    @media (max-width: 480px) {
        .notification {
            left: 10px;
            right: 10px;
            max-width: none;
        }
    }
`;

// Inject notification styles
const styleSheet = document.createElement('style');
styleSheet.textContent = notificationStyles;
document.head.appendChild(styleSheet);