// PhishHunt Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // URL form validation
    const urlForm = document.getElementById('urlForm');
    if (urlForm) {
        urlForm.addEventListener('submit', function(e) {
            const urlInput = document.getElementById('url');
            const url = urlInput.value.trim();
            
            if (!url) {
                e.preventDefault();
                showAlert('Please enter a URL to analyze.', 'danger');
                return;
            }
            
            // Basic URL validation
            try {
                new URL(url.startsWith('http') ? url : 'https://' + url);
            } catch (error) {
                e.preventDefault();
                showAlert('Please enter a valid URL.', 'danger');
                return;
            }
            
            // Show loading state
            const submitBtn = document.getElementById('analyzeBtn');
            if (submitBtn) {
                submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Analyzing...';
                submitBtn.disabled = true;
            }
        });
    }

    // Auto-focus URL input
    const urlInput = document.getElementById('url');
    if (urlInput) {
        urlInput.focus();
    }

    // Add fade-in animation to cards
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        
        setTimeout(() => {
            card.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, index * 100);
    });
});

// Show alert function
function showAlert(message, type = 'info') {
    const alertContainer = document.querySelector('.container');
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    if (alertContainer) {
        alertContainer.insertBefore(alertDiv, alertContainer.firstChild);
        
        // Auto-dismiss after 5 seconds
        setTimeout(() => {
            if (alertDiv.parentNode) {
                alertDiv.remove();
            }
        }, 5000);
    }
}

// Copy to clipboard function
function copyToClipboard(text) {
    if (navigator.clipboard) {
        navigator.clipboard.writeText(text).then(() => {
            showAlert('Copied to clipboard!', 'success');
        }).catch(() => {
            fallbackCopyToClipboard(text);
        });
    } else {
        fallbackCopyToClipboard(text);
    }
}

function fallbackCopyToClipboard(text) {
    const textArea = document.createElement('textarea');
    textArea.value = text;
    textArea.style.position = 'fixed';
    textArea.style.left = '-999999px';
    textArea.style.top = '-999999px';
    document.body.appendChild(textArea);
    textArea.focus();
    textArea.select();
    
    try {
        document.execCommand('copy');
        showAlert('Copied to clipboard!', 'success');
    } catch (err) {
        showAlert('Failed to copy to clipboard', 'danger');
    }
    
    document.body.removeChild(textArea);
}

// API functions
async function analyzeUrlAPI(url) {
    try {
        const response = await fetch('/api/analyze', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ url: url })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error analyzing URL:', error);
        throw error;
    }
}

async function batchAnalyzeAPI(urls) {
    try {
        const response = await fetch('/api/batch', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ urls: urls })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error batch analyzing URLs:', error);
        throw error;
    }
}

// Risk level color mapping
function getRiskLevelColor(riskLevel) {
    const colors = {
        'SAFE': 'success',
        'LOW': 'primary',
        'MEDIUM': 'warning',
        'HIGH': 'danger',
        'CRITICAL': 'dark'
    };
    return colors[riskLevel] || 'secondary';
}

// Format risk score for display
function formatRiskScore(score) {
    return Math.round(score);
}

// Format timestamp for display
function formatTimestamp(timestamp) {
    const date = new Date(timestamp);
    return date.toLocaleString();
}

// Create risk level badge
function createRiskBadge(riskLevel) {
    const color = getRiskLevelColor(riskLevel);
    return `<span class="badge bg-${color}">${riskLevel}</span>`;
}

// Create progress bar
function createProgressBar(score, max = 100) {
    const percentage = Math.min((score / max) * 100, 100);
    let colorClass = 'bg-success';
    
    if (score >= 80) colorClass = 'bg-danger';
    else if (score >= 60) colorClass = 'bg-warning';
    else if (score >= 40) colorClass = 'bg-info';
    else if (score >= 20) colorClass = 'bg-primary';
    
    return `
        <div class="progress" style="height: 25px;">
            <div class="progress-bar ${colorClass}" 
                 role="progressbar" 
                 style="width: ${percentage}%"
                 aria-valuenow="${score}" 
                 aria-valuemin="0" 
                 aria-valuemax="${max}">
                ${score}%
            </div>
        </div>
    `;
}

// Smooth scroll to element
function smoothScrollTo(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.scrollIntoView({
            behavior: 'smooth',
            block: 'start'
        });
    }
}

// Debounce function for search
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// URL validation
function isValidUrl(string) {
    try {
        new URL(string);
        return true;
    } catch (_) {
        return false;
    }
}

// Normalize URL
function normalizeUrl(url) {
    if (!url.startsWith('http://') && !url.startsWith('https://')) {
        return 'https://' + url;
    }
    return url;
}

// Export functions for global use
window.PhishHunt = {
    showAlert,
    copyToClipboard,
    analyzeUrlAPI,
    batchAnalyzeAPI,
    getRiskLevelColor,
    formatRiskScore,
    formatTimestamp,
    createRiskBadge,
    createProgressBar,
    smoothScrollTo,
    debounce,
    isValidUrl,
    normalizeUrl
};

