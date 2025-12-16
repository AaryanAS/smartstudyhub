// Main JavaScript file for Smart Study Hub

// Register Service Worker for offline functionality
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        navigator.serviceWorker.register('/static/js/sw.js')
            .then(registration => {
                console.log('Service Worker registered successfully:', registration.scope);
            })
            .catch(error => {
                console.log('Service Worker registration failed:', error);
            });
    });
}

// Check online/offline status
function updateOnlineStatus() {
    const statusElement = document.getElementById('connection-status');
    if (statusElement) {
        if (navigator.onLine) {
            statusElement.textContent = 'Online';
            statusElement.classList.remove('offline');
        } else {
            statusElement.textContent = 'Offline';
            statusElement.classList.add('offline');
        }
    }
}

// Listen for online/offline events
window.addEventListener('online', updateOnlineStatus);
window.addEventListener('offline', updateOnlineStatus);

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    updateOnlineStatus();
    initializeMobileMenu();
});

// Mobile menu toggle
function initializeMobileMenu() {
    const hamburger = document.querySelector('.hamburger');
    const navMenu = document.querySelector('.nav-menu');
    
    if (hamburger && navMenu) {
        hamburger.addEventListener('click', () => {
            navMenu.classList.toggle('active');
        });
    }
}

// Local storage helper functions
const LocalStorage = {
    // Save data to local storage
    save: function(key, data) {
        try {
            localStorage.setItem(key, JSON.stringify(data));
            return true;
        } catch (error) {
            console.error('Error saving to localStorage:', error);
            return false;
        }
    },
    
    // Get data from local storage
    get: function(key) {
        try {
            const data = localStorage.getItem(key);
            return data ? JSON.parse(data) : null;
        } catch (error) {
            console.error('Error reading from localStorage:', error);
            return null;
        }
    },
    
    // Remove data from local storage
    remove: function(key) {
        try {
            localStorage.removeItem(key);
            return true;
        } catch (error) {
            console.error('Error removing from localStorage:', error);
            return false;
        }
    },
    
    // Clear all data
    clear: function() {
        try {
            localStorage.clear();
            return true;
        } catch (error) {
            console.error('Error clearing localStorage:', error);
            return false;
        }
    }
};

// IndexedDB helper for offline data storage
const OfflineDB = {
    dbName: 'SmartStudyHubDB',
    version: 1,
    db: null,
    
    // Initialize database
    init: function() {
        return new Promise((resolve, reject) => {
            const request = indexedDB.open(this.dbName, this.version);
            
            request.onerror = () => {
                reject('Database failed to open');
            };
            
            request.onsuccess = () => {
                this.db = request.result;
                resolve(this.db);
            };
            
            request.onupgradeneeded = (e) => {
                const db = e.target.result;
                
                // Create object stores
                if (!db.objectStoreNames.contains('materials')) {
                    db.createObjectStore('materials', { keyPath: 'id' });
                }
                
                if (!db.objectStoreNames.contains('quizzes')) {
                    db.createObjectStore('quizzes', { keyPath: 'id' });
                }
                
                if (!db.objectStoreNames.contains('discussions')) {
                    db.createObjectStore('discussions', { keyPath: 'id' });
                }
            };
        });
    },
    
    // Save data to store
    save: function(storeName, data) {
        return new Promise((resolve, reject) => {
            const transaction = this.db.transaction([storeName], 'readwrite');
            const store = transaction.objectStore(storeName);
            const request = store.put(data);
            
            request.onsuccess = () => resolve(true);
            request.onerror = () => reject('Failed to save data');
        });
    },
    
    // Get all data from store
    getAll: function(storeName) {
        return new Promise((resolve, reject) => {
            const transaction = this.db.transaction([storeName], 'readonly');
            const store = transaction.objectStore(storeName);
            const request = store.getAll();
            
            request.onsuccess = () => resolve(request.result);
            request.onerror = () => reject('Failed to get data');
        });
    },
    
    // Get single item by id
    get: function(storeName, id) {
        return new Promise((resolve, reject) => {
            const transaction = this.db.transaction([storeName], 'readonly');
            const store = transaction.objectStore(storeName);
            const request = store.get(id);
            
            request.onsuccess = () => resolve(request.result);
            request.onerror = () => reject('Failed to get data');
        });
    }
};

// Initialize IndexedDB on page load
OfflineDB.init().catch(error => {
    console.error('IndexedDB initialization failed:', error);
});

// Utility function to handle fetch with offline fallback
async function fetchWithFallback(url, options = {}) {
    try {
        if (navigator.onLine) {
            const response = await fetch(url, options);
            return response;
        } else {
            throw new Error('Device is offline');
        }
    } catch (error) {
        console.log('Fetch failed, using offline data:', error);
        // Return cached data or offline fallback
        return null;
    }
}

// Show notification
function showNotification(message, type = 'info') {
    // Check if browser supports notifications
    if ('Notification' in window && Notification.permission === 'granted') {
        new Notification('Smart Study Hub', {
            body: message,
            icon: '/static/images/logo.png'
        });
    }
    
    // Also show in-page notification
    console.log(`[${type.toUpperCase()}] ${message}`);
}

// Request notification permission
function requestNotificationPermission() {
    if ('Notification' in window && Notification.permission === 'default') {
        Notification.requestPermission();
    }
}

// Call on page load for logged-in users
if (document.body.classList.contains('logged-in')) {
    requestNotificationPermission();
}

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth'
            });
        }
    });
});
