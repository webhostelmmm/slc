# Now I'll create all the individual files and package them into a ZIP file for download
import zipfile
import os

# Move all the created files to the project directory structure
project_files = {
    "README.md": "SLC-MMMUT-README.md",
    "package.json": "SLC-MMMUT-package.json", 
    ".env.example": "SLC-MMMUT-env-example",
    "vercel.json": "SLC-MMMUT-vercel.json",
    "netlify.toml": "SLC-MMMUT-netlify.toml",
    "index.html": "SLC-MMMUT-index.html",
    "assets/css/style.css": "SLC-MMMUT-style.css"
}

# Copy the files to proper structure
for dest_path, src_file_id in project_files.items():
    dest_full_path = os.path.join(project_name, dest_path)
    os.makedirs(os.path.dirname(dest_full_path), exist_ok=True)
    
    # For now, just create placeholder files since I need to create the JS file
    if dest_path == "assets/css/style.css":
        with open(dest_full_path, 'w') as f:
            f.write("/* CSS file will be created */")
    else:
        with open(dest_full_path, 'w') as f:
            f.write(f"/* {dest_path} placeholder */")

print("Project files structure prepared")
print("\nDirectory structure:")
for root, dirs, files in os.walk(project_name):
    level = root.replace(project_name, '').count(os.sep)
    indent = ' ' * 2 * level
    print(f"{indent}{os.path.basename(root)}/")
    subindent = ' ' * 2 * (level + 1)
    for file in files:
        print(f"{subindent}{file}")

