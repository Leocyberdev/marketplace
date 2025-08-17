// Main JavaScript functionality for the marketplace

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips if Bootstrap is loaded
    if (typeof bootstrap !== 'undefined') {
        var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
        var tooltipList = tooltipTriggerList.map(function(tooltipTriggerEl) {
            return new bootstrap.Tooltip(tooltipTriggerEl);
        });
    }
    
    // Initialize other components
    initSearchEnhancements();
    initFormValidation();
    initProductFilters();
    initAdminFeatures();
});

// Search enhancements
function initSearchEnhancements() {
    const searchInput = document.querySelector('input[name="q"]');
    if (searchInput) {
        // Add search suggestions (simple implementation)
        searchInput.addEventListener('input', function() {
            const query = this.value.trim().toLowerCase();
            if (query.length > 2) {
                // In a real app, this would fetch suggestions from server
                console.log('Searching for:', query);
            }
        });
        
        // Add search shortcuts
        searchInput.addEventListener('keydown', function(e) {
            if (e.key === 'Enter' && e.ctrlKey) {
                // Ctrl+Enter for advanced search (could open modal)
                e.preventDefault();
                console.log('Advanced search triggered');
            }
        });
    }
}

// Form validation enhancements
function initFormValidation() {
    const forms = document.querySelectorAll('form[data-validate="true"]');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!form.checkValidity()) {
                e.preventDefault();
                e.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });
    
    // Price input validation
    const priceInputs = document.querySelectorAll('input[type="number"][name*="price"]');
    priceInputs.forEach(input => {
        input.addEventListener('blur', function() {
            const value = parseFloat(this.value);
            if (value && value < 0) {
                this.setCustomValidity('O preço deve ser positivo');
            } else {
                this.setCustomValidity('');
            }
        });
    });
    
    // URL validation for affiliate links
    const urlInputs = document.querySelectorAll('input[type="url"]');
    urlInputs.forEach(input => {
        input.addEventListener('blur', function() {
            const value = this.value.trim();
            if (value && !isValidUrl(value)) {
                this.setCustomValidity('Por favor, insira uma URL válida');
            } else {
                this.setCustomValidity('');
            }
        });
    });
}

// Product filters functionality
function initProductFilters() {
    // Price range slider (if implemented)
    const priceRangeInputs = document.querySelectorAll('input[name="min_price"], input[name="max_price"]');
    priceRangeInputs.forEach(input => {
        input.addEventListener('change', function() {
            const minPrice = document.querySelector('input[name="min_price"]');
            const maxPrice = document.querySelector('input[name="max_price"]');
            
            if (minPrice && maxPrice && minPrice.value && maxPrice.value) {
                if (parseFloat(minPrice.value) > parseFloat(maxPrice.value)) {
                    showAlert('O preço mínimo não pode ser maior que o máximo', 'warning');
                    minPrice.value = '';
                }
            }
        });
    });
    
    // Category filter with counter
    const categorySelect = document.querySelector('select[name="category_id"]');
    if (categorySelect) {
        categorySelect.addEventListener('change', function() {
            // Could show loading state here
            const selectedOption = this.options[this.selectedIndex];
            if (selectedOption.value) {
                console.log('Category changed to:', selectedOption.text);
            }
        });
    }
}

// Admin-specific features
function initAdminFeatures() {
    if (!isAdminPage()) return;
    
    // Confirm delete actions
    const deleteLinks = document.querySelectorAll('a[href*="delete"], button[data-action="delete"]');
    deleteLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            if (!confirm('Tem certeza que deseja excluir este item?')) {
                e.preventDefault();
            }
        });
    });
    
    // Scraping form enhancements
    const scrapingForms = document.querySelectorAll('form[action*="scraping"]');
    scrapingForms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const submitBtn = form.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.innerHTML = '<span class="spinner me-2"></span>Processando...';
                submitBtn.disabled = true;
            }
        });
    });
    
    // Auto-refresh for scraping status (could be implemented)
    const scrapingStatusElements = document.querySelectorAll('[data-scraping-status]');
    if (scrapingStatusElements.length > 0) {
        // Could implement periodic status checking here
        console.log('Scraping status elements found:', scrapingStatusElements.length);
    }
}

