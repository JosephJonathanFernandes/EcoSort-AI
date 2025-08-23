// Main JavaScript for Waste-to-Eco application

document.addEventListener('DOMContentLoaded', function() {
    // Handle file upload preview
    const uploadInput = document.getElementById('waste-image');
    const previewContainer = document.getElementById('image-preview-container');
    const previewImage = document.getElementById('image-preview');
    
    if (uploadInput) {
        uploadInput.addEventListener('change', function() {
            if (this.files && this.files[0]) {
                const reader = new FileReader();
                
                reader.onload = function(e) {
                    previewImage.src = e.target.result;
                    previewContainer.style.display = 'block';
                }
                
                reader.readAsDataURL(this.files[0]);
            }
        });
    }
    
    // Handle upload form submission
    const uploadForm = document.getElementById('upload-form');
    const resultCard = document.querySelector('.result-card');
    
    if (uploadForm) {
        uploadForm.addEventListener('submit', function(e) {
            // Form will be handled by Flask backend
            // This is just for any additional client-side handling
            console.log('Form submitted');
        });
    }
    
    // Add active class to current nav item
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-link');
    
    navLinks.forEach(link => {
        const linkPath = link.getAttribute('href');
        if (currentPath === linkPath) {
            link.classList.add('active');
        }
    });
    
    // Initialize tooltips if Bootstrap is available
    if (typeof bootstrap !== 'undefined' && bootstrap.Tooltip) {
        const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
        tooltipTriggerList.map(function (tooltipTriggerEl) {
            return new bootstrap.Tooltip(tooltipTriggerEl);
        });
    }
});