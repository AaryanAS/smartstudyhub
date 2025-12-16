// Service Worker for Smart Study Hub
// This enables offline functionality by caching assets and API responses

const CACHE_NAME = 'smart-study-hub-v1';
const urlsToCache = [
    '/',
    '/static/css/style.css',
    '/static/js/main.js',
    '/study-materials',
    '/quizzes',
    '/discussions',
    '/career-guidance'
];

// Install event - cache static assets
self.addEventListener('install', (event) => {
    console.log('Service Worker: Installing...');
    event.waitUntil(
        caches.open(CACHE_NAME)
            .then((cache) => {
                console.log('Service Worker: Caching files');
                return cache.addAll(urlsToCache);
            })
            .then(() => self.skipWaiting())
    );
});

// Activate event - clean up old caches
self.addEventListener('activate', (event) => {
    console.log('Service Worker: Activating...');
    event.waitUntil(
        caches.keys().then((cacheNames) => {
            return Promise.all(
                cacheNames.map((cache) => {
                    if (cache !== CACHE_NAME) {
                        console.log('Service Worker: Clearing old cache');
                        return caches.delete(cache);
                    }
                })
            );
        })
    );
    return self.clients.claim();
});

// Fetch event - serve from cache when offline
self.addEventListener('fetch', (event) => {
    event.respondWith(
        caches.match(event.request)
            .then((response) => {
                // Return cached version or fetch from network
                if (response) {
                    return response;
                }
                
                return fetch(event.request).then((response) => {
                    // Check if valid response
                    if (!response || response.status !== 200 || response.type !== 'basic') {
                        return response;
                    }
                    
                    // Clone the response
                    const responseToCache = response.clone();
                    
                    // Add to cache
                    caches.open(CACHE_NAME)
                        .then((cache) => {
                            cache.put(event.request, responseToCache);
                        });
                    
                    return response;
                }).catch(() => {
                    // Return offline page if available
                    return caches.match('/');
                });
            })
    );
});

// Background sync for offline actions
self.addEventListener('sync', (event) => {
    console.log('Service Worker: Background sync', event.tag);
    
    if (event.tag === 'sync-discussions') {
        event.waitUntil(syncDiscussions());
    }
    
    if (event.tag === 'sync-quiz-results') {
        event.waitUntil(syncQuizResults());
    }
});

// Sync pending discussions when back online
async function syncDiscussions() {
    try {
        const db = await openIndexedDB();
        const pendingDiscussions = await getPendingDiscussions(db);
        
        for (const discussion of pendingDiscussions) {
            await fetch('/api/discussions', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(discussion)
            });
        }
        
        await clearPendingDiscussions(db);
        console.log('Service Worker: Synced discussions');
    } catch (error) {
        console.error('Service Worker: Sync failed', error);
    }
}

// Sync quiz results
async function syncQuizResults() {
    try {
        const db = await openIndexedDB();
        const pendingResults = await getPendingQuizResults(db);
        
        for (const result of pendingResults) {
            await fetch('/api/quiz-results', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(result)
            });
        }
        
        await clearPendingQuizResults(db);
        console.log('Service Worker: Synced quiz results');
    } catch (error) {
        console.error('Service Worker: Sync failed', error);
    }
}

// IndexedDB helper functions
function openIndexedDB() {
    return new Promise((resolve, reject) => {
        const request = indexedDB.open('SmartStudyHubDB', 1);
        request.onsuccess = () => resolve(request.result);
        request.onerror = () => reject(request.error);
    });
}

function getPendingDiscussions(db) {
    return new Promise((resolve, reject) => {
        const transaction = db.transaction(['pendingDiscussions'], 'readonly');
        const store = transaction.objectStore('pendingDiscussions');
        const request = store.getAll();
        request.onsuccess = () => resolve(request.result);
        request.onerror = () => reject(request.error);
    });
}

function clearPendingDiscussions(db) {
    return new Promise((resolve, reject) => {
        const transaction = db.transaction(['pendingDiscussions'], 'readwrite');
        const store = transaction.objectStore('pendingDiscussions');
        const request = store.clear();
        request.onsuccess = () => resolve();
        request.onerror = () => reject(request.error);
    });
}

function getPendingQuizResults(db) {
    return new Promise((resolve, reject) => {
        const transaction = db.transaction(['pendingQuizResults'], 'readonly');
        const store = transaction.objectStore('pendingQuizResults');
        const request = store.getAll();
        request.onsuccess = () => resolve(request.result);
        request.onerror = () => reject(request.error);
    });
}

function clearPendingQuizResults(db) {
    return new Promise((resolve, reject) => {
        const transaction = db.transaction(['pendingQuizResults'], 'readwrite');
        const store = transaction.objectStore('pendingQuizResults');
        const request = store.clear();
        request.onsuccess = () => resolve();
        request.onerror = () => reject(request.error);
    });
}

// Push notification event
self.addEventListener('push', (event) => {
    const options = {
        body: event.data ? event.data.text() : 'New update available!',
        icon: '/static/images/logo.png',
        badge: '/static/images/badge.png',
        vibrate: [200, 100, 200]
    };
    
    event.waitUntil(
        self.registration.showNotification('Smart Study Hub', options)
    );
});

// Notification click event
self.addEventListener('notificationclick', (event) => {
    event.notification.close();
    
    event.waitUntil(
        clients.openWindow('/')
    );
});
