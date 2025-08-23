(function () {
    const root = document.documentElement;
    const themeToggle = document.getElementById('themeToggle');
    const overlay = document.getElementById('loadingOverlay');
    const form = document.getElementById('uploadForm');
    const fileInput = document.getElementById('fileInput');
    const browseButton = document.getElementById('browseButton');
    const clearButton = document.getElementById('clearButton');
    const submitButton = document.getElementById('submitButton');
    const dropzone = document.getElementById('dropzone');
    const preview = document.getElementById('imagePreview');
    const previewImg = document.getElementById('previewImg');

    function setTheme(theme) {
        root.setAttribute('data-theme', theme);
        try { localStorage.setItem('theme', theme); } catch (e) {}
        if (themeToggle) {
            themeToggle.setAttribute('aria-pressed', theme === 'dark' ? 'true' : 'false');
            themeToggle.querySelector('.icon').textContent = theme === 'dark' ? '🌞' : '🌙';
        }
    }

    // Initialize theme
    try {
        const saved = localStorage.getItem('theme');
        if (saved) setTheme(saved);
        else if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) setTheme('dark');
    } catch (e) {}

    themeToggle && themeToggle.addEventListener('click', function () {
        const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
        setTheme(next);
    });

    function showOverlay() {
        if (!overlay) return;
        overlay.hidden = false;
        overlay.setAttribute('aria-hidden', 'false');
        overlay.setAttribute('aria-busy', 'true');
    }
    function hideOverlay() {
        if (!overlay) return;
        overlay.hidden = true;
        overlay.setAttribute('aria-hidden', 'true');
        overlay.setAttribute('aria-busy', 'false');
    }

    function enableSubmit(enabled) {
        if (!submitButton) return;
        submitButton.disabled = !enabled;
    }

    function updatePreview(file) {
        if (!file || !preview || !previewImg) return;
        const reader = new FileReader();
        reader.onload = function (e) {
            previewImg.src = e.target.result;
            preview.hidden = false;
            clearButton.hidden = false;
        };
        reader.readAsDataURL(file);
    }

    browseButton && browseButton.addEventListener('click', function () {
        fileInput && fileInput.click();
    });

    clearButton && clearButton.addEventListener('click', function () {
        if (!fileInput) return;
        fileInput.value = '';
        preview && (preview.hidden = true);
        clearButton.hidden = true;
        enableSubmit(false);
    });

    fileInput && fileInput.addEventListener('change', function () {
        const file = fileInput.files && fileInput.files[0];
        if (file) {
            updatePreview(file);
            enableSubmit(true);
        } else {
            enableSubmit(false);
        }
    });

    if (dropzone) {
        ['dragenter', 'dragover'].forEach(evt => dropzone.addEventListener(evt, function (e) {
            e.preventDefault(); e.stopPropagation();
            dropzone.classList.add('dragover');
        }));
        ['dragleave', 'drop'].forEach(evt => dropzone.addEventListener(evt, function (e) {
            e.preventDefault(); e.stopPropagation();
            dropzone.classList.remove('dragover');
        }));
        dropzone.addEventListener('drop', function (e) {
            const dt = e.dataTransfer;
            if (dt && dt.files && dt.files[0] && fileInput) {
                fileInput.files = dt.files;
                updatePreview(dt.files[0]);
                enableSubmit(true);
            }
        });
        dropzone.addEventListener('keydown', function (e) {
            if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault(); fileInput && fileInput.click();
            }
        });
    }

    form && form.addEventListener('submit', function () {
        showOverlay();
        setTimeout(hideOverlay, 8000); // safety timeout in case navigation fails
    });
})();