// ============================================
// DHA Cloud Portal - JavaScript
// Based on Figma Design: Test MCP
// ============================================

document.addEventListener('DOMContentLoaded', function() {
    // Initialize the application
    initNavigation();
    initSearch();
});

// ============================================
// Navigation
// ============================================
function initNavigation() {
    const navItems = document.querySelectorAll('.nav-item');
    
    navItems.forEach(item => {
        item.addEventListener('click', function(e) {
            // Remove active class from all items
            navItems.forEach(nav => nav.classList.remove('active'));
            
            // Add active class to clicked item
            if (!this.querySelector('.fa-external-link-alt') && 
                !this.querySelector('.fa-plus') &&
Selector('.fa-chevron-down')) {
                this.classList.add('active');
            }
        });
    });
}

// ============================================
// Search Functionality
// ============================================
function initSearch() {
    const searchInput = document.querySelector('.search-box input');
    
    if (searchInput) {
        searchInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                performSearch(this.value);
            }
        });
    }
}

function performSearch(query) {
    if (query.trim()) {
        console.log('Searching for:', query);
        showNotification(`Searching for: ${query}`);
    }
}

// ============================================
// Modal Functions - Match Figma Design
// ============================================
function showCreateProjectModal() {
    const modal = createModal('Create Project', `
        <form id="createProjectForm">
            <div class="form-group">
                <label>Project Name</label>
                <input type="text" placeholder="Enter project name" required>
            </div>
            <div class="form-group">
                <label>Description</label>
                <textarea placeholder="Enter project description"></textarea>
            </div>
            <div class="form-group">
                <label>Organization</label>
                <select>
                    <option>Coredge.io</option>
                </select>
            </div>
            <div class="form-actions">
                <button type="button" class="btn btn-secondary" onclick="closeModal()">Cancel</button>
                <button type="submit" class="btn btn-primary">Create Project</button>
            </div>
        </form>
    `);
    
    document.body.appendChild(modal);
    
    document.getElementById('createProjectForm').addEventListener('submit', (e) => {
        e.preventDefault();
        showNotification('Project created successfully!');
        closeModal();
    });
}

function showCreateVPCModal() {
    const modal = createModal('Create VPC', `
        <form id="createVPCForm">
            <div class="form-group">
                <label>VPC Name</label>
                <input type="text" placeholder="Enter VPC name" required>
            </div>
            <div class="form-group">
                <label>IP Range (CIDR)</label>
                <input type="text" placeholder="e.g., 10.0.0.0/16" required>
            </div>
            <div class="form-group">
                <label>Region</label>
                <select>
                    <option>Limuru</option>
                    <option>Mumbai</option>
                    <option>Singapore</option>
                </select>
            </div>
            <div class="form-actions">
                <button type="button" class="btn btn-secondary" onclick="closeModal()">Cancel</button>
                <button type="submit" class="btn btn-primary">Create VPC</button>
            </div>
        </form>
    `);
    
    document.body.appendChild(modal);
    
    document.getElementById('createVPCForm').addEventListener('submit', (e) => {
        e.preventDefault();
        showNotification('VPC created successfully!');
        closeModal();
    });
}

function showCreateSubnetModal() {
    const modal = createModal('Create Subnet', `
        <form id="createSubnetForm">
            <div class="form-group">
                <label>Subnet Name</label>
                <input type="text" placeholder="Enter subnet name" required>
            </div>
            <div class="form-group">
                <label>IP Range (CIDR)</label>
                <input type="text" placeholder="e.g., 10.0.1.0/24" required>
            </div>
            <div class="form-group">
                <label>Availability Zone</label>
                <select>
                    <option>Limuru Zone A</option>
                    <option>Limuru Zone B</option>
                </select>
            </div>
            <div class="form-actions">
                <button type="button" class="btn btn-secondary" onclick="closeModal()">Cancel</button>
                <button type="submit" class="btn btn-primary">Create Subnet</button>
            </div>
        </form>
    `);
    
    document.body.appendChild(modal);
    
    document.getElementById('createSubnetForm').addEventListener('submit', (e) => {
        e.preventDefault();
        showNotification('Subnet created successfully!');
        closeModal();
    });
}

function showCreateDNSModal() {
    const modal = createModal('Create DNS', `
        <form id="createDNSForm">
            <div class="form-group">
                <label>DNS Zone Name</label>
                <input type="text" placeholder="Enter DNS zone name" required>
            </div>
            <div class="form-group">
                <label>Domain Name</label>
                <input type="text" placeholder="e.g., example.com" required>
            </div>
            <div class="form-actions">
                <button type="button" class="btn btn-secondary" onclick="closeModal()">Cancel</button>
                <button type="submit" class="btn btn-primary">Create DNS</button>
            </div>
        </form>
    `);
    
    document.body.appendChild(modal);
    
    document.getElementById('createDNSForm').addEventListener('submit', (e) => {
        e.preventDefault();
        showNotification('DNS Zone created successfully!');
        closeModal();
    });
}

function skipStep3() {
    showNotification('Step 3 skipped - You can complete this later');
}

function createModal(title, content) {
    const overlay = document.createElement('div');
    overlay.className = 'modal-overlay';
    overlay.id = 'modalOverlay';
    overlay.onclick = function(e) {
        if (e.target === overlay) closeModal();
    };
    
    const modal = document.createElement('div');
    modal.className = 'modal';
    
    modal.innerHTML = `
        <div class="modal-header">
            <h3>${title}</h3>
            <button class="modal-close" onclick="closeModal()">
                <i class="fas fa-times"></i>
            </button>
        </div>
        <div class="modal-body">
            ${content}
        </div>
    `;
    
    overlay.appendChild(modal);
    return overlay;
}

function closeModal() {
    const modal = document.getElementById('modalOverlay');
    if (modal) {
        modal.remove();
    }
}

// Make functions available globally
window.showCreateProjectModal = showCreateProjectModal;
window.showCreateVPCModal = showCreateVPCModal;
window.showCreateSubnetModal = showCreateSubnetModal;
window.showCreateDNSModal = showCreateDNSModal;
window.skipStep3 = skipStep3;
window.closeModal = closeModal;

// ============================================
// Notifications
// ============================================
function showNotification(message) {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = 'notification';
    notification.innerHTML = `
        <i class="fas fa-check-circle"></i>
        <span>${message}</span>
    `;
    
    document.body.appendChild(notification);
    
    // Auto remove after 3 seconds
    setTimeout(() => {
        notification.style.animation = 'fadeOut 0.3s';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}