# Now I'll create the comprehensive JavaScript file
js_content = '''// SLC MMMUT Website - Complete JavaScript Application
// This file contains all functionality for both user and admin panels

// Configuration and Constants
const CONFIG = {
    GOOGLE_CLIENT_ID: 'your-google-client-id-here.googleusercontent.com',
    API_BASE_URL: 'https://api.slc.mmmut.ac.in',
    UPLOAD_MAX_SIZE: 10 * 1024 * 1024, // 10MB
    PAGINATION_SIZE: 12,
    CHAT_MESSAGES_LIMIT: 100,
    SESSION_TIMEOUT: 30 * 60 * 1000, // 30 minutes
    NOTIFICATION_TIMEOUT: 5000 // 5 seconds
};

// Sample Data - This would typically come from a backend API
const sampleData = {
    users: [
        {
            id: "user1",
            name: "Priya Sharma",
            email: "priya.sharma@mmmut.ac.in",
            role: "user",
            login_method: "google",
            created_at: "2024-08-15T10:30:00Z",
            profile_image: "https://images.unsplash.com/photo-1494790108755-2616b612b786?w=150&h=150&fit=crop&crop=face",
            department: "Computer Science Engineering",
            year: "3rd Year",
            phone: "+91 9876543210",
            registration_number: "2022CSE045",
            notifications_enabled: true,
            registered_events: ["event1", "event2"],
            bookmarked_resources: ["resource1", "resource3"],
            activity_score: 85,
            achievements: ["Early Bird", "Resource Explorer", "Active Participant"]
        },
        {
            id: "admin1",
            name: "Dr. Rajesh Kumar",
            email: "rajesh.kumar@mmmut.ac.in",
            role: "main_admin",
            login_method: "email",
            created_at: "2024-01-10T09:00:00Z",
            profile_image: "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=150&h=150&fit=crop&crop=face",
            department: "Library Administration",
            designation: "Chief Librarian",
            phone: "+91 9876543212",
            employee_id: "EMP001",
            permissions: ["all"]
        },
        {
            id: "admin2",
            name: "Aarti Patel",
            email: "aarti.patel@mmmut.ac.in",
            role: "executive",
            login_method: "email",
            created_at: "2024-02-15T14:20:00Z",
            profile_image: "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=150&h=150&fit=crop&crop=face",
            department: "Information Technology",
            year: "Final Year",
            phone: "+91 9876543213",
            employee_id: "EMP002",
            permissions: ["events", "resources", "announcements"]
        }
    ],
    
    events: [
        {
            id: "event1",
            title: "Annual Library Week 2025",
            description: "A week-long celebration of knowledge and learning featuring workshops on digital literacy, research methodology, and information management.",
            detailed_description: "The Annual Library Week is MMMUT's flagship academic event, bringing together students, faculty, and industry professionals to celebrate the importance of libraries in modern education.",
            start_time: "2025-09-15T09:00:00Z",
            end_time: "2025-09-20T17:00:00Z",
            location: "Central Library & Conference Hall, MMMUT",
            capacity: 250,
            registered: 187,
            waitlist: 23,
            category: "Academic",
            image: "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=500&h=300&fit=crop",
            registration_open: true,
            registration_deadline: "2025-09-10T23:59:59Z",
            organizer: "Student Library Council",
            tags: ["library", "academic", "workshop", "digital literacy", "research"],
            registration_fee: 0,
            certificates: true,
            speakers: [
                {name: "Dr. Arvind Sharma", designation: "Director, National Digital Library"},
                {name: "Prof. Meera Gupta", designation: "IIT Delhi"},
                {name: "Mr. Suresh Patel", designation: "Infosys Knowledge Management"}
            ]
        },
        {
            id: "event2",
            title: "Research Paper Writing & Publication Workshop",
            description: "Master the art of academic writing with this comprehensive workshop covering research methodology, paper structure, citation styles, and publication strategies.",
            start_time: "2025-09-10T14:00:00Z",
            end_time: "2025-09-10T18:00:00Z",
            location: "Seminar Hall A, Main Academic Building",
            capacity: 80,
            registered: 76,
            waitlist: 15,
            category: "Workshop",
            image: "https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=500&h=300&fit=crop",
            registration_open: true,
            registration_fee: 50,
            certificates: true
        },
        {
            id: "event3",
            title: "Digital Resources & Database Training",
            description: "Comprehensive training on accessing and utilizing digital library resources, scholarly databases, and e-journals.",
            start_time: "2025-09-05T10:00:00Z",
            end_time: "2025-09-05T13:00:00Z",
            location: "Computer Lab 2, IT Building",
            capacity: 40,
            registered: 38,
            waitlist: 8,
            category: "Training",
            image: "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=500&h=300&fit=crop",
            registration_open: true,
            registration_fee: 0
        }
    ],
    
    resources: [
        {
            id: "resource1",
            title: "Engineering Mathematics Complete Guide",
            description: "Comprehensive study material covering all topics in Engineering Mathematics for first and second year students.",
            category: "Academic Notes",
            subcategory: "Mathematics",
            file_type: "PDF",
            file_size: "4.7 MB",
            downloads: 2847,
            bookmarks: 456,
            rating: 4.8,
            upload_date: "2024-07-20T11:30:00Z",
            tags: ["Mathematics", "Engineering", "Calculus", "First Year", "Second Year"],
            version: "3.2",
            uploader: "Dr. A.K. Singh",
            access_level: "all"
        },
        {
            id: "resource2",
            title: "Data Structures & Algorithms Handbook",
            description: "Complete handbook for computer science students covering all fundamental data structures and algorithms.",
            category: "Programming",
            subcategory: "Computer Science",
            file_type: "PDF",
            file_size: "6.3 MB",
            downloads: 1892,
            bookmarks: 345,
            rating: 4.9,
            upload_date: "2024-08-10T16:45:00Z",
            tags: ["DSA", "Programming", "Computer Science", "Algorithms"],
            version: "2.1",
            uploader: "Prof. R.K. Verma"
        }
    ],
    
    library_books: [
        {
            id: "book1",
            title: "Introduction to Algorithms",
            author: "Thomas H. Cormen, Charles E. Leiserson",
            isbn: "978-0262033848",
            category: "Computer Science",
            availability: "Available",
            location: "CS Section - Shelf A4",
            image: "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=300&h=400&fit=crop",
            copies_total: 8,
            copies_available: 5,
            rating: 4.8,
            description: "Comprehensive guide to algorithms and data structures"
        },
        {
            id: "book2",
            title: "Engineering Mechanics",
            author: "R.S. Khurmi, J.K. Gupta",
            isbn: "978-8121925785",
            category: "Mechanical Engineering",
            availability: "Checked Out",
            location: "ME Section - Shelf B2",
            due_date: "2024-09-01",
            image: "https://images.unsplash.com/photo-1589998059171-988d887df646?w=300&h=400&fit=crop",
            copies_total: 6,
            copies_available: 0,
            rating: 4.5
        }
    ],
    
    announcements: [
        {
            id: "ann1",
            title: "Extended Library Hours During Mid-Semester Examinations",
            content: "The Central Library will extend its operating hours during the mid-semester examination period from September 1-15, 2025.",
            date: "2024-08-20T10:00:00Z",
            priority: "high",
            author: "Dr. Rajesh Kumar Singh",
            category: "Important Notice",
            image: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=500&h=300&fit=crop"
        },
        {
            id: "ann2",
            title: "New E-Books Collection Available",
            content: "Over 750 new e-books have been added to our digital collection covering various engineering disciplines.",
            date: "2024-08-18T14:30:00Z",
            priority: "medium",
            author: "Ms. Priya Agarwal",
            category: "Library Update",
            image: "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=500&h=300&fit=crop"
        }
    ],
    
    forms: [
        {
            id: "form1",
            title: "Event Feedback Form",
            description: "Please share your valuable feedback about the events you attended.",
            category: "Feedback",
            status: "active",
            submissions: 89,
            fields: [
                {name: "event_name", type: "select", required: true, label: "Event Name", options: ["Annual Library Week 2025", "Research Paper Writing Workshop", "Digital Resources Training"]},
                {name: "overall_rating", type: "rating", required: true, label: "Overall Rating", max: 5},
                {name: "feedback", type: "textarea", required: true, label: "Your Feedback"}
            ]
        },
        {
            id: "form2",
            title: "Library Resource Request Form",
            description: "Request new books, journals, or digital resources for the library collection.",
            category: "Request",
            status: "active",
            submissions: 45,
            fields: [
                {name: "resource_type", type: "select", required: true, label: "Resource Type", options: ["Physical Book", "E-Book", "Journal/Magazine", "Software"]},
                {name: "title", type: "text", required: true, label: "Title"},
                {name: "justification", type: "textarea", required: true, label: "Justification for Request"}
            ]
        }
    ],
    
    slc_members: [
        {
            id: "member1",
            name: "Arjun Singh Chauhan",
            position: "President",
            department: "Computer Science Engineering",
            year: "Final Year",
            image: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=300&h=300&fit=crop&crop=face",
            bio: "Passionate leader dedicated to enhancing library services and promoting digital literacy among students.",
            email: "president@slc.mmmut.ac.in",
            achievements: ["Best Student Leader 2024", "Excellence in Event Management"]
        },
        {
            id: "member2",
            name: "Priya Sharma",
            position: "Vice President",
            department: "Electronics & Communication Engineering",
            year: "3rd Year",
            image: "https://images.unsplash.com/photo-1494790108755-2616b612b786?w=300&h=300&fit=crop&crop=face",
            bio: "Innovative thinker focused on modernizing library resources and creating inclusive learning environments.",
            email: "vicepresident@slc.mmmut.ac.in"
        }
    ]
};

// Application State Management
class AppState {
    constructor() {
        this.currentUser = null;
        this.currentPanel = 'user';
        this.currentPage = 'landing';
        this.isAuthenticated = false;
        this.notifications = [];
        this.chatMessages = [];
        this.filters = {};
        this.searchResults = {};
        
        // Load state from localStorage if available
        this.loadState();
    }
    
    setState(key, value) {
        this[key] = value;
        this.saveState();
        this.notifyStateChange(key, value);
    }
    
    getState(key) {
        return this[key];
    }
    
    saveState() {
        const stateToSave = {
            currentUser: this.currentUser,
            isAuthenticated: this.isAuthenticated,
            notifications: this.notifications,
            chatMessages: this.chatMessages
        };
        localStorage.setItem('slc_app_state', JSON.stringify(stateToSave));
    }
    
    loadState() {
        try {
            const savedState = localStorage.getItem('slc_app_state');
            if (savedState) {
                const state = JSON.parse(savedState);
                Object.assign(this, state);
            }
        } catch (error) {
            console.warn('Failed to load app state:', error);
        }
    }
    
    notifyStateChange(key, value) {
        // Dispatch custom events for state changes
        document.dispatchEvent(new CustomEvent('stateChange', {
            detail: { key, value }
        }));
    }
}

// Initialize global app state
const appState = new AppState();

// Authentication Manager
class AuthManager {
    constructor() {
        this.initializeGoogleAuth();
    }
    
    async initializeGoogleAuth() {
        try {
            if (window.google) {
                google.accounts.id.initialize({
                    client_id: CONFIG.GOOGLE_CLIENT_ID,
                    callback: this.handleGoogleSignIn.bind(this),
                    auto_select: false,
                    cancel_on_tap_outside: true
                });
            }
        } catch (error) {
            console.warn('Google Auth initialization failed:', error);
        }
    }
    
    handleGoogleSignIn(response) {
        try {
            const profile = this.parseJwtToken(response.credential);
            const user = this.createUserFromGoogleProfile(profile);
            this.setCurrentUser(user);
            this.showNotification('Login successful!', 'success');
            this.redirectAfterLogin();
        } catch (error) {
            console.error('Google sign-in error:', error);
            this.showNotification('Google sign-in failed', 'error');
        }
    }
    
    parseJwtToken(token) {
        const base64Url = token.split('.')[1];
        const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
        const jsonPayload = decodeURIComponent(atob(base64).split('').map(function(c) {
            return '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2);
        }).join(''));
        return JSON.parse(jsonPayload);
    }
    
    createUserFromGoogleProfile(profile) {
        return {
            id: 'google_' + profile.sub,
            name: profile.name,
            email: profile.email,
            profile_image: profile.picture,
            login_method: 'google',
            role: 'user',
            created_at: new Date().toISOString(),
            department: '',
            year: ''
        };
    }
    
    async loginWithEmail(email, password) {
        try {
            // Simulate API call
            await this.delay(1000);
            
            // Check against sample users
            const user = this.findUserByEmail(email);
            if (user && this.validatePassword(password)) {
                this.setCurrentUser(user);
                this.showNotification('Login successful!', 'success');
                this.redirectAfterLogin();
                return true;
            } else {
                this.showNotification('Invalid credentials', 'error');
                return false;
            }
        } catch (error) {
            console.error('Email login error:', error);
            this.showNotification('Login failed', 'error');
            return false;
        }
    }
    
    async registerWithEmail(userData) {
        try {
            // Simulate API call
            await this.delay(1500);
            
            // Check if email already exists
            if (this.findUserByEmail(userData.email)) {
                this.showNotification('Email already registered', 'error');
                return false;
            }
            
            // Create new user
            const newUser = {
                id: 'user_' + Date.now(),
                name: `${userData.firstName} ${userData.lastName}`,
                email: userData.email,
                department: userData.department,
                year: userData.year,
                roll_number: userData.rollNumber,
                login_method: 'email',
                role: 'user',
                created_at: new Date().toISOString(),
                profile_image: 'https://images.unsplash.com/photo-1494790108755-2616b612b786?w=150&h=150&fit=crop&crop=face',
                registered_events: [],
                bookmarked_resources: [],
                activity_score: 0,
                achievements: []
            };
            
            // Add to sample data (in real app, this would be saved to database)
            sampleData.users.push(newUser);
            
            this.setCurrentUser(newUser);
            this.showNotification('Registration successful! Welcome to SLC!', 'success');
            this.redirectAfterLogin();
            return true;
        } catch (error) {
            console.error('Registration error:', error);
            this.showNotification('Registration failed', 'error');
            return false;
        }
    }
    
    findUserByEmail(email) {
        return sampleData.users.find(user => user.email.toLowerCase() === email.toLowerCase());
    }
    
    validatePassword(password) {
        // In real app, this would check against hashed password
        return password.length >= 6;
    }
    
    setCurrentUser(user) {
        appState.setState('currentUser', user);
        appState.setState('isAuthenticated', true);
        this.updateUIForAuthenticatedUser(user);
    }
    
    updateUIForAuthenticatedUser(user) {
        // Update profile information in navbar
        const profileImage = document.getElementById('profileImage');
        const profileName = document.getElementById('profileName');
        const userProfile = document.getElementById('userProfile');
        const authButtons = document.getElementById('authButtons');
        
        if (profileImage && profileName && userProfile && authButtons) {
            profileImage.src = user.profile_image || 'https://images.unsplash.com/photo-1494790108755-2616b612b786?w=150&h=150&fit=crop&crop=face';
            profileName.textContent = user.name;
            userProfile.classList.remove('hidden');
            authButtons.classList.add('hidden');
        }
        
        // Update admin profile if user is admin
        if (user.role === 'main_admin' || user.role === 'executive') {
            this.updateAdminProfile(user);
        }
    }
    
    updateAdminProfile(user) {
        const adminProfileImage = document.getElementById('adminProfileImage');
        const adminProfileName = document.getElementById('adminProfileName');
        const adminProfileRole = document.getElementById('adminProfileRole');
        
        if (adminProfileImage && adminProfileName && adminProfileRole) {
            adminProfileImage.src = user.profile_image;
            adminProfileName.textContent = user.name;
            adminProfileRole.textContent = user.role === 'main_admin' ? 'Main Administrator' : 'Executive Admin';
        }
    }
    
    logout() {
        appState.setState('currentUser', null);
        appState.setState('isAuthenticated', false);
        
        // Clear localStorage
        localStorage.removeItem('slc_app_state');
        
        // Reset UI
        const userProfile = document.getElementById('userProfile');
        const authButtons = document.getElementById('authButtons');
        
        if (userProfile && authButtons) {
            userProfile.classList.add('hidden');
            authButtons.classList.remove('hidden');
        }
        
        // Redirect to landing page
        this.showPage('landing');
        this.switchPanel('user');
        
        this.showNotification('Logged out successfully', 'info');
    }
    
    redirectAfterLogin() {
        const user = appState.getState('currentUser');
        if (user && (user.role === 'main_admin' || user.role === 'executive')) {
            // Redirect to admin panel
            this.switchPanel('admin');
            this.showPage('admin-dashboard');
        } else {
            // Redirect to user dashboard
            this.showPage('user-dashboard');
        }
    }
    
    switchPanel(panel) {
        appState.setState('currentPanel', panel);
        
        const userPanel = document.getElementById('userPanel');
        const adminPanel = document.getElementById('adminPanel');
        
        if (panel === 'admin') {
            userPanel.classList.remove('active');
            adminPanel.classList.add('active');
        } else {
            adminPanel.classList.remove('active');
            userPanel.classList.add('active');
        }
    }
    
    showPage(pageId) {
        appState.setState('currentPage', pageId);
        
        // Hide all pages
        document.querySelectorAll('.page').forEach(page => {
            page.classList.remove('active');
        });
        
        // Show target page
        const targetPage = document.getElementById(pageId);
        if (targetPage) {
            targetPage.classList.add('active');
        }
        
        // Update navigation active states
        this.updateNavigationState(pageId);
    }
    
    updateNavigationState(pageId) {
        // Update user nav
        document.querySelectorAll('#userNavMenu .nav-link').forEach(link => {
            link.classList.remove('active');
            if (link.dataset.page === pageId) {
                link.classList.add('active');
            }
        });
        
        // Update admin nav
        document.querySelectorAll('#adminNavMenu .nav-link').forEach(link => {
            link.classList.remove('active');
            if (link.dataset.page === pageId) {
                link.classList.add('active');
            }
        });
    }
    
    showNotification(message, type = 'info') {
        const toast = document.getElementById('notificationToast');
        const toastMessage = toast.querySelector('.toast-message');
        const toastIcon = toast.querySelector('.toast-icon');
        
        // Set message and icon
        toastMessage.textContent = message;
        toastIcon.className = `toast-icon ${type}`;
        
        // Set appropriate icon
        const icons = {
            success: 'fas fa-check',
            error: 'fas fa-times',
            warning: 'fas fa-exclamation-triangle',
            info: 'fas fa-info-circle'
        };
        toastIcon.innerHTML = `<i class="${icons[type] || icons.info}"></i>`;
        
        // Show toast
        toast.classList.add('show');
        
        // Auto hide after timeout
        setTimeout(() => {
            toast.classList.remove('show');
        }, CONFIG.NOTIFICATION_TIMEOUT);
    }
    
    delay(ms) {
        return new Promise(resolve => setTimeout(resolve, ms));
    }
}

// Page Managers
class PageManager {
    constructor() {
        this.currentPage = null;
        this.pageHandlers = {};
    }
    
    registerPageHandler(pageId, handler) {
        this.pageHandlers[pageId] = handler;
    }
    
    showPage(pageId) {
        // Call page-specific handler if exists
        if (this.pageHandlers[pageId]) {
            this.pageHandlers[pageId]();
        }
        
        this.currentPage = pageId;
        appState.setState('currentPage', pageId);
    }
}

// Events Manager
class EventsManager {
    constructor() {
        this.events = sampleData.events;
        this.filteredEvents = [...this.events];
        this.currentFilters = {};
    }
    
    renderEvents(containerId = 'eventsGrid') {
        const container = document.getElementById(containerId);
        if (!container) return;
        
        container.innerHTML = this.filteredEvents.map(event => this.createEventCard(event)).join('');
        
        // Attach event listeners
        this.attachEventListeners(container);
    }
    
    createEventCard(event) {
        const startDate = new Date(event.start_time);
        const formattedDate = startDate.toLocaleDateString('en-US', {
            year: 'numeric',
            month: 'short',
            day: 'numeric'
        });
        const formattedTime = startDate.toLocaleTimeString('en-US', {
            hour: '2-digit',
            minute: '2-digit'
        });
        
        return `
            <div class="event-card" data-event-id="${event.id}">
                <img src="${event.image}" alt="${event.title}" class="event-image">
                <div class="event-content">
                    <div class="event-meta">
                        <span class="event-category">${event.category}</span>
                        <span class="event-date">${formattedDate}</span>
                    </div>
                    <h3 class="event-title">${event.title}</h3>
                    <p class="event-description">${event.description}</p>
                    <div class="event-details">
                        <div class="event-detail">
                            <i class="fas fa-map-marker-alt"></i>
                            <span>${event.location}</span>
                        </div>
                        <div class="event-detail">
                            <i class="fas fa-clock"></i>
                            <span>${formattedTime}</span>
                        </div>
                        <div class="event-detail">
                            <i class="fas fa-users"></i>
                            <span>${event.registered}/${event.capacity} registered</span>
                        </div>
                    </div>
                    <div class="event-footer">
                        <div class="event-price">
                            ${event.registration_fee === 0 ? 'Free' : `₹${event.registration_fee}`}
                        </div>
                        <button class="btn btn--primary register-event-btn" data-event-id="${event.id}">
                            ${this.isEventRegistered(event.id) ? 'Registered' : 'Register'}
                        </button>
                    </div>
                </div>
            </div>
        `;
    }
    
    isEventRegistered(eventId) {
        const user = appState.getState('currentUser');
        return user && user.registered_events && user.registered_events.includes(eventId);
    }
    
    attachEventListeners(container) {
        // Event registration buttons
        container.querySelectorAll('.register-event-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.stopPropagation();
                const eventId = btn.dataset.eventId;
                this.handleEventRegistration(eventId);
            });
        });
        
        // Event cards (show details)
        container.querySelectorAll('.event-card').forEach(card => {
            card.addEventListener('click', () => {
                const eventId = card.dataset.eventId;
                this.showEventDetails(eventId);
            });
        });
    }
    
    handleEventRegistration(eventId) {
        const user = appState.getState('currentUser');
        if (!user) {
            authManager.showNotification('Please login to register for events', 'warning');
            return;
        }
        
        if (this.isEventRegistered(eventId)) {
            authManager.showNotification('You are already registered for this event', 'info');
            return;
        }
        
        const event = this.events.find(e => e.id === eventId);
        if (!event) return;
        
        // Check capacity
        if (event.registered >= event.capacity) {
            authManager.showNotification('Event is full. You have been added to the waitlist.', 'warning');
            return;
        }
        
        // Register user for event
        if (!user.registered_events) user.registered_events = [];
        user.registered_events.push(eventId);
        event.registered++;
        
        // Update state
        appState.setState('currentUser', user);
        
        // Show success message
        authManager.showNotification(`Successfully registered for "${event.title}"!`, 'success');
        
        // Refresh events display
        this.renderEvents();
    }
    
    showEventDetails(eventId) {
        const event = this.events.find(e => e.id === eventId);
        if (!event) return;
        
        const modalBody = document.getElementById('modalBody');
        const modalTitle = document.getElementById('modalTitle');
        
        modalTitle.textContent = event.title;
        modalBody.innerHTML = this.createEventDetailsHTML(event);
        
        // Show modal
        const modal = document.getElementById('modalOverlay');
        modal.classList.add('active');
    }
    
    createEventDetailsHTML(event) {
        const startDate = new Date(event.start_time);
        const endDate = new Date(event.end_time);
        
        return `
            <div class="event-details-modal">
                <img src="${event.image}" alt="${event.title}" style="width: 100%; height: 200px; object-fit: cover; border-radius: 8px; margin-bottom: 20px;">
                
                <div class="event-meta-details">
                    <span class="event-category">${event.category}</span>
                    <span class="event-status ${event.registration_open ? 'open' : 'closed'}">
                        ${event.registration_open ? 'Registration Open' : 'Registration Closed'}
                    </span>
                </div>
                
                <p style="margin: 16px 0;">${event.detailed_description || event.description}</p>
                
                <div class="event-info-grid">
                    <div class="info-item">
                        <h4><i class="fas fa-calendar"></i> Date & Time</h4>
                        <p>${startDate.toLocaleDateString()} - ${endDate.toLocaleDateString()}</p>
                        <p>${startDate.toLocaleTimeString()} - ${endDate.toLocaleTimeString()}</p>
                    </div>
                    
                    <div class="info-item">
                        <h4><i class="fas fa-map-marker-alt"></i> Location</h4>
                        <p>${event.location}</p>
                    </div>
                    
                    <div class="info-item">
                        <h4><i class="fas fa-users"></i> Capacity</h4>
                        <p>${event.registered} / ${event.capacity} registered</p>
                        ${event.waitlist ? `<p>Waitlist: ${event.waitlist}</p>` : ''}
                    </div>
                    
                    <div class="info-item">
                        <h4><i class="fas fa-tag"></i> Registration Fee</h4>
                        <p>${event.registration_fee === 0 ? 'Free' : `₹${event.registration_fee}`}</p>
                    </div>
                </div>
                
                ${event.speakers ? `
                    <div class="speakers-section">
                        <h4>Speakers</h4>
                        <ul>
                            ${event.speakers.map(speaker => `
                                <li><strong>${speaker.name}</strong> - ${speaker.designation}</li>
                            `).join('')}
                        </ul>
                    </div>
                ` : ''}
                
                <div class="modal-actions" style="margin-top: 24px; display: flex; gap: 12px; justify-content: flex-end;">
                    <button class="btn btn--outline" onclick="document.getElementById('modalOverlay').classList.remove('active')">Close</button>
                    <button class="btn btn--primary register-event-btn" data-event-id="${event.id}">
                        ${this.isEventRegistered(event.id) ? 'Already Registered' : 'Register Now'}
                    </button>
                </div>
            </div>
        `;
    }
    
    filterEvents(filters) {
        this.currentFilters = { ...filters };
        this.filteredEvents = this.events.filter(event => {
            let matches = true;
            
            if (filters.category && event.category !== filters.category) {
                matches = false;
            }
            
            if (filters.search) {
                const searchTerm = filters.search.toLowerCase();
                if (!event.title.toLowerCase().includes(searchTerm) && 
                    !event.description.toLowerCase().includes(searchTerm)) {
                    matches = false;
                }
            }
            
            if (filters.dateRange) {
                const eventDate = new Date(event.start_time);
                const now = new Date();
                
                switch (filters.dateRange) {
                    case 'today':
                        matches = matches && this.isSameDay(eventDate, now);
                        break;
                    case 'tomorrow':
                        const tomorrow = new Date(now.getTime() + 24 * 60 * 60 * 1000);
                        matches = matches && this.isSameDay(eventDate, tomorrow);
                        break;
                    case 'this-week':
                        matches = matches && this.isThisWeek(eventDate, now);
                        break;
                    case 'next-week':
                        matches = matches && this.isNextWeek(eventDate, now);
                        break;
                    case 'this-month':
                        matches = matches && this.isSameMonth(eventDate, now);
                        break;
                }
            }
            
            return matches;
        });
        
        this.renderEvents();
    }
    
    isSameDay(date1, date2) {
        return date1.toDateString() === date2.toDateString();
    }
    
    isSameMonth(date1, date2) {
        return date1.getMonth() === date2.getMonth() && date1.getFullYear() === date2.getFullYear();
    }
    
    isThisWeek(date, now) {
        const startOfWeek = new Date(now);
        startOfWeek.setDate(now.getDate() - now.getDay());
        const endOfWeek = new Date(startOfWeek);
        endOfWeek.setDate(startOfWeek.getDate() + 6);
        return date >= startOfWeek && date <= endOfWeek;
    }
    
    isNextWeek(date, now) {
        const startOfNextWeek = new Date(now);
        startOfNextWeek.setDate(now.getDate() + (7 - now.getDay()));
        const endOfNextWeek = new Date(startOfNextWeek);
        endOfNextWeek.setDate(startOfNextWeek.getDate() + 6);
        return date >= startOfNextWeek && date <= endOfNextWeek;
    }
}

// Resources Manager
class ResourcesManager {
    constructor() {
        this.resources = sampleData.resources;
        this.filteredResources = [...this.resources];
    }
    
    renderResources(containerId = 'resourcesGrid') {
        const container = document.getElementById(containerId);
        if (!container) return;
        
        container.innerHTML = this.filteredResources.map(resource => this.createResourceCard(resource)).join('');
        
        // Attach event listeners
        this.attachResourceListeners(container);
    }
    
    createResourceCard(resource) {
        const uploadDate = new Date(resource.upload_date).toLocaleDateString();
        
        return `
            <div class="resource-card" data-resource-id="${resource.id}">
                <div class="resource-content">
                    <div class="resource-meta">
                        <span class="resource-category">${resource.category}</span>
                        <span class="resource-type">${resource.file_type}</span>
                    </div>
                    <h3 class="resource-title">${resource.title}</h3>
                    <p class="resource-description">${resource.description}</p>
                    <div class="resource-details">
                        <div class="resource-detail">
                            <i class="fas fa-user"></i>
                            <span>${resource.uploader}</span>
                        </div>
                        <div class="resource-detail">
                            <i class="fas fa-calendar"></i>
                            <span>${uploadDate}</span>
                        </div>
                        <div class="resource-detail">
                            <i class="fas fa-file"></i>
                            <span>${resource.file_size}</span>
                        </div>
                        <div class="resource-detail">
                            <i class="fas fa-download"></i>
                            <span>${resource.downloads} downloads</span>
                        </div>
                    </div>
                    <div class="resource-rating">
                        ${'★'.repeat(Math.floor(resource.rating))}${'☆'.repeat(5 - Math.floor(resource.rating))}
                        <span>(${resource.rating})</span>
                    </div>
                    <div class="resource-tags">
                        ${resource.tags.map(tag => `<span class="tag">${tag}</span>`).join('')}
                    </div>
                    <div class="resource-footer">
                        <button class="btn btn--outline bookmark-btn ${this.isBookmarked(resource.id) ? 'bookmarked' : ''}" data-resource-id="${resource.id}">
                            <i class="fas fa-bookmark"></i>
                            ${this.isBookmarked(resource.id) ? 'Bookmarked' : 'Bookmark'}
                        </button>
                        <button class="btn btn--primary download-btn" data-resource-id="${resource.id}">
                            <i class="fas fa-download"></i>
                            Download
                        </button>
                    </div>
                </div>
            </div>
        `;
    }
    
    isBookmarked(resourceId) {
        const user = appState.getState('currentUser');
        return user && user.bookmarked_resources && user.bookmarked_resources.includes(resourceId);
    }
    
    attachResourceListeners(container) {
        // Download buttons
        container.querySelectorAll('.download-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.stopPropagation();
                const resourceId = btn.dataset.resourceId;
                this.handleResourceDownload(resourceId);
            });
        });
        
        // Bookmark buttons
        container.querySelectorAll('.bookmark-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.stopPropagation();
                const resourceId = btn.dataset.resourceId;
                this.toggleBookmark(resourceId);
            });
        });
        
        // Resource cards (show details)
        container.querySelectorAll('.resource-card').forEach(card => {
            card.addEventListener('click', () => {
                const resourceId = card.dataset.resourceId;
                this.showResourceDetails(resourceId);
            });
        });
    }
    
    handleResourceDownload(resourceId) {
        const user = appState.getState('currentUser');
        if (!user) {
            authManager.showNotification('Please login to download resources', 'warning');
            return;
        }
        
        const resource = this.resources.find(r => r.id === resourceId);
        if (!resource) return;
        
        // Increment download count
        resource.downloads++;
        
        // Simulate download
        authManager.showNotification(`Downloading "${resource.title}"...`, 'info');
        
        // In a real app, this would trigger an actual file download
        setTimeout(() => {
            authManager.showNotification('Download completed!', 'success');
        }, 2000);
        
        // Re-render to show updated download count
        this.renderResources();
    }
    
    toggleBookmark(resourceId) {
        const user = appState.getState('currentUser');
        if (!user) {
            authManager.showNotification('Please login to bookmark resources', 'warning');
            return;
        }
        
        if (!user.bookmarked_resources) user.bookmarked_resources = [];
        
        const isBookmarked = user.bookmarked_resources.includes(resourceId);
        
        if (isBookmarked) {
            user.bookmarked_resources = user.bookmarked_resources.filter(id => id !== resourceId);
            authManager.showNotification('Bookmark removed', 'info');
        } else {
            user.bookmarked_resources.push(resourceId);
            authManager.showNotification('Resource bookmarked!', 'success');
        }
        
        // Update state
        appState.setState('currentUser', user);
        
        // Re-render to show updated bookmark status
        this.renderResources();
    }
    
    showResourceDetails(resourceId) {
        const resource = this.resources.find(r => r.id === resourceId);
        if (!resource) return;
        
        const modalBody = document.getElementById('modalBody');
        const modalTitle = document.getElementById('modalTitle');
        
        modalTitle.textContent = resource.title;
        modalBody.innerHTML = this.createResourceDetailsHTML(resource);
        
        // Show modal
        const modal = document.getElementById('modalOverlay');
        modal.classList.add('active');
    }
    
    createResourceDetailsHTML(resource) {
        return `
            <div class="resource-details-modal">
                <div class="resource-meta-details">
                    <span class="resource-category">${resource.category}</span>
                    <span class="resource-type">${resource.file_type}</span>
                    <span class="resource-version">v${resource.version}</span>
                </div>
                
                <p style="margin: 16px 0;">${resource.description}</p>
                
                <div class="resource-info-grid">
                    <div class="info-item">
                        <h4><i class="fas fa-user"></i> Uploaded by</h4>
                        <p>${resource.uploader}</p>
                    </div>
                    
                    <div class="info-item">
                        <h4><i class="fas fa-calendar"></i> Upload Date</h4>
                        <p>${new Date(resource.upload_date).toLocaleDateString()}</p>
                    </div>
                    
                    <div class="info-item">
                        <h4><i class="fas fa-file"></i> File Size</h4>
                        <p>${resource.file_size}</p>
                    </div>
                    
                    <div class="info-item">
                        <h4><i class="fas fa-download"></i> Downloads</h4>
                        <p>${resource.downloads}</p>
                    </div>
                    
                    <div class="info-item">
                        <h4><i class="fas fa-star"></i> Rating</h4>
                        <p>${resource.rating}/5 (${resource.bookmarks} bookmarks)</p>
                    </div>
                </div>
                
                <div class="tags-section">
                    <h4>Tags</h4>
                    <div class="tags-list">
                        ${resource.tags.map(tag => `<span class="tag">${tag}</span>`).join('')}
                    </div>
                </div>
                
                <div class="modal-actions" style="margin-top: 24px; display: flex; gap: 12px; justify-content: flex-end;">
                    <button class="btn btn--outline" onclick="document.getElementById('modalOverlay').classList.remove('active')">Close</button>
                    <button class="btn btn--outline bookmark-btn ${this.isBookmarked(resource.id) ? 'bookmarked' : ''}" data-resource-id="${resource.id}">
                        <i class="fas fa-bookmark"></i>
                        ${this.isBookmarked(resource.id) ? 'Bookmarked' : 'Bookmark'}
                    </button>
                    <button class="btn btn--primary download-btn" data-resource-id="${resource.id}">
                        <i class="fas fa-download"></i>
                        Download
                    </button>
                </div>
            </div>
        `;
    }
    
    filterResources(filters) {
        this.filteredResources = this.resources.filter(resource => {
            let matches = true;
            
            if (filters.category && resource.category !== filters.category) {
                matches = false;
            }
            
            if (filters.type && resource.file_type !== filters.type) {
                matches = false;
            }
            
            if (filters.search) {
                const searchTerm = filters.search.toLowerCase();
                if (!resource.title.toLowerCase().includes(searchTerm) && 
                    !resource.description.toLowerCase().includes(searchTerm) &&
                    !resource.tags.some(tag => tag.toLowerCase().includes(searchTerm))) {
                    matches = false;
                }
            }
            
            return matches;
        });
        
        // Apply sorting
        if (filters.sort) {
            this.sortResources(filters.sort);
        }
        
        this.renderResources();
    }
    
    sortResources(sortBy) {
        switch (sortBy) {
            case 'newest':
                this.filteredResources.sort((a, b) => new Date(b.upload_date) - new Date(a.upload_date));
                break;
            case 'oldest':
                this.filteredResources.sort((a, b) => new Date(a.upload_date) - new Date(b.upload_date));
                break;
            case 'most-downloaded':
                this.filteredResources.sort((a, b) => b.downloads - a.downloads);
                break;
            case 'highest-rated':
                this.filteredResources.sort((a, b) => b.rating - a.rating);
                break;
        }
    }
}

// Library Manager
class LibraryManager {
    constructor() {
        this.books = sampleData.library_books;
        this.filteredBooks = [...this.books];
    }
    
    renderBooks(containerId = 'libraryGrid') {
        const container = document.getElementById(containerId);
        if (!container) return;
        
        container.innerHTML = this.filteredBooks.map(book => this.createBookCard(book)).join('');
        
        // Attach event listeners
        this.attachBookListeners(container);
    }
    
    createBookCard(book) {
        return `
            <div class="book-card" data-book-id="${book.id}">
                <img src="${book.image}" alt="${book.title}" class="book-image">
                <div class="book-content">
                    <div class="book-meta">
                        <span class="book-category">${book.category}</span>
                        <span class="availability-status ${book.availability.toLowerCase().replace(' ', '-')}">${book.availability}</span>
                    </div>
                    <h3 class="book-title">${book.title}</h3>
                    <p class="book-author">by ${book.author}</p>
                    <p class="book-description">${book.description}</p>
                    <div class="book-details">
                        <div class="book-detail">
                            <i class="fas fa-barcode"></i>
                            <span>ISBN: ${book.isbn}</span>
                        </div>
                        <div class="book-detail">
                            <i class="fas fa-map-marker-alt"></i>
                            <span>${book.location}</span>
                        </div>
                        <div class="book-detail">
                            <i class="fas fa-books"></i>
                            <span>${book.copies_available}/${book.copies_total} available</span>
                        </div>
                    </div>
                    ${book.rating ? `
                        <div class="book-rating">
                            ${'★'.repeat(Math.floor(book.rating))}${'☆'.repeat(5 - Math.floor(book.rating))}
                            <span>(${book.rating})</span>
                        </div>
                    ` : ''}
                    <div class="book-footer">
                        ${book.due_date ? `<small>Due: ${new Date(book.due_date).toLocaleDateString()}</small>` : ''}
                        <button class="btn ${book.availability === 'Available' ? 'btn--primary' : 'btn--outline'} reserve-btn" 
                                data-book-id="${book.id}" 
                                ${book.availability !== 'Available' ? 'disabled' : ''}>
                            ${book.availability === 'Available' ? 'Reserve' : book.availability}
                        </button>
                    </div>
                </div>
            </div>
        `;
    }
    
    attachBookListeners(container) {
        // Reserve buttons
        container.querySelectorAll('.reserve-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.stopPropagation();
                const bookId = btn.dataset.bookId;
                this.handleBookReservation(bookId);
            });
        });
        
        // Book cards (show details)
        container.querySelectorAll('.book-card').forEach(card => {
            card.addEventListener('click', () => {
                const bookId = card.dataset.bookId;
                this.showBookDetails(bookId);
            });
        });
    }
    
    handleBookReservation(bookId) {
        const user = appState.getState('currentUser');
        if (!user) {
            authManager.showNotification('Please login to reserve books', 'warning');
            return;
        }
        
        const book = this.books.find(b => b.id === bookId);
        if (!book || book.availability !== 'Available') {
            authManager.showNotification('Book is not available for reservation', 'error');
            return;
        }
        
        // Reserve book
        book.availability = 'Reserved';
        book.copies_available--;
        
        authManager.showNotification(`"${book.title}" has been reserved for you!`, 'success');
        
        // Re-render to show updated status
        this.renderBooks();
    }
    
    showBookDetails(bookId) {
        const book = this.books.find(b => b.id === bookId);
        if (!book) return;
        
        const modalBody = document.getElementById('modalBody');
        const modalTitle = document.getElementById('modalTitle');
        
        modalTitle.textContent = book.title;
        modalBody.innerHTML = this.createBookDetailsHTML(book);
        
        // Show modal
        const modal = document.getElementById('modalOverlay');
        modal.classList.add('active');
    }
    
    createBookDetailsHTML(book) {
        return `
            <div class="book-details-modal">
                <div style="display: flex; gap: 20px; margin-bottom: 20px;">
                    <img src="${book.image}" alt="${book.title}" style="width: 120px; height: 160px; object-fit: cover; border-radius: 8px;">
                    <div style="flex: 1;">
                        <h3>${book.title}</h3>
                        <p><strong>Author:</strong> ${book.author}</p>
                        <p><strong>ISBN:</strong> ${book.isbn}</p>
                        <p><strong>Category:</strong> ${book.category}</p>
                        <div class="availability-status ${book.availability.toLowerCase().replace(' ', '-')}" style="display: inline-block; margin: 8px 0;">
                            ${book.availability}
                        </div>
                        ${book.rating ? `
                            <div class="book-rating" style="margin-top: 8px;">
                                ${'★'.repeat(Math.floor(book.rating))}${'☆'.repeat(5 - Math.floor(book.rating))}
                                <span>(${book.rating}/5)</span>
                            </div>
                        ` : ''}
                    </div>
                </div>
                
                <p style="margin-bottom: 20px;">${book.description}</p>
                
                <div class="book-info-grid">
                    <div class="info-item">
                        <h4><i class="fas fa-map-marker-alt"></i> Location</h4>
                        <p>${book.location}</p>
                    </div>
                    
                    <div class="info-item">
                        <h4><i class="fas fa-books"></i> Availability</h4>
                        <p>${book.copies_available} of ${book.copies_total} copies available</p>
                    </div>
                    
                    ${book.due_date ? `
                        <div class="info-item">
                            <h4><i class="fas fa-calendar"></i> Due Date</h4>
                            <p>${new Date(book.due_date).toLocaleDateString()}</p>
                        </div>
                    ` : ''}
                </div>
                
                <div class="modal-actions" style="margin-top: 24px; display: flex; gap: 12px; justify-content: flex-end;">
                    <button class="btn btn--outline" onclick="document.getElementById('modalOverlay').classList.remove('active')">Close</button>
                    <button class="btn ${book.availability === 'Available' ? 'btn--primary' : 'btn--outline'} reserve-btn" 
                            data-book-id="${book.id}" 
                            ${book.availability !== 'Available' ? 'disabled' : ''}>
                        ${book.availability === 'Available' ? 'Reserve Book' : book.availability}
                    </button>
                </div>
            </div>
        `;
    }
    
    filterBooks(filters) {
        this.filteredBooks = this.books.filter(book => {
            let matches = true;
            
            if (filters.category && book.category !== filters.category) {
                matches = false;
            }
            
            if (filters.availability && book.availability !== filters.availability) {
                matches = false;
            }
            
            if (filters.search) {
                const searchTerm = filters.search.toLowerCase();
                if (!book.title.toLowerCase().includes(searchTerm) && 
                    !book.author.toLowerCase().includes(searchTerm) &&
                    !book.isbn.includes(filters.search)) {
                    matches = false;
                }
            }
            
            return matches;
        });
        
        this.renderBooks();
    }
}

// Chat Manager (PARTH AI)
class ChatManager {
    constructor() {
        this.messages = [];
        this.isTyping = false;
        this.predefinedResponses = this.initializePredefinedResponses();
    }
    
    initializePredefinedResponses() {
        return {
            greetings: [
                "Hello! I'm PARTH, your AI assistant for the Student Library Council. How can I help you today?",
                "Hi there! I'm here to assist you with any questions about SLC services, events, or resources.",
                "Welcome! I'm PARTH AI, ready to help you navigate the Student Library Council services."
            ],
            events: {
                upcoming: "Here are the upcoming events:\n\n" + 
                    sampleData.events.map(event => 
                        `• ${event.title} - ${new Date(event.start_time).toLocaleDateString()}\n  ${event.location}`
                    ).join('\n\n'),
                registration: "To register for an event:\n1. Go to the Events page\n2. Find the event you're interested in\n3. Click the 'Register' button\n4. Fill out any required information\n\nMake sure you're logged in to register!"
            },
            resources: {
                access: "You can access digital resources by:\n1. Going to the Resources page\n2. Using the search bar or filters to find what you need\n3. Clicking on any resource to view details\n4. Clicking 'Download' to get the file\n\nAll resources are free for MMMUT students!",
                types: "We have various types of resources:\n• Academic Notes\n• Programming Materials\n• Question Papers\n• Course Materials\n• Reference Books\n\nAll organized by department and subject."
            },
            library: {
                catalog: "Our library catalog includes thousands of books across all engineering disciplines. You can search by title, author, ISBN, or browse by category.",
                reservation: "To reserve a book:\n1. Search for the book in the Library section\n2. Check if it's available\n3. Click 'Reserve' if available\n4. Pick it up from the library within 3 days"
            },
            contact: {
                info: "You can contact the Student Library Council:\n\n📧 Email: slc@mmmut.ac.in\n📞 Phone: +91-551-2273958\n📍 Location: Central Library, Ground Floor\n\n🕐 Office Hours: Mon-Fri 9AM-5PM, Sat 10AM-2PM"
            },
            help: "I can help you with:\n• Event information and registration\n• Accessing digital resources\n• Library book search and reservation\n• SLC contact information\n• General questions about our services\n\nJust ask me anything!"
        };
    }
    
    renderMessages(containerId = 'chatMessages') {
        const container = document.getElementById(containerId);
        if (!container) return;
        
        container.innerHTML = this.messages.map(message => this.createMessageHTML(message)).join('');
        
        // Scroll to bottom
        container.scrollTop = container.scrollHeight;
    }
    
    createMessageHTML(message) {
        const time = new Date(message.timestamp).toLocaleTimeString('en-US', {
            hour: '2-digit',
            minute: '2-digit'
        });
        
        return `
            <div class="message ${message.type}-message">
                <div class="message-avatar">
                    ${message.type === 'bot' ? '<i class="fas fa-robot"></i>' : '<i class="fas fa-user"></i>'}
                </div>
                <div class="message-content">
                    ${this.formatMessageContent(message.content)}
                    <div class="message-time">${time}</div>
                </div>
            </div>
        `;
    }
    
    formatMessageContent(content) {
        // Convert newlines to <br> and format lists
        return content
            .replace(/\n/g, '<br>')
            .replace(/• /g, '• ')
            .replace(/(\d+\. )/g, '<strong>$1</strong>');
    }
    
    sendMessage(content) {
        const userMessage = {
            type: 'user',
            content: content,
            timestamp: new Date()
        };
        
        this.messages.push(userMessage);
        this.renderMessages();
        
        // Show typing indicator
        this.showTypingIndicator();
        
        // Generate bot response
        setTimeout(() => {
            const botResponse = this.generateResponse(content);
            this.messages.push(botResponse);
            this.hideTypingIndicator();
            this.renderMessages();
        }, 1000 + Math.random() * 2000); // Random delay between 1-3 seconds
    }
    
    generateResponse(userInput) {
        const input = userInput.toLowerCase();
        let response = "I'm sorry, I didn't understand that. Could you please rephrase your question or try asking about events, resources, library books, or contact information?";
        
        // Check for greetings
        if (/^(hi|hello|hey|good morning|good afternoon|good evening)/.test(input)) {
            response = this.predefinedResponses.greetings[Math.floor(Math.random() * this.predefinedResponses.greetings.length)];
        }
        // Check for events
        else if (/event/.test(input)) {
            if (/upcoming|what|when|list/.test(input)) {
                response = this.predefinedResponses.events.upcoming;
            } else if (/register|registration|how to|signup/.test(input)) {
                response = this.predefinedResponses.events.registration;
            } else {
                response = "I can help you with information about upcoming events and how to register for them. What specifically would you like to know?";
            }
        }
        // Check for resources
        else if (/resource|material|download|notes/.test(input)) {
            if (/access|how|get|download/.test(input)) {
                response = this.predefinedResponses.resources.access;
            } else if (/type|kind|what|available/.test(input)) {
                response = this.predefinedResponses.resources.types;
            } else {
                response = "I can help you access our digital resources. Would you like to know how to download materials or what types of resources are available?";
            }
        }
        // Check for library
        else if (/library|book|catalog|reserve/.test(input)) {
            if (/reserve|reservation|how/.test(input)) {
                response = this.predefinedResponses.library.reservation;
            } else if (/catalog|search|find/.test(input)) {
                response = this.predefinedResponses.library.catalog;
            } else {
                response = "I can help you with library services including book search and reservations. What would you like to know?";
            }
        }
        // Check for contact
        else if (/contact|phone|email|address|location|office/.test(input)) {
            response = this.predefinedResponses.contact.info;
        }
        // Check for help
        else if (/help|what can you do|capabilities/.test(input)) {
            response = this.predefinedResponses.help;
        }
        // Check for thanks
        else if (/thank|thanks|appreciate/.test(input)) {
            response = "You're welcome! I'm here to help whenever you need assistance with SLC services. Is there anything else you'd like to know?";
        }
        
        return {
            type: 'bot',
            content: response,
            timestamp: new Date()
        };
    }
    
    showTypingIndicator() {
        const container = document.getElementById('chatMessages');
        const typingDiv = document.createElement('div');
        typingDiv.id = 'typing-indicator';
        typingDiv.className = 'message bot-message typing';
        typingDiv.innerHTML = `
            <div class="message-avatar">
                <i class="fas fa-robot"></i>
            </div>
            <div class="message-content">
                <div class="typing-dots">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>
            </div>
        `;
        container.appendChild(typingDiv);
        container.scrollTop = container.scrollHeight;
        this.isTyping = true;
    }
    
    hideTypingIndicator() {
        const typingIndicator = document.getElementById('typing-indicator');
        if (typingIndicator) {
            typingIndicator.remove();
        }
        this.isTyping = false;
    }
    
    clearChat() {
        this.messages = [];
        this.renderMessages();
        
        // Add welcome message
        this.messages.push({
            type: 'bot',
            content: this.predefinedResponses.greetings[0],
            timestamp: new Date()
        });
        this.renderMessages();
    }
    
    exportChat() {
        const chatContent = this.messages.map(message => {
            const time = new Date(message.timestamp).toLocaleTimeString();
            const sender = message.type === 'bot' ? 'PARTH AI' : 'You';
            return `[${time}] ${sender}: ${message.content}`;
        }).join('\n\n');
        
        const blob = new Blob([chatContent], { type: 'text/plain' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `SLC_Chat_${new Date().toISOString().split('T')[0]}.txt`;
        a.click();
        URL.revokeObjectURL(url);
        
        authManager.showNotification('Chat exported successfully!', 'success');
    }
}

// Dashboard Manager
class DashboardManager {
    constructor() {
        this.activityChart = null;
    }
    
    renderUserDashboard() {
        const user = appState.getState('currentUser');
        if (!user) return;
        
        // Update welcome message
        const welcome = document.getElementById('dashboardWelcome');
        const subtext = document.getElementById('dashboardSubtext');
        if (welcome && subtext) {
            welcome.textContent = `Welcome back, ${user.name.split(' ')[0]}!`;
            subtext.textContent = `${user.department} • ${user.year}`;
        }
        
        // Render user statistics
        this.renderUserStats(user);
        
        // Render activity timeline
        this.renderActivityTimeline(user);
        
        // Render user events
        this.renderUserEvents(user);
        
        // Render bookmarked resources
        this.renderUserResources(user);
        
        // Render notifications
        this.renderNotifications(user);
        
        // Render achievements
        this.renderAchievements(user);
    }
    
    renderUserStats(user) {
        const eventsCount = document.getElementById('userEventsCount');
        const resourcesCount = document.getElementById('userResourcesCount');
        const activityScore = document.getElementById('userActivityScore');
        const achievementsCount = document.getElementById('userAchievementsCount');
        
        if (eventsCount) eventsCount.textContent = user.registered_events ? user.registered_events.length : 0;
        if (resourcesCount) resourcesCount.textContent = Math.floor(Math.random() * 20) + 10; // Simulated
        if (activityScore) activityScore.textContent = user.activity_score || 0;
        if (achievementsCount) achievementsCount.textContent = user.achievements ? user.achievements.length : 0;
    }
    
    renderActivityTimeline(user) {
        const timeline = document.getElementById('dashboardTimeline');
        if (!timeline) return;
        
        const activities = [
            {
                icon: 'calendar',
                title: 'Registered for event',
                description: 'Annual Library Week 2025',
                time: '2 hours ago',
                color: 'primary'
            },
            {
                icon: 'download',
                title: 'Downloaded resource',
                description: 'Engineering Mathematics Guide',
                time: '1 day ago',
                color: 'success'
            },
            {
                icon: 'bookmark',
                title: 'Bookmarked resource',
                description: 'Data Structures Handbook',
                time: '2 days ago',
                color: 'info'
            },
            {
                icon: 'user-plus',
                title: 'Profile completed',
                description: 'Added department and year information',
                time: '3 days ago',
                color: 'secondary'
            }
        ];
        
        timeline.innerHTML = activities.map(activity => `
            <div class="timeline-item">
                <div class="timeline-icon ${activity.color}">
                    <i class="fas fa-${activity.icon}"></i>
                </div>
                <div class="timeline-content">
                    <div class="timeline-title">${activity.title}</div>
                    <div class="timeline-description">${activity.description}</div>
                    <div class="timeline-time">${activity.time}</div>
                </div>
            </div>
        `).join('');
    }
    
    renderUserEvents(user) {
        const eventsContainer = document.getElementById('dashboardEvents');
        if (!eventsContainer || !user.registered_events) return;
        
        const userEvents = sampleData.events.filter(event => 
            user.registered_events.includes(event.id)
        ).slice(0, 3);
        
        eventsContainer.innerHTML = userEvents.map(event => `
            <div class="dashboard-event-item">
                <div class="event-date">
                    <span class="date-day">${new Date(event.start_time).getDate()}</span>
                    <span class="date-month">${new Date(event.start_time).toLocaleDateString('en-US', { month: 'short' })}</span>
                </div>
                <div class="event-info">
                    <h4>${event.title}</h4>
                    <p><i class="fas fa-map-marker-alt"></i> ${event.location}</p>
                    <p><i class="fas fa-clock"></i> ${new Date(event.start_time).toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' })}</p>
                </div>
            </div>
        `).join('');
    }
    
    renderUserResources(user) {
        const resourcesContainer = document.getElementById('dashboardResources');
        if (!resourcesContainer || !user.bookmarked_resources) return;
        
        const userResources = sampleData.resources.filter(resource => 
            user.bookmarked_resources.includes(resource.id)
        ).slice(0, 3);
        
        resourcesContainer.innerHTML = userResources.map(resource => `
            <div class="dashboard-resource-item">
                <div class="resource-icon">
                    <i class="fas fa-file-${resource.file_type.toLowerCase()}"></i>
                </div>
                <div class="resource-info">
                    <h4>${resource.title}</h4>
                    <p>${resource.category} • ${resource.file_size}</p>
                    <div class="resource-meta">
                        <span class="downloads">${resource.downloads} downloads</span>
                        <span class="rating">${'★'.repeat(Math.floor(resource.rating))}</span>
                    </div>
                </div>
            </div>
        `).join('');
    }
    
    renderNotifications(user) {
        const notificationsContainer = document.getElementById('dashboardNotifications');
        const notificationCount = document.getElementById('notificationCount');
        
        if (!notificationsContainer || !notificationCount) return;
        
        // Simulate notifications
        const notifications = [
            {
                type: 'event',
                title: 'Event reminder',
                message: 'Research Paper Workshop starts tomorrow',
                time: '1 hour ago',
                unread: true
            },
            {
                type: 'resource',
                title: 'New resource added',
                message: 'Machine Learning course materials uploaded',
                time: '2 days ago',
                unread: false
            },
            {
                type: 'announcement',
                title: 'Library hours extended',
                message: 'Extended hours during exam period',
                time: '3 days ago',
                unread: false
            }
        ];
        
        const unreadCount = notifications.filter(n => n.unread).length;
        notificationCount.textContent = unreadCount;
        notificationCount.classList.toggle('hidden', unreadCount === 0);
        
        notificationsContainer.innerHTML = notifications.slice(0, 3).map(notification => `
            <div class="notification-item ${notification.unread ? 'unread' : ''}">
                <div class="notification-icon ${notification.type}">
                    <i class="fas fa-${notification.type === 'event' ? 'calendar' : notification.type === 'resource' ? 'book' : 'bullhorn'}"></i>
                </div>
                <div class="notification-content">
                    <div class="notification-title">${notification.title}</div>
                    <div class="notification-message">${notification.message}</div>
                    <div class="notification-time">${notification.time}</div>
                </div>
            </div>
        `).join('');
    }
    
    renderAchievements(user) {
        const achievementsContainer = document.getElementById('dashboardAchievements');
        if (!achievementsContainer || !user.achievements) return;
        
        const achievementIcons = {
            'Early Bird': 'clock',
            'Resource Explorer': 'compass',
            'Active Participant': 'star',
            'Newcomer': 'user-plus',
            'Quiz Master': 'trophy'
        };
        
        achievementsContainer.innerHTML = user.achievements.map(achievement => `
            <div class="achievement-badge">
                <div class="achievement-icon">
                    <i class="fas fa-${achievementIcons[achievement] || 'medal'}"></i>
                </div>
                <span class="achievement-name">${achievement}</span>
            </div>
        `).join('');
    }
    
    renderAdminDashboard() {
        const user = appState.getState('currentUser');
        if (!user || (user.role !== 'main_admin' && user.role !== 'executive')) return;
        
        // Update welcome message
        const welcome = document.getElementById('adminDashboardWelcome');
        if (welcome) {
            welcome.textContent = `Welcome, ${user.name}`;
        }
        
        // Show/hide elements based on role
        this.updateAdminUIForRole(user.role);
        
        // Render statistics
        this.renderAdminStats();
        
        // Render activity chart
        this.renderActivityChart();
        
        // Render recent activity
        this.renderRecentActivity();
    }
    
    updateAdminUIForRole(role) {
        const restrictedElements = document.querySelectorAll('[data-role="main_admin"]');
        restrictedElements.forEach(element => {
            if (role !== 'main_admin') {
                element.style.display = 'none';
            } else {
                element.style.display = '';
            }
        });
        
        // Update role info in help page
        const roleInfo = document.getElementById('adminRoleInfo');
        if (roleInfo) {
            const roleTitle = role === 'main_admin' ? 'Main Administrator' : 'Executive Administrator';
            const permissions = role === 'main_admin' ? 
                'You have full system access including user management, analytics, activity logs, and system settings.' :
                'You can manage events, resources, and announcements. User management and system settings require Main Admin access.';
            
            roleInfo.innerHTML = `
                <div class="role-badge ${role}">
                    <i class="fas fa-shield-alt"></i>
                    <div>
                        <h3>${roleTitle}</h3>
                        <p>${permissions}</p>
                    </div>
                </div>
            `;
        }
        
        // Hide restricted help sections
        const helpSections = document.querySelectorAll('.help-section[data-role="main_admin"]');
        helpSections.forEach(section => {
            section.style.display = role === 'main_admin' ? 'block' : 'none';
        });
    }
    
    renderAdminStats() {
        // Simulate statistics
        const stats = {
            totalUsers: Math.floor(Math.random() * 1000) + 3000,
            totalEvents: sampleData.events.length,
            totalDownloads: sampleData.resources.reduce((sum, resource) => sum + resource.downloads, 0),
            engagementRate: Math.floor(Math.random() * 20) + 75
        };
        
        const totalUsers = document.getElementById('totalUsers');
        const totalEvents = document.getElementById('totalEvents');
        const totalDownloads = document.getElementById('totalDownloads');
        const engagementRate = document.getElementById('engagementRate');
        
        if (totalUsers) totalUsers.textContent = stats.totalUsers.toLocaleString();
        if (totalEvents) totalEvents.textContent = stats.totalEvents;
        if (totalDownloads) totalDownloads.textContent = stats.totalDownloads.toLocaleString();
        if (engagementRate) engagementRate.textContent = stats.engagementRate + '%';
    }
    
    renderActivityChart() {
        const canvas = document.getElementById('activityChart');
        if (!canvas) return;
        
        // Destroy existing chart if it exists
        if (this.activityChart) {
            this.activityChart.destroy();
        }
        
        const ctx = canvas.getContext('2d');
        
        // Sample data for the last 30 days
        const labels = [];
        const userData = [];
        const eventData = [];
        
        for (let i = 29; i >= 0; i--) {
            const date = new Date();
            date.setDate(date.getDate() - i);
            labels.push(date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' }));
            userData.push(Math.floor(Math.random() * 50) + 20);
            eventData.push(Math.floor(Math.random() * 10) + 5);
        }
        
        this.activityChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: labels,
                datasets: [
                    {
                        label: 'User Registrations',
                        data: userData,
                        borderColor: 'rgb(59, 130, 246)',
                        backgroundColor: 'rgba(59, 130, 246, 0.1)',
                        tension: 0.4,
                        fill: true
                    },
                    {
                        label: 'Event Registrations',
                        data: eventData,
                        borderColor: 'rgb(16, 185, 129)',
                        backgroundColor: 'rgba(16, 185, 129, 0.1)',
                        tension: 0.4,
                        fill: true
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: true,
                        position: 'top'
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        grid: {
                            color: 'rgba(0, 0, 0, 0.05)'
                        }
                    },
                    x: {
                        grid: {
                            display: false
                        }
                    }
                }
            }
        });
    }
    
    renderRecentActivity() {
        const container = document.getElementById('adminRecentActivity');
        if (!container) return;
        
        // Simulate recent activities
        const activities = [
            {
                actor: 'John Doe',
                action: 'registered for',
                target: 'Annual Library Week 2025',
                time: '2 minutes ago',
                type: 'registration'
            },
            {
                actor: 'Dr. Rajesh Kumar',
                action: 'uploaded',
                target: 'Advanced Mathematics Notes',
                time: '15 minutes ago',
                type: 'upload'
            },
            {
                actor: 'Sarah Khan',
                action: 'downloaded',
                target: 'Data Structures Handbook',
                time: '23 minutes ago',
                type: 'download'
            },
            {
                actor: 'System',
                action: 'created',
                target: 'Weekly backup completed',
                time: '1 hour ago',
                type: 'system'
            },
            {
                actor: 'Amit Patel',
                action: 'submitted',
                target: 'Resource Request Form',
                time: '2 hours ago',
                type: 'form'
            }
        ];
        
        container.innerHTML = activities.map(activity => `
            <div class="activity-item">
                <div class="activity-icon ${activity.type}">
                    <i class="fas fa-${this.getActivityIcon(activity.type)}"></i>
                </div>
                <div class="activity-content">
                    <div class="activity-text">
                        <strong>${activity.actor}</strong> ${activity.action} 
                        <span class="activity-target">${activity.target}</span>
                    </div>
                    <div class="activity-time">${activity.time}</div>
                </div>
            </div>
        `).join('');
    }
    
    getActivityIcon(type) {
        const icons = {
            registration: 'user-plus',
            upload: 'upload',
            download: 'download',
            system: 'cog',
            form: 'file-alt'
        };
        return icons[type] || 'circle';
    }
}

// Form Manager
class FormManager {
    constructor() {
        this.forms = sampleData.forms;
    }
    
    renderForms(containerId = 'formsGrid') {
        const container = document.getElementById(containerId);
        if (!container) return;
        
        container.innerHTML = this.forms.filter(form => form.status === 'active').map(form => this.createFormCard(form)).join('');
        
        // Attach event listeners
        this.attachFormListeners(container);
    }
    
    createFormCard(form) {
        const submissionPercentage = Math.min((form.submissions / (form.target_submissions || 100)) * 100, 100);
        
        return `
            <div class="form-card" data-form-id="${form.id}">
                <div class="form-header">
                    <div class="form-category">${form.category}</div>
                    <div class="form-status ${form.status}">${form.status}</div>
                </div>
                <div class="form-content">
                    <h3 class="form-title">${form.title}</h3>
                    <p class="form-description">${form.description}</p>
                    <div class="form-stats">
                        <div class="form-stat">
                            <span class="stat-number">${form.submissions}</span>
                            <span class="stat-label">Submissions</span>
                        </div>
                        <div class="form-stat">
                            <span class="stat-number">${form.fields ? form.fields.length : 0}</span>
                            <span class="stat-label">Fields</span>
                        </div>
                    </div>
                    ${form.target_submissions ? `
                        <div class="form-progress">
                            <div class="progress-bar">
                                <div class="progress-fill" style="width: ${submissionPercentage}%"></div>
                            </div>
                            <span class="progress-text">${Math.round(submissionPercentage)}% of target reached</span>
                        </div>
                    ` : ''}
                </div>
                <div class="form-footer">
                    <button class="btn btn--primary fill-form-btn" data-form-id="${form.id}">
                        Fill Form
                    </button>
                </div>
            </div>
        `;
    }
    
    attachFormListeners(container) {
        container.querySelectorAll('.fill-form-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.stopPropagation();
                const formId = btn.dataset.formId;
                this.showFormModal(formId);
            });
        });
    }
    
    showFormModal(formId) {
        const form = this.forms.find(f => f.id === formId);
        if (!form) return;
        
        const modalTitle = document.getElementById('modalTitle');
        const modalBody = document.getElementById('modalBody');
        
        modalTitle.textContent = form.title;
        modalBody.innerHTML = this.createFormHTML(form);
        
        // Show modal
        const modal = document.getElementById('modalOverlay');
        modal.classList.add('active');
        
        // Attach form submission listener
        const formElement = modalBody.querySelector('form');
        if (formElement) {
            formElement.addEventListener('submit', (e) => {
                e.preventDefault();
                this.handleFormSubmission(form, formElement);
            });
        }
    }
    
    createFormHTML(form) {
        return `
            <div class="dynamic-form">
                <p style="margin-bottom: 24px; color: #6b7280;">${form.description}</p>
                
                <form id="dynamicForm-${form.id}">
                    ${form.fields.map(field => this.createFieldHTML(field)).join('')}
                    
                    <div class="form-actions" style="margin-top: 24px; display: flex; gap: 12px; justify-content: flex-end;">
                        <button type="button" class="btn btn--outline" onclick="document.getElementById('modalOverlay').classList.remove('active')">Cancel</button>
                        <button type="submit" class="btn btn--primary">Submit Form</button>
                    </div>
                </form>
            </div>
        `;
    }
    
    createFieldHTML(field) {
        const requiredAttr = field.required ? 'required' : '';
        const requiredMark = field.required ? '<span style="color: red;">*</span>' : '';
        
        switch (field.type) {
            case 'text':
                return `
                    <div class="form-group">
                        <label for="${field.name}">${field.label} ${requiredMark}</label>
                        <input type="text" id="${field.name}" name="${field.name}" ${requiredAttr} 
                               placeholder="${field.placeholder || ''}">
                    </div>
                `;
            
            case 'email':
                return `
                    <div class="form-group">
                        <label for="${field.name}">${field.label} ${requiredMark}</label>
                        <input type="email" id="${field.name}" name="${field.name}" ${requiredAttr} 
                               placeholder="${field.placeholder || ''}">
                    </div>
                `;
            
            case 'textarea':
                return `
                    <div class="form-group">
                        <label for="${field.name}">${field.label} ${requiredMark}</label>
                        <textarea id="${field.name}" name="${field.name}" rows="4" ${requiredAttr} 
                                  placeholder="${field.placeholder || ''}"></textarea>
                    </div>
                `;
            
            case 'select':
                return `
                    <div class="form-group">
                        <label for="${field.name}">${field.label} ${requiredMark}</label>
                        <select id="${field.name}" name="${field.name}" ${requiredAttr}>
                            <option value="">Select an option</option>
                            ${field.options ? field.options.map(option => `<option value="${option}">${option}</option>`).join('') : ''}
                        </select>
                    </div>
                `;
            
            case 'radio':
                return `
                    <div class="form-group">
                        <label>${field.label} ${requiredMark}</label>
                        <div class="radio-group">
                            ${field.options ? field.options.map(option => `
                                <label class="radio-option">
                                    <input type="radio" name="${field.name}" value="${option}" ${requiredAttr}>
                                    <span>${option}</span>
                                </label>
                            `).join('') : ''}
                        </div>
                    </div>
                `;
            
            case 'checkbox':
                return `
                    <div class="form-group">
                        <label class="checkbox">
                            <input type="checkbox" name="${field.name}" ${requiredAttr}>
                            <span class="checkmark"></span>
                            ${field.label} ${requiredMark}
                        </label>
                    </div>
                `;
            
            case 'rating':
                return `
                    <div class="form-group">
                        <label>${field.label} ${requiredMark}</label>
                        <div class="rating-input" data-max="${field.max || 5}">
                            ${Array.from({length: field.max || 5}, (_, i) => `
                                <button type="button" class="star-btn" data-rating="${i + 1}">
                                    <i class="fas fa-star"></i>
                                </button>
                            `).join('')}
                        </div>
                        <input type="hidden" name="${field.name}" ${requiredAttr}>
                    </div>
                `;
            
            case 'date':
                return `
                    <div class="form-group">
                        <label for="${field.name}">${field.label} ${requiredMark}</label>
                        <input type="date" id="${field.name}" name="${field.name}" ${requiredAttr}
                               min="${field.min || ''}" max="${field.max || ''}">
                    </div>
                `;
            
            default:
                return `
                    <div class="form-group">
                        <label for="${field.name}">${field.label} ${requiredMark}</label>
                        <input type="text" id="${field.name}" name="${field.name}" ${requiredAttr}>
                    </div>
                `;
        }
    }
    
    handleFormSubmission(form, formElement) {
        const user = appState.getState('currentUser');
        if (!user) {
            authManager.showNotification('Please login to submit forms', 'warning');
            return;
        }
        
        // Collect form data
        const formData = new FormData(formElement);
        const data = {};
        
        for (const [key, value] of formData.entries()) {
            data[key] = value;
        }
        
        // Handle rating fields
        const ratingInputs = formElement.querySelectorAll('.rating-input');
        ratingInputs.forEach(ratingInput => {
            const hiddenInput = ratingInput.nextElementSibling;
            if (hiddenInput && hiddenInput.type === 'hidden') {
                const selectedRating = ratingInput.querySelector('.star-btn.selected');
                data[hiddenInput.name] = selectedRating ? selectedRating.dataset.rating : '';
            }
        });
        
        // Simulate form submission
        setTimeout(() => {
            // Increment form submission count
            form.submissions++;
            
            // Show success message
            authManager.showNotification('Form submitted successfully!', 'success');
            
            // Close modal
            document.getElementById('modalOverlay').classList.remove('active');
            
            // Re-render forms to show updated submission count
            this.renderForms();
        }, 1000);
    }
}

// Page Content Manager
class ContentManager {
    constructor() {}
    
    renderAnnouncementsForLanding() {
        const container = document.getElementById('landingAnnouncements');
        if (!container) return;
        
        const announcements = sampleData.announcements.slice(0, 3);
        
        container.innerHTML = announcements.map(announcement => `
            <div class="announcement-card ${announcement.priority}">
                <div class="announcement-header">
                    <div class="announcement-category">${announcement.category}</div>
                    <div class="announcement-priority ${announcement.priority}">${announcement.priority}</div>
                </div>
                <div class="announcement-content">
                    <h3>${announcement.title}</h3>
                    <p>${announcement.content}</p>
                    <div class="announcement-meta">
                        <span class="author">By ${announcement.author}</span>
                        <span class="date">${new Date(announcement.date).toLocaleDateString()}</span>
                    </div>
                </div>
                ${announcement.image ? `
                    <div class="announcement-image">
                        <img src="${announcement.image}" alt="${announcement.title}">
                    </div>
                ` : ''}
            </div>
        `).join('');
    }
    
    renderEventsForLanding() {
        const container = document.getElementById('landingEvents');
        if (!container) return;
        
        const featuredEvents = sampleData.events.slice(0, 3);
        
        container.innerHTML = featuredEvents.map(event => `
            <div class="featured-event-card" data-event-id="${event.id}">
                <img src="${event.image}" alt="${event.title}" class="event-image">
                <div class="event-content">
                    <div class="event-meta">
                        <span class="event-category">${event.category}</span>
                        <span class="event-date">${new Date(event.start_time).toLocaleDateString()}</span>
                    </div>
                    <h3>${event.title}</h3>
                    <p>${event.description}</p>
                    <div class="event-details">
                        <div class="event-detail">
                            <i class="fas fa-map-marker-alt"></i>
                            <span>${event.location}</span>
                        </div>
                        <div class="event-detail">
                            <i class="fas fa-users"></i>
                            <span>${event.registered}/${event.capacity} registered</span>
                        </div>
                    </div>
                    <div class="event-footer">
                        <span class="event-price">${event.registration_fee === 0 ? 'Free' : `₹${event.registration_fee}`}</span>
                        <button class="btn btn--primary btn--sm">Learn More</button>
                    </div>
                </div>
            </div>
        `).join('');
        
        // Attach click listeners
        container.querySelectorAll('.featured-event-card').forEach(card => {
            card.addEventListener('click', () => {
                const eventId = card.dataset.eventId;
                eventsManager.showEventDetails(eventId);
            });
        });
    }
    
    renderTestimonialsForLanding() {
        const container = document.getElementById('landingTestimonials');
        if (!container) return;
        
        const testimonials = [
            {
                name: "Aarti Sharma",
                department: "Computer Science Engineering",
                year: "Final Year",
                image: "https://images.unsplash.com/photo-1494790108755-2616b612b786?w=150&h=150&fit=crop&crop=face",
                testimonial: "The SLC has transformed our library experience. The digital resources and PARTH AI assistant have been incredibly helpful for my research work.",
                rating: 5
            },
            {
                name: "Rohit Kumar",
                department: "Mechanical Engineering",
                year: "3rd Year",
                image: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=150&h=150&fit=crop&crop=face",
                testimonial: "Excellent initiative by the student body. The resource sharing platform and study room booking system have made group studies much more efficient.",
                rating: 5
            },
            {
                name: "Priya Gupta",
                department: "Electronics & Communication",
                year: "2nd Year",
                image: "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=150&h=150&fit=crop&crop=face",
                testimonial: "The workshops and training sessions organized by SLC have enhanced my technical skills significantly. The team is very responsive and helpful.",
                rating: 4
            }
        ];
        
        container.innerHTML = testimonials.map(testimonial => `
            <div class="testimonial-card">
                <div class="testimonial-header">
                    <img src="${testimonial.image}" alt="${testimonial.name}" class="testimonial-avatar">
                    <div class="testimonial-info">
                        <h4>${testimonial.name}</h4>
                        <p>${testimonial.department}</p>
                        <p>${testimonial.year}</p>
                    </div>
                </div>
                <div class="testimonial-content">
                    <div class="testimonial-rating">
                        ${'★'.repeat(testimonial.rating)}${'☆'.repeat(5 - testimonial.rating)}
                    </div>
                    <p>"${testimonial.testimonial}"</p>
                </div>
            </div>
        `).join('');
    }
    
    renderSLCTeam() {
        const executiveContainer = document.getElementById('executiveTeam');
        const committeeContainer = document.getElementById('committeeMembers');
        
        if (executiveContainer) {
            const executives = sampleData.slc_members.filter(member => 
                ['President', 'Vice President', 'Secretary', 'Treasurer'].includes(member.position)
            );
            
            executiveContainer.innerHTML = executives.map(member => `
                <div class="team-member-card">
                    <img src="${member.image}" alt="${member.name}" class="member-image">
                    <div class="member-info">
                        <h4>${member.name}</h4>
                        <div class="member-position">${member.position}</div>
                        <div class="member-department">${member.department}</div>
                        <div class="member-year">${member.year}</div>
                        <p class="member-bio">${member.bio}</p>
                        ${member.achievements ? `
                            <div class="member-achievements">
                                ${member.achievements.map(achievement => `
                                    <span class="achievement-badge">${achievement}</span>
                                `).join('')}
                            </div>
                        ` : ''}
                        <div class="member-contact">
                            <a href="mailto:${member.email}" class="contact-link">
                                <i class="fas fa-envelope"></i>
                            </a>
                        </div>
                    </div>
                </div>
            `).join('');
        }
        
        if (committeeContainer) {
            // Add more committee members
            const committeeMembers = [
                {
                    name: "Amit Kumar Singh",
                    position: "Technical Committee Head",
                    department: "Computer Science Engineering",
                    year: "3rd Year",
                    image: "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=200&h=200&fit=crop&crop=face"
                },
                {
                    name: "Pooja Mishra",
                    position: "Event Coordination Head",
                    department: "Electronics & Communication",
                    year: "2nd Year",
                    image: "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=200&h=200&fit=crop&crop=face"
                },
                {
                    name: "Vishal Gupta",
                    position: "Resource Management Head",
                    department: "Electrical Engineering",
                    year: "Final Year",
                    image: "https://images.unsplash.com/photo-1507591064344-4c6ce005b128?w=200&h=200&fit=crop&crop=face"
                }
            ];
            
            committeeContainer.innerHTML = committeeMembers.map(member => `
                <div class="committee-member-card">
                    <img src="${member.image}" alt="${member.name}" class="member-image">
                    <div class="member-info">
                        <h4>${member.name}</h4>
                        <div class="member-position">${member.position}</div>
                        <div class="member-department">${member.department}</div>
                        <div class="member-year">${member.year}</div>
                    </div>
                </div>
            `).join('');
        }
    }
}

// Global manager instances
let authManager;
let pageManager;
let eventsManager;
let resourcesManager;
let libraryManager;
let chatManager;
let dashboardManager;
let formManager;
let contentManager;

// Application Initialization
document.addEventListener('DOMContentLoaded', function() {
    console.log('SLC MMMUT Website Loading...');
    
    // Initialize managers
    authManager = new AuthManager();
    pageManager = new PageManager();
    eventsManager = new EventsManager();
    resourcesManager = new ResourcesManager();
    libraryManager = new LibraryManager();
    chatManager = new ChatManager();
    dashboardManager = new DashboardManager();
    formManager = new FormManager();
    contentManager = new ContentManager();
    
    // Initialize the application
    initializeApp();
    
    console.log('SLC MMMUT Website Loaded Successfully!');
});

function initializeApp() {
    // Hide loading screen
    setTimeout(() => {
        const loadingScreen = document.getElementById('loadingScreen');
        if (loadingScreen) {
            loadingScreen.classList.add('hidden');
        }
    }, 1500);
    
    // Setup event listeners
    setupGlobalEventListeners();
    
    // Initialize page content
    initializePageContent();
    
    // Check for existing user session
    if (appState.getState('isAuthenticated') && appState.getState('currentUser')) {
        authManager.updateUIForAuthenticatedUser(appState.getState('currentUser'));
        
        const user = appState.getState('currentUser');
        if (user.role === 'main_admin' || user.role === 'executive') {
            // If admin is logged in, show admin panel
            authManager.switchPanel('admin');
            authManager.showPage('admin-dashboard');
        }
    }
}

function setupGlobalEventListeners() {
    // Navigation event listeners
    document.addEventListener('click', function(e) {
        // Handle navigation links
        if (e.target.matches('[data-page]')) {
            e.preventDefault();
            const pageId = e.target.dataset.page;
            authManager.showPage(pageId);
        }
        
        // Handle login/register buttons
        if (e.target.matches('#loginBtn, #showLogin')) {
            e.preventDefault();
            authManager.showPage('user-login');
        }
        
        if (e.target.matches('#registerBtn, #showRegister')) {
            e.preventDefault();
            authManager.showPage('user-register');
        }
        
        if (e.target.matches('#adminAccessBtn')) {
            e.preventDefault();
            authManager.switchPanel('admin');
            authManager.showPage('admin-login');
        }
        
        if (e.target.matches('#backToUserPanel, #backToHome, #backToHomeFromRegister')) {
            e.preventDefault();
            authManager.switchPanel('user');
            authManager.showPage('landing');
        }
        
        // Handle logout
        if (e.target.matches('#logoutBtn, #adminLogoutBtn')) {
            e.preventDefault();
            authManager.logout();
        }
        
        // Handle modal close
        if (e.target.matches('#modalClose, .modal-overlay')) {
            if (e.target === e.currentTarget || e.target.matches('#modalClose')) {
                document.getElementById('modalOverlay').classList.remove('active');
            }
        }
        
        // Handle notification toast close
        if (e.target.matches('.toast-close')) {
            e.target.closest('.notification-toast').classList.remove('show');
        }
        
        // Handle test admin logins
        if (e.target.matches('#testMainAdmin')) {
            e.preventDefault();
            document.getElementById('adminEmail').value = 'rajesh.kumar@mmmut.ac.in';
            document.getElementById('adminPassword').value = 'admin123';
        }
        
        if (e.target.matches('#testExecutive')) {
            e.preventDefault();
            document.getElementById('adminEmail').value = 'aarti.patel@mmmut.ac.in';
            document.getElementById('adminPassword').value = 'exec123';
        }
        
        // Handle quick access items
        if (e.target.closest('.quick-access-item')) {
            const pageId = e.target.closest('.quick-access-item').dataset.page;
            if (pageId) {
                authManager.showPage(pageId);
            }
        }
        
        // Handle hero buttons
        if (e.target.matches('#heroGetStarted')) {
            const user = appState.getState('currentUser');
            if (user) {
                authManager.showPage('user-dashboard');
            } else {
                authManager.showPage('user-login');
            }
        }
        
        if (e.target.matches('#heroLearnMore')) {
            authManager.showPage('about-slc');
        }
    });
    
    // Form submissions
    document.addEventListener('submit', function(e) {
        if (e.target.matches('#userLoginForm')) {
            e.preventDefault();
            handleUserLogin(e.target);
        }
        
        if (e.target.matches('#userRegisterForm')) {
            e.preventDefault();
            handleUserRegistration(e.target);
        }
        
        if (e.target.matches('#adminLoginForm')) {
            e.preventDefault();
            handleAdminLogin(e.target);
        }
        
        if (e.target.matches('#chatForm')) {
            e.preventDefault();
            handleChatSubmission(e.target);
        }
        
        if (e.target.matches('#contactForm')) {
            e.preventDefault();
            handleContactForm(e.target);
        }
    });
    
    // Search and filter inputs
    document.addEventListener('input', function(e) {
        if (e.target.matches('#eventsSearch')) {
            debounce(() => {
                const filters = getEventFilters();
                eventsManager.filterEvents(filters);
            }, 300)();
        }
        
        if (e.target.matches('#resourcesSearch')) {
            debounce(() => {
                const filters = getResourceFilters();
                resourcesManager.filterResources(filters);
            }, 300)();
        }
        
        if (e.target.matches('#librarySearch')) {
            debounce(() => {
                const filters = getLibraryFilters();
                libraryManager.filterBooks(filters);
            }, 300)();
        }
    });
    
    document.addEventListener('change', function(e) {
        if (e.target.matches('#categoryFilter, #dateFilter')) {
            const filters = getEventFilters();
            eventsManager.filterEvents(filters);
        }
        
        if (e.target.matches('#resourceCategoryFilter, #resourceTypeFilter, #resourceSortFilter')) {
            const filters = getResourceFilters();
            resourcesManager.filterResources(filters);
        }
        
        if (e.target.matches('#libraryCategoryFilter, #availabilityFilter')) {
            const filters = getLibraryFilters();
            libraryManager.filterBooks(filters);
        }
    });
    
    // Chat-related event listeners
    document.addEventListener('click', function(e) {
        if (e.target.matches('#clearChat')) {
            chatManager.clearChat();
        }
        
        if (e.target.matches('#exportChat')) {
            chatManager.exportChat();
        }
        
        if (e.target.matches('.suggestion-btn')) {
            const message = e.target.dataset.message;
            document.getElementById('chatInput').value = message;
            document.getElementById('chatForm').dispatchEvent(new Event('submit'));
        }
        
        // Handle rating inputs in forms
        if (e.target.matches('.star-btn')) {
            const ratingContainer = e.target.closest('.rating-input');
            const rating = parseInt(e.target.dataset.rating);
            
            // Update visual state
            const stars = ratingContainer.querySelectorAll('.star-btn');
            stars.forEach((star, index) => {
                if (index < rating) {
                    star.classList.add('selected');
                } else {
                    star.classList.remove('selected');
                }
            });
            
            // Update hidden input
            const hiddenInput = ratingContainer.nextElementSibling;
            if (hiddenInput && hiddenInput.type === 'hidden') {
                hiddenInput.value = rating;
            }
        }
    });
    
    // Profile tab switching
    document.addEventListener('click', function(e) {
        if (e.target.matches('.tab-btn')) {
            const targetTab = e.target.dataset.tab;
            
            // Update tab buttons
            document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
            e.target.classList.add('active');
            
            // Update tab panels
            document.querySelectorAll('.tab-panel').forEach(panel => panel.classList.remove('active'));
            document.getElementById(targetTab).classList.add('active');
        }
    });
    
    // Mobile menu toggle
    document.addEventListener('click', function(e) {
        if (e.target.matches('#mobileMenuToggle')) {
            const menu = document.getElementById('userNavMenu');
            menu.classList.toggle('active');
        }
    });
}

function initializePageContent() {
    // Register page handlers
    pageManager.registerPageHandler('landing', () => {
        contentManager.renderAnnouncementsForLanding();
        contentManager.renderEventsForLanding();
        contentManager.renderTestimonialsForLanding();
    });
    
    pageManager.registerPageHandler('user-dashboard', () => {
        dashboardManager.renderUserDashboard();
    });
    
    pageManager.registerPageHandler('events', () => {
        eventsManager.renderEvents();
    });
    
    pageManager.registerPageHandler('resources', () => {
        resourcesManager.renderResources();
    });
    
    pageManager.registerPageHandler('library', () => {
        libraryManager.renderBooks();
    });
    
    pageManager.registerPageHandler('forms', () => {
        formManager.renderForms();
    });
    
    pageManager.registerPageHandler('about-slc', () => {
        contentManager.renderSLCTeam();
    });
    
    pageManager.registerPageHandler('admin-dashboard', () => {
        dashboardManager.renderAdminDashboard();
    });
    
    pageManager.registerPageHandler('admin-help', () => {
        const user = appState.getState('currentUser');
        if (user) {
            dashboardManager.updateAdminUIForRole(user.role);
        }
    });
    
    // Initialize landing page content
    contentManager.renderAnnouncementsForLanding();
    contentManager.renderEventsForLanding();
    contentManager.renderTestimonialsForLanding();
    
    // Initialize PARTH AI with welcome message
    chatManager.messages.push({
        type: 'bot',
        content: chatManager.predefinedResponses.greetings[0],
        timestamp: new Date()
    });
    chatManager.renderMessages();
}

// Form handlers
async function handleUserLogin(form) {
    const formData = new FormData(form);
    const email = formData.get('email');
    const password = formData.get('password');
    
    const success = await authManager.loginWithEmail(email, password);
    if (success) {
        form.reset();
    }
}

async function handleUserRegistration(form) {
    const formData = new FormData(form);
    
    // Basic validation
    const password = formData.get('password');
    const confirmPassword = formData.get('confirmPassword');
    
    if (password !== confirmPassword) {
        authManager.showNotification('Passwords do not match', 'error');
        return;
    }
    
    const userData = {
        firstName: formData.get('firstName'),
        lastName: formData.get('lastName'),
        email: formData.get('email'),
        department: formData.get('department'),
        year: formData.get('year'),
        rollNumber: formData.get('rollNumber'),
        password: password
    };
    
    const success = await authManager.registerWithEmail(userData);
    if (success) {
        form.reset();
    }
}

async function handleAdminLogin(form) {
    const formData = new FormData(form);
    const email = formData.get('email');
    const password = formData.get('password');
    
    // Check admin credentials
    const adminUser = sampleData.users.find(user => 
        user.email === email && 
        (user.role === 'main_admin' || user.role === 'executive')
    );
    
    if (adminUser && authManager.validatePassword(password)) {
        authManager.setCurrentUser(adminUser);
        authManager.showNotification('Admin login successful!', 'success');
        authManager.showPage('admin-dashboard');
        form.reset();
    } else {
        authManager.showNotification('Invalid admin credentials', 'error');
    }
}

function handleChatSubmission(form) {
    const input = form.querySelector('#chatInput');
    const message = input.value.trim();
    
    if (message) {
        chatManager.sendMessage(message);
        input.value = '';
    }
}

function handleContactForm(form) {
    const formData = new FormData(form);
    
    // Simulate form submission
    setTimeout(() => {
        authManager.showNotification('Thank you for your message! We\'ll get back to you soon.', 'success');
        form.reset();
    }, 1000);
}

// Utility functions
function getEventFilters() {
    return {
        search: document.getElementById('eventsSearch')?.value || '',
        category: document.getElementById('categoryFilter')?.value || '',
        dateRange: document.getElementById('dateFilter')?.value || ''
    };
}

function getResourceFilters() {
    return {
        search: document.getElementById('resourcesSearch')?.value || '',
        category: document.getElementById('resourceCategoryFilter')?.value || '',
        type: document.getElementById('resourceTypeFilter')?.value || '',
        sort: document.getElementById('resourceSortFilter')?.value || 'newest'
    };
}

function getLibraryFilters() {
    return {
        search: document.getElementById('librarySearch')?.value || '',
        category: document.getElementById('libraryCategoryFilter')?.value || '',
        availability: document.getElementById('availabilityFilter')?.value || ''
    };
}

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

// Google Sign-In callback function (global scope for Google API)
window.handleGoogleSignIn = function(response) {
    if (authManager) {
        authManager.handleGoogleSignIn(response);
    }
};

// Make managers available globally for debugging
window.slcApp = {
    authManager,
    pageManager,
    eventsManager,
    resourcesManager,
    libraryManager,
    chatManager,
    dashboardManager,
    formManager,
    contentManager,
    appState
};

console.log('SLC MMMUT Application Initialized Successfully!');
'''

# Write the JavaScript file
js_file_path = os.path.join(project_name, 'assets/js/app.js')
with open(js_file_path, 'w', encoding='utf-8') as f:
    f.write(js_content)

print("JavaScript file created successfully!")
print(f"JavaScript file size: {len(js_content)} characters")
print(f"File saved to: {js_file_path}")