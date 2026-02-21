// Listen for messages from popup
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
    if (request.action === 'fillPassword') {
        fillPasswordFields(request.passwordId, request.vaultUrl);
    }
});

// Fill password fields on the page
async function fillPasswordFields(passwordId, vaultUrl) {
    try {
        // Find password and username fields
        const usernameField = document.querySelector('input[type="text"][name*="user"], input[type="text"][name*="email"], input[type="email"]');
        const passwordField = document.querySelector('input[type="password"]');
        
        if (!passwordField) {
            showNotification('No password field found on this page', 'error');
            return;
        }
        
        // Fetch password data (this would need proper authentication)
        showNotification('Password auto-fill feature requires master password verification', 'info');
        
        // In a real implementation, you would:
        // 1. Verify master password
        // 2. Fetch decrypted password from vault
        // 3. Fill the fields
        // 4. Optionally auto-submit the form
        
    } catch (error) {
        showNotification('Error filling password', 'error');
    }
}

// Show notification on page
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 20px;
        background: ${type === 'error' ? '#dc3545' : type === 'success' ? '#28a745' : '#667eea'};
        color: white;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
        z-index: 999999;
        font-family: 'Segoe UI', sans-serif;
        font-size: 14px;
        animation: slideIn 0.3s ease;
    `;
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

// Add CSS animations
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from { transform: translateX(400px); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    @keyframes slideOut {
        from { transform: translateX(0); opacity: 1; }
        to { transform: translateX(400px); opacity: 0; }
    }
`;
document.head.appendChild(style);
