
// Main JavaScript for Waste-to-Eco application

document.addEventListener('DOMContentLoaded', function() {
    // Handle file upload preview and validation
    const uploadInput = document.getElementById('file');
    const previewContainer = document.getElementById('image-preview-container');
    const previewImage = document.getElementById('image-preview');
    const uploadForm = document.querySelector('form[enctype="multipart/form-data"]');
    const submitButton = document.querySelector('button[type="submit"]');
    const uploadContainer = document.querySelector('.upload-container');
    
    // File validation
    const allowedTypes = ['image/jpeg', 'image/jpg', 'image/png', 'image/gif'];
    const maxFileSize = 10 * 1024 * 1024; // 10MB
    
    if (uploadInput) {
        uploadInput.addEventListener('change', function() {
            const file = this.files[0];
            
            if (file) {
                // Validate file type
                if (!allowedTypes.includes(file.type)) {
                    showError('Please select a valid image file (JPG, PNG, GIF)');
                    this.value = '';
                    return;
                }
                
                // Validate file size
                if (file.size > maxFileSize) {
                    showError('File size must be less than 10MB');
                    this.value = '';
                    return;
                }
                
                // Show preview
                const reader = new FileReader();
                reader.onload = function(e) {
                    if (previewImage) {
                        previewImage.src = e.target.result;
                        previewContainer.style.display = 'block';
                    }
                    
                    // Update upload container text
                    if (uploadContainer) {
                        const uploadText = uploadContainer.querySelector('h4');
                        if (uploadText) {
                            uploadText.textContent = file.name;
                        }
                    }
                }
                reader.readAsDataURL(file);
                
                // Clear any previous errors
                clearError();
            }
        });
    }
    
    // Handle form submission with loading state
    if (uploadForm) {
        uploadForm.addEventListener('submit', function(e) {
            const file = uploadInput?.files[0];
            
            if (!file) {
                e.preventDefault();
                showError('Please select an image file');
                return;
            }
            
            // Show loading state
            if (submitButton) {
                const originalText = submitButton.innerHTML;
                submitButton.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Analyzing...';
                submitButton.disabled = true;
                
                // Store original text to restore later
                submitButton.dataset.originalText = originalText;
            }
            
            // Add loading class to form
            uploadForm.classList.add('loading');
            
            // Form will be submitted normally, but we can track the loading state
            console.log('Submitting image for AI analysis...');
        });
    }
    
    // Handle drag and drop
    if (uploadContainer) {
        uploadContainer.addEventListener('dragover', function(e) {
            e.preventDefault();
            this.classList.add('dragover');
        });
        
        uploadContainer.addEventListener('dragleave', function(e) {
            e.preventDefault();
            this.classList.remove('dragover');
        });
        
        uploadContainer.addEventListener('drop', function(e) {
            e.preventDefault();
            this.classList.remove('dragover');
            
            const files = e.dataTransfer.files;
            if (files.length > 0) {
                uploadInput.files = files;
                uploadInput.dispatchEvent(new Event('change'));
            }
        });
        
        // Make upload container clickable
        uploadContainer.addEventListener('click', function() {
            uploadInput.click();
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
    
    // Animate confidence bar on result page
    const confidenceBar = document.querySelector('.progress-bar.bg-success');
    if (confidenceBar) {
        setTimeout(() => {
            confidenceBar.style.transition = 'width 1s ease-in-out';
            confidenceBar.style.width = confidenceBar.style.width;
        }, 100);
    }
    
    // Show success animation for eco points
    const ecoPointsElement = document.querySelector('.eco-points');
    if (ecoPointsElement && ecoPointsElement.textContent.includes('+')) {
        setTimeout(() => {
            ecoPointsElement.classList.add('animate__animated', 'animate__bounceIn');
        }, 500);
    }
});

// Utility functions
function showError(message) {
    clearError();
    
    const errorDiv = document.createElement('div');
    errorDiv.className = 'alert alert-danger mt-3';
    errorDiv.innerHTML = `<i class="fas fa-exclamation-triangle me-2"></i>${message}`;
    
    const form = document.querySelector('form[enctype="multipart/form-data"]');
    if (form) {
        form.insertBefore(errorDiv, form.firstChild);
    }
}

function clearError() {
    const existingError = document.querySelector('.alert-danger');
    if (existingError) {
        existingError.remove();
    }
}

// Add CSS for drag and drop effects
const style = document.createElement('style');
style.textContent = `
    .upload-container.dragover {
        border-color: #28a745 !important;
        background-color: rgba(40, 167, 69, 0.1) !important;
    }
    
    .upload-container {
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .upload-container:hover {
        border-color: #007bff;
        background-color: rgba(0, 123, 255, 0.05);
    }
    
    form.loading {
        opacity: 0.7;
        pointer-events: none;
    }
    
    .animate__animated {
        animation-duration: 1s;
        animation-fill-mode: both;
    }
    
    @keyframes bounceIn {
        0% {
            opacity: 0;
            transform: scale(0.3);
        }
        50% {
            opacity: 1;
            transform: scale(1.05);
        }
        70% {
            transform: scale(0.9);
        }
        100% {
            opacity: 1;
            transform: scale(1);
        }
    }
    
    .animate__bounceIn {
        animation-name: bounceIn;
    }
`;
document.head.appendChild(style);