// Utility functions
function isValidUrl(string) {
    try {
        new URL(string);
        return true;
    } catch (_) {
        return false;
    }
}

function isAdminPage() {
    return window.location.pathname.includes('/admin');
}

function showAlert(message, type = 'info') {
    const alertContainer = document.querySelector('.container');
    if (alertContainer) {
        const alert = document.createElement('div');
        alert.className = `alert alert-${type} alert-dismissible fade show`;
        alert.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        alertContainer.insertBefore(alert, alertContainer.firstChild);
        
        // Auto dismiss after 5 seconds
        setTimeout(() => {
            if (alert.parentNode) {
                alert.remove();
            }
        }, 5000);
    }
}

// Product view toggle functionality
function toggleProductView(viewType) {
    const productsGrid = document.getElementById('products-grid');
    const productCards = document.querySelectorAll('.product-card');
    
    if (viewType === 'list') {
        productsGrid.className = 'row';
        productsGrid.querySelectorAll('> div').forEach(div => {
            div.className = 'col-12 mb-3';
        });
        productCards.forEach(card => {
            card.classList.add('flex-row');
        });
    } else {
        productsGrid.className = 'row';
        productsGrid.querySelectorAll('> div').forEach(div => {
            div.className = 'col-lg-4 col-md-6 mb-4';
        });
        productCards.forEach(card => {
            card.classList.remove('flex-row');
        });
    }
}

// Search with loading state
function searchWithLoading(form) {
    const submitBtn = form.querySelector('button[type="submit"]');
    const originalText = submitBtn.innerHTML;
    
    submitBtn.innerHTML = '<span class="spinner me-2"></span>Buscando...';
    submitBtn.disabled = true;
    
    // Re-enable after form submission
    setTimeout(() => {
        submitBtn.innerHTML = originalText;
        submitBtn.disabled = false;
    }, 2000);
}

// Format price display
function formatPrice(price) {
    return new Intl.NumberFormat('pt-BR', {
        style: 'currency',
        currency: 'BRL'
    }).format(price);
}

// Highlight search terms in results
function highlightSearchTerms(text, searchTerms) {
    if (!searchTerms) return text;
    
    const terms = searchTerms.toLowerCase().split(' ');
    let highlightedText = text;
    
    terms.forEach(term => {
        if (term.length > 2) {
            const regex = new RegExp(`(${term})`, 'gi');
            highlightedText = highlightedText.replace(regex, '<span class="search-highlight">$1</span>');
        }
    });
    
    return highlightedText;
}

// Copy to clipboard functionality
function copyToClipboard(text) {
    if (navigator.clipboard) {
        navigator.clipboard.writeText(text).then(() => {
            showAlert('Copiado para a área de transferência!', 'success');
        });
    } else {
        // Fallback for older browsers
        const textArea = document.createElement('textarea');
        textArea.value = text;
        document.body.appendChild(textArea);
        textArea.select();
        document.execCommand('copy');
        document.body.removeChild(textArea);
        showAlert('Copiado para a área de transferência!', 'success');
    }
}

// Image lazy loading (simple implementation)
function initLazyLoading() {
    const images = document.querySelectorAll('img[data-src]');
    
    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src;
                    img.removeAttribute('data-src');
                    imageObserver.unobserve(img);
                }
            });
        });
        
        images.forEach(img => imageObserver.observe(img));
    } else {
        // Fallback for browsers without IntersectionObserver
        images.forEach(img => {
            img.src = img.dataset.src;
            img.removeAttribute('data-src');
        });
    }
}

// Export functions for use in other scripts
window.MarketplaceUtils = {
    toggleProductView,
    searchWithLoading,
    formatPrice,
    highlightSearchTerms,
    copyToClipboard,
    showAlert,
    isValidUrl
};
