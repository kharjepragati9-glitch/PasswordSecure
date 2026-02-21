// Background service worker for the extension

// Listen for extension installation
chrome.runtime.onInstalled.addListener(() => {
    console.log('Secure Vault Extension installed');
});

// Listen for messages from content scripts or popup
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
    if (request.action === 'checkVaultConnection') {
        checkVaultConnection().then(sendResponse);
        return true; // Keep message channel open for async response
    }
});

// Check if vault is accessible
async function checkVaultConnection() {
    try {
        const response = await fetch('http://127.0.0.1:8080/dashboard/', {
            credentials: 'include'
        });
        return { connected: response.ok };
    } catch (error) {
        return { connected: false };
    }
}

// Update extension icon based on connection status
async function updateIcon() {
    const { connected } = await checkVaultConnection();
    
    chrome.action.setBadgeText({
        text: connected ? '✓' : '✗'
    });
    
    chrome.action.setBadgeBackgroundColor({
        color: connected ? '#28a745' : '#dc3545'
    });
}

// Check connection every 5 minutes
setInterval(updateIcon, 5 * 60 * 1000);
updateIcon(); // Initial check
