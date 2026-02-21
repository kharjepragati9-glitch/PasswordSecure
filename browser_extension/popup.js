const VAULT_URL = 'http://127.0.0.1:8080';

// Check connection status
async function checkConnection() {
    const statusEl = document.getElementById('status');
    try {
        const response = await fetch(`${VAULT_URL}/dashboard/`, {
            credentials: 'include'
        });
        
        if (response.ok) {
            statusEl.className = 'status connected';
            statusEl.innerHTML = '<i class="fas fa-check-circle"></i> Connected to Secure Vault';
            loadPasswords();
        } else {
            statusEl.className = 'status disconnected';
            statusEl.innerHTML = '<i class="fas fa-exclamation-circle"></i> Please log in to Secure Vault';
        }
    } catch (error) {
        statusEl.className = 'status disconnected';
        statusEl.innerHTML = '<i class="fas fa-times-circle"></i> Cannot connect to Secure Vault';
    }
}

// Load passwords for current site
async function loadPasswords() {
    const listEl = document.getElementById('passwordList');
    
    try {
        // Get current tab URL
        const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
        const url = new URL(tab.url);
        const domain = url.hostname;
        
        // Fetch passwords from vault
        const response = await fetch(`${VAULT_URL}/passwords/`, {
            credentials: 'include'
        });
        
        if (!response.ok) {
            listEl.innerHTML = '<div class="empty-state"><i class="fas fa-lock"></i><p>Please log in to view passwords</p></div>';
            return;
        }
        
        const html = await response.text();
        const parser = new DOMParser();
        const doc = parser.parseFromString(html, 'text/html');
        
        // Extract password data from the page
        const passwords = [];
        const passwordCards = doc.querySelectorAll('[data-website]');
        
        passwordCards.forEach(card => {
            const website = card.getAttribute('data-website');
            const username = card.getAttribute('data-username');
            const id = card.getAttribute('data-id');
            
            if (website.toLowerCase().includes(domain.toLowerCase()) || 
                domain.toLowerCase().includes(website.toLowerCase())) {
                passwords.push({ website, username, id });
            }
        });
        
        if (passwords.length === 0) {
            listEl.innerHTML = `<div class="empty-state"><i class="fas fa-search"></i><p>No passwords found for ${domain}</p></div>`;
        } else {
            listEl.innerHTML = passwords.map(pwd => `
                <div class="password-item" onclick="fillPassword(${pwd.id})">
                    <div class="website"><i class="fas fa-globe"></i> ${pwd.website}</div>
                    <div class="username"><i class="fas fa-user"></i> ${pwd.username}</div>
                </div>
            `).join('');
        }
    } catch (error) {
        listEl.innerHTML = '<div class="empty-state"><i class="fas fa-exclamation-triangle"></i><p>Error loading passwords</p></div>';
    }
}

// Fill password into page
async function fillPassword(passwordId) {
    try {
        // Send message to content script to fill the password
        const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
        chrome.tabs.sendMessage(tab.id, {
            action: 'fillPassword',
            passwordId: passwordId,
            vaultUrl: VAULT_URL
        });
        
        // Close popup
        window.close();
    } catch (error) {
        console.error('Error filling password:', error);
    }
}

// Open vault in new tab
function openVault() {
    chrome.tabs.create({ url: VAULT_URL });
}

// Refresh passwords
function refreshPasswords() {
    checkConnection();
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    checkConnection();
});
