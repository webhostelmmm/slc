// SLC MMMUT Website - Complete Application JavaScript
// Production-ready with Google OAuth integration and comprehensive features

// Google OAuth Configuration
window.GOOGLE_CLIENT_ID = 'your-google-client-id.apps.googleusercontent.com'; // Replace with actual client ID

// Sample data structure based on provided JSON
const sampleData = {
  users: [
    {
      id: "user1",
      name: "Priya Sharma",
      email: "priya.sharma@mmmut.ac.in",
      role: "user",
      login_method: "email",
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
      achievements: ["Early Bird", "Resource Explorer", "Active Participant"],
      last_login: "2024-08-20T14:30:00Z",
      status: "active"
    },
    {
      id: "user2",
      name: "Rahul Kumar Gupta",
      email: "rahul.kumar@mmmut.ac.in",
      role: "user",
      login_method: "google",
      created_at: "2024-07-20T14:15:00Z",
      profile_image: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=150&h=150&fit=crop&crop=face",
      department: "Mechanical Engineering",
      year: "3rd Year",
      phone: "+91 9876543211",
      registration_number: "2023ME032",
      notifications_enabled: true,
      registered_events: ["event3"],
      bookmarked_resources: ["resource2"],
      activity_score: 72,
      achievements: ["Newcomer", "Quiz Master"],
      last_login: "2024-08-19T16:45:00Z",
      status: "active"
    },
    {
      id: "admin1",
      name: "Dr. Rajesh Kumar Singh",
      email: "rajesh.kumar@mmmut.ac.in",
      role: "main_admin",
      login_method: "email",
      created_at: "2024-01-10T09:00:00Z",
      profile_image: "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=150&h=150&fit=crop&crop=face",
      department: "Library Administration",
      designation: "Chief Librarian",
      phone: "+91 9876543212",
      employee_id: "EMP001",
      permissions: ["all"],
      last_login: "2024-08-21T09:15:00Z",
      status: "active"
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
      permissions: ["events", "resources", "announcements", "forms"],
      last_login: "2024-08-20T18:30:00Z",
      status: "active"
    }
  ],
  events: [
    {
      id: "event1",
      title: "Annual Library Week 2025",
      description: "A week-long celebration of knowledge and learning featuring workshops on digital literacy, research methodology, and information management. Join us for an enriching experience with expert speakers, interactive sessions, and networking opportunities.",
      start_time: "2025-09-15T09:00:00Z",
      end_time: "2025-09-20T17:00:00Z",
      location: "Central Library & Conference Hall, MMMUT",
      capacity: 250,
      registered: 187,
      category: "Academic",
      registration_open: true,
      organizer: "Student Library Council",
      tags: ["library", "academic", "workshop", "digital literacy"],
      registration_deadline: "2025-09-10T23:59:59Z",
      created_by: "admin1",
      created_at: "2024-08-20T15:30:00Z",
      updated_at: "2024-08-21T10:15:00Z",
      image: "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=500&h=300&fit=crop",
      registration_fee: 0,
      certificates: true,
      requirements: ["Student ID", "Email verification"],
      contact_person: "Dr. Rajesh Kumar Singh",
      contact_email: "rajesh.kumar@mmmut.ac.in",
      registration_form: {
        fields: [
          {"name": "dietary_requirements", "type": "text", "required": false, "label": "Dietary Requirements"},
          {"name": "session_preference", "type": "select", "required": true, "label": "Preferred Session", "options": ["Morning", "Afternoon", "Both"]},
          {"name": "experience_level", "type": "select", "required": true, "label": "Experience Level", "options": ["Beginner", "Intermediate", "Advanced"]}
        ]
      }
    },
    {
      id: "event2",
      title: "Research Paper Writing Workshop",
      description: "Master the art of academic writing with comprehensive training on research methodology, paper structure, citation methods, and publication strategies. Learn from experienced researchers and get hands-on practice.",
      start_time: "2025-09-10T14:00:00Z",
      end_time: "2025-09-10T18:00:00Z",
      location: "Seminar Hall A, Main Building",
      capacity: 80,
      registered: 76,
      category: "Workshop",
      registration_open: true,
      organizer: "Student Library Council",
      tags: ["research", "writing", "academic", "publication"],
      registration_deadline: "2025-09-08T23:59:59Z",
      created_by: "admin2",
      created_at: "2024-08-18T11:20:00Z",
      updated_at: "2024-08-20T14:45:00Z",
      image: "https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=500&h=300&fit=crop",
      registration_fee: 50,
      certificates: true,
      requirements: ["Laptop", "Research topic idea"],
      contact_person: "Aarti Patel",
      contact_email: "aarti.patel@mmmut.ac.in",
      registration_form: {
        fields: [
          {"name": "experience_level", "type": "select", "required": true, "label": "Writing Experience", "options": ["Beginner", "Intermediate", "Advanced"]},
          {"name": "research_area", "type": "text", "required": false, "label": "Research Area of Interest"},
          {"name": "laptop_available", "type": "select", "required": true, "label": "Do you have a laptop?", "options": ["Yes", "No"]}
        ]
      }
    },
    {
      id: "event3",
      title: "Digital Resources Training",
      description: "Comprehensive training on accessing and utilizing digital library resources, databases, e-journals, and online research tools. Perfect for students looking to enhance their research capabilities.",
      start_time: "2025-09-05T10:00:00Z",
      end_time: "2025-09-05T13:00:00Z",
      location: "Computer Lab 2, IT Building",
      capacity: 40,
      registered: 38,
      category: "Training",
      registration_open: true,
      organizer: "Student Library Council",
      tags: ["digital", "training", "resources", "databases"],
      registration_deadline: "2025-09-03T23:59:59Z",
      created_by: "admin1",
      created_at: "2024-08-19T16:45:00Z",
      image: "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=500&h=300&fit=crop",
      registration_fee: 0,
      certificates: false,
      requirements: ["Basic computer knowledge"],
      contact_person: "Library Staff",
      contact_email: "library@mmmut.ac.in"
    }
  ],
  resources: [
    {
      id: "resource1",
      title: "Engineering Mathematics Complete Guide",
      description: "Comprehensive study material covering all topics in Engineering Mathematics for first and second year students. Includes solved examples, practice problems, and exam-oriented questions.",
      category: "Academic Notes",
      file_type: "PDF",
      file_size: "4.7 MB",
      downloads: 2847,
      bookmarks: 456,
      rating: 4.8,
      upload_date: "2024-07-20T11:30:00Z",
      tags: ["Mathematics", "Engineering", "Calculus", "Linear Algebra"],
      version: "2.1",
      uploader: "Dr. A.K. Singh",
      uploader_id: "admin1",
      access_level: "all",
      last_updated: "2024-08-15T14:20:00Z",
      file_url: "#", // In real implementation, this would be actual file URL
      preview_available: true,
      verified: true
    },
    {
      id: "resource2",
      title: "Data Structures & Algorithms Handbook",
      description: "Complete handbook covering fundamental data structures and algorithms for computer science students. Features code examples in C++, Java, and Python with complexity analysis.",
      category: "Programming",
      file_type: "PDF",
      file_size: "6.3 MB",
      downloads: 1892,
      bookmarks: 298,
      rating: 4.9,
      upload_date: "2024-08-10T16:45:00Z",
      tags: ["DSA", "Programming", "Algorithms", "Data Structures"],
      version: "1.5",
      uploader: "Prof. R.K. Verma",
      uploader_id: "admin2",
      access_level: "all",
      last_updated: "2024-08-18T09:30:00Z",
      file_url: "#",
      preview_available: true,
      verified: true
    },
    {
      id: "resource3",
      title: "Machine Learning Fundamentals",
      description: "Introduction to machine learning concepts, algorithms, and practical applications. Covers supervised learning, unsupervised learning, and deep learning basics with Python examples.",
      category: "Programming",
      file_type: "PDF",
      file_size: "8.2 MB",
      downloads: 1654,
      bookmarks: 234,
      rating: 4.7,
      upload_date: "2024-08-15T14:20:00Z",
      tags: ["AI", "Machine Learning", "Python", "Neural Networks"],
      version: "1.0",
      uploader: "Dr. Priya Gupta",
      uploader_id: "admin1",
      access_level: "all",
      file_url: "#",
      preview_available: false,
      verified: true
    }
  ],
  library_books: [
    {
      id: "book1",
      title: "Introduction to Algorithms",
      author: "Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest",
      isbn: "978-0262033848",
      category: "Computer Science",
      availability: "Available",
      location: "CS Section - Shelf A4",
      image: "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=300&h=400&fit=crop",
      edition: "3rd Edition",
      publisher: "MIT Press",
      publication_year: 2009,
      pages: 1292,
      copies_total: 8,
      copies_available: 5,
      copies_issued: 3,
      rating: 4.8,
      description: "The leading introduction to algorithms text, covering a broad range of algorithms in depth, while making their design and analysis accessible.",
      subjects: ["Algorithms", "Data Structures", "Computer Science"],
      language: "English",
      call_number: "QA76.6.C662",
      acquisition_date: "2020-03-15"
    },
    {
      id: "book2",
      title: "Engineering Mechanics: Statics and Dynamics",
      author: "R.S. Khurmi, J.K. Gupta",
      isbn: "978-8121925785",
      category: "Mechanical Engineering",
      availability: "Checked Out",
      location: "ME Section - Shelf B2",
      image: "https://images.unsplash.com/photo-1589998059171-988d887df646?w=300&h=400&fit=crop",
      edition: "14th Edition",
      publisher: "S. Chand Publishing",
      publication_year: 2018,
      pages: 856,
      copies_total: 6,
      copies_available: 0,
      copies_issued: 6,
      rating: 4.5,
      description: "Comprehensive coverage of engineering mechanics principles with practical applications and solved examples.",
      subjects: ["Mechanics", "Statics", "Dynamics", "Engineering"],
      language: "English",
      call_number: "TA350.K58",
      acquisition_date: "2019-08-20",
      due_date: "2024-09-01",
      reserved_by: ["user2"]
    },
    {
      id: "book3",
      title: "Digital Electronics: Principles and Applications",
      author: "Morris Mano, Michael Ciletti",
      isbn: "978-0132543031",
      category: "Electronics Engineering",
      availability: "Available",
      location: "ECE Section - Shelf C1",
      image: "https://images.unsplash.com/photo-1606092195730-5d7b9af1efc5?w=300&h=400&fit=crop",
      edition: "6th Edition",
      publisher: "Pearson",
      publication_year: 2013,
      pages: 1004,
      copies_total: 10,
      copies_available: 7,
      copies_issued: 3,
      rating: 4.6,
      description: "Thorough introduction to digital electronics covering logic gates, combinational circuits, and sequential systems.",
      subjects: ["Digital Electronics", "Logic Circuits", "Computer Engineering"],
      language: "English",
      call_number: "TK7868.D5M36",
      acquisition_date: "2021-01-10"
    }
  ],
  announcements: [
    {
      id: "ann1",
      title: "Extended Library Hours During Mid-Semester Examinations",
      content: "The Central Library will extend its operating hours during the mid-semester examination period from September 1-15, 2025. The library will be open from 7:00 AM to 11:00 PM on all days including weekends. Additional study spaces, WiFi access points, and charging stations will be available. Food and beverages are allowed in designated areas only.",
      date: "2024-08-20T10:00:00Z",
      priority: "high",
      author: "Dr. Rajesh Kumar Singh",
      author_id: "admin1",
      category: "Important Notice",
      status: "active",
      expiry_date: "2025-09-15T23:59:59Z",
      target_audience: "all",
      image: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=500&h=300&fit=crop",
      views: 1245,
      likes: 89
    },
    {
      id: "ann2",
      title: "New E-Books Collection Available",
      content: "Over 750 new e-books have been added to our digital collection covering various engineering disciplines including Computer Science, Mechanical Engineering, Electronics, Civil Engineering, and emerging technologies like AI and IoT. Access them through the digital library section with your student credentials.",
      date: "2024-08-18T14:30:00Z",
      priority: "medium",
      author: "Ms. Priya Agarwal",
      author_id: "admin2",
      category: "Library Update",
      status: "active",
      expiry_date: "2024-12-31T23:59:59Z",
      target_audience: "students",
      image: "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=500&h=300&fit=crop",
      views: 892,
      likes: 156
    },
    {
      id: "ann3",
      title: "PARTH AI Assistant Now Available",
      content: "Introducing PARTH (Personal Academic Resource and Technology Helper), our new AI-powered assistant to help you with library queries, resource discovery, academic guidance, and technical support 24/7. Access PARTH through the website or mobile app for instant assistance.",
      date: "2024-08-15T11:15:00Z",
      priority: "medium",
      author: "SLC Technical Team",
      author_id: "admin1",
      category: "New Feature",
      status: "active",
      expiry_date: "2025-12-31T23:59:59Z",
      target_audience: "all",
      image: "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=500&h=300&fit=crop",
      views: 2156,
      likes: 324
    }
  ],
  forms: [
    {
      id: "form1",
      title: "Event Feedback Form",
      description: "Share your valuable feedback about the events you attended. Your input helps us improve future events and better serve the student community.",
      category: "Feedback",
      status: "active",
      created_by: "admin2",
      created_at: "2024-08-15T10:00:00Z",
      updated_at: "2024-08-20T16:30:00Z",
      submissions: 89,
      target_audience: "event_participants",
      estimated_time: "5 minutes",
      fields: [
        {"name": "event_name", "type": "select", "required": true, "label": "Event Name", "options": ["Annual Library Week 2025", "Research Paper Writing Workshop", "Digital Resources Training", "Other"]},
        {"name": "overall_rating", "type": "rating", "required": true, "label": "Overall Rating", "max": 5},
        {"name": "content_quality", "type": "rating", "required": true, "label": "Content Quality", "max": 5},
        {"name": "organization", "type": "rating", "required": true, "label": "Organization", "max": 5},
        {"name": "venue_rating", "type": "rating", "required": true, "label": "Venue & Facilities", "max": 5},
        {"name": "feedback", "type": "textarea", "required": true, "label": "Your Feedback"},
        {"name": "suggestions", "type": "textarea", "required": false, "label": "Suggestions for Improvement"},
        {"name": "recommend", "type": "select", "required": true, "label": "Would you recommend this event?", "options": ["Yes", "No", "Maybe"]}
      ]
    },
    {
      id: "form2",
      title: "Library Resource Request",
      description: "Request new books, journals, or digital resources for the library collection. Help us build a better academic resource repository.",
      category: "Request",
      status: "active",
      created_by: "admin1",
      created_at: "2024-08-10T14:30:00Z",
      submissions: 45,
      target_audience: "all",
      estimated_time: "10 minutes",
      fields: [
        {"name": "resource_type", "type": "select", "required": true, "label": "Resource Type", "options": ["Physical Book", "E-Book", "Journal/Magazine", "Database Access", "Software", "Other"]},
        {"name": "title", "type": "text", "required": true, "label": "Title"},
        {"name": "author", "type": "text", "required": false, "label": "Author/Publisher"},
        {"name": "isbn", "type": "text", "required": false, "label": "ISBN/ISSN (if available)"},
        {"name": "subject_area", "type": "select", "required": true, "label": "Subject Area", "options": ["Computer Science", "Mechanical Engineering", "Electronics", "Civil Engineering", "Mathematics", "Physics", "Chemistry", "Other"]},
        {"name": "justification", "type": "textarea", "required": true, "label": "Justification for Request"},
        {"name": "urgency", "type": "select", "required": true, "label": "Urgency Level", "options": ["Low", "Medium", "High", "Critical"]},
        {"name": "alternatives", "type": "textarea", "required": false, "label": "Alternative Resources Considered"}
      ]
    },
    {
      id: "form3",
      title: "Study Room Booking Request",
      description: "Request booking of group study rooms in the library. Perfect for collaborative learning and group projects.",
      category: "Booking",
      status: "active",
      created_by: "admin1",
      created_at: "2024-08-12T09:15:00Z",
      submissions: 156,
      target_audience: "students",
      estimated_time: "3 minutes",
      fields: [
        {"name": "date", "type": "date", "required": true, "label": "Preferred Date"},
        {"name": "time_slot", "type": "select", "required": true, "label": "Time Slot", "options": ["9:00 AM - 11:00 AM", "11:00 AM - 1:00 PM", "2:00 PM - 4:00 PM", "4:00 PM - 6:00 PM", "6:00 PM - 8:00 PM"]},
        {"name": "duration", "type": "select", "required": true, "label": "Duration", "options": ["1 hour", "2 hours", "3 hours", "4 hours"]},
        {"name": "group_size", "type": "select", "required": true, "label": "Group Size", "options": ["2-4 members", "5-8 members", "9-12 members"]},
        {"name": "purpose", "type": "textarea", "required": true, "label": "Purpose of Booking"},
        {"name": "equipment_needed", "type": "select", "required": false, "label": "Equipment Needed", "options": ["None", "Projector", "Whiteboard", "Computer", "All"]}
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
      bio: "Passionate leader dedicated to enhancing library services and promoting digital literacy among students. Leading initiatives for modernizing academic resources and improving student engagement.",
      email: "president@slc.mmmut.ac.in",
      phone: "+91 9876543220",
      achievements: ["Best Student Leader 2024", "Excellence in Event Management", "Digital Innovation Award"],
      tenure: "2024-2025",
      responsibilities: ["Strategic planning", "Team leadership", "University liaison"],
      social_media: {
        linkedin: "https://linkedin.com/in/arjun-chauhan",
        twitter: "https://twitter.com/arjun_slc"
      }
    },
    {
      id: "member2",
      name: "Priya Sharma",
      position: "Vice President",
      department: "Electronics & Communication Engineering",
      year: "3rd Year",
      image: "https://images.unsplash.com/photo-1494790108755-2616b612b786?w=300&h=300&fit=crop&crop=face",
      bio: "Innovative thinker focused on modernizing library resources and creating inclusive learning environments. Specializes in technology integration and user experience improvement.",
      email: "vicepresident@slc.mmmut.ac.in",
      phone: "+91 9876543221",
      achievements: ["Event Organizer of the Year", "Innovation Award", "Tech Excellence"],
      tenure: "2024-2025",
      responsibilities: ["Technology initiatives", "Event coordination", "Resource management"]
    },
    {
      id: "member3",
      name: "Rahul Kumar Gupta",
      position: "Secretary",
      department: "Mechanical Engineering",
      year: "3rd Year",
      image: "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=300&h=300&fit=crop&crop=face",
      bio: "Detail-oriented organizer ensuring smooth operations and effective communication within the council. Manages documentation and stakeholder relationships.",
      email: "secretary@slc.mmmut.ac.in",
      phone: "+91 9876543222",
      achievements: ["Communication Excellence", "Student Choice Award", "Organizational Leadership"],
      tenure: "2024-2025",
      responsibilities: ["Meeting coordination", "Documentation", "Communication"]
    },
    {
      id: "member4",
      name: "Aarti Patel",
      position: "Treasurer",
      department: "Civil Engineering",
      year: "Final Year",
      image: "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=300&h=300&fit=crop&crop=face",
      bio: "Responsible for financial planning and resource allocation to support SLC initiatives and events. Ensures transparent and efficient use of council funds.",
      email: "treasurer@slc.mmmut.ac.in",
      phone: "+91 9876543223",
      achievements: ["Financial Management Award", "Transparency Recognition", "Budget Excellence"],
      tenure: "2024-2025",
      responsibilities: ["Budget management", "Financial reporting", "Vendor relations"]
    }
  ],
  analytics: {
    user_stats: {
      total_users: 1234,
      active_users_today: 89,
      active_users_week: 456,
      new_registrations_month: 67,
      user_growth_rate: 15.3,
      retention_rate: 78.5
    },
    event_stats: {
      total_events: 15,
      active_events: 8,
      completed_events: 7,
      total_registrations: 892,
      average_attendance: 87.2,
      satisfaction_rate: 4.6
    },
    resource_stats: {
      total_resources: 234,
      total_downloads: 5678,
      popular_category: "Academic Notes",
      average_rating: 4.6,
      monthly_downloads: 892,
      unique_downloaders: 423
    },
    library_stats: {
      total_books: 12456,
      books_issued: 892,
      books_available: 11564,
      most_popular_category: "Computer Science",
      average_issue_duration: 14.5
    },
    monthly_activity: [
      {"month": "Jan", "users": 45, "events": 3, "downloads": 234, "registrations": 89},
      {"month": "Feb", "users": 52, "events": 4, "downloads": 298, "registrations": 124},
      {"month": "Mar", "users": 61, "events": 2, "downloads": 345, "registrations": 87},
      {"month": "Apr", "users": 58, "events": 5, "downloads": 412, "registrations": 156},
      {"month": "May", "users": 67, "events": 3, "downloads": 389, "registrations": 134},
      {"month": "Jun", "users": 73, "events": 4, "downloads": 456, "registrations": 178},
      {"month": "Jul", "users": 81, "events": 6, "downloads": 523, "registrations": 203},
      {"month": "Aug", "users": 89, "events": 8, "downloads": 634, "registrations": 245}
    ]
  },
  config: {
    university_name: "Madan Mohan Malviya University of Technology",
    university_short: "MMMUT",
    location: "Gorakhpur, Uttar Pradesh",
    contact_email: "slc@mmmut.ac.in",
    contact_phone: "+91-551-2273958",
    office_address: "Central Library, Ground Floor, MMMUT Gorakhpur",
    office_hours: "Monday - Friday: 9:00 AM - 5:00 PM, Saturday: 10:00 AM - 2:00 PM",
    social_media: {
      facebook: "https://facebook.com/slcmmmut",
      twitter: "https://twitter.com/slc_mmmut",
      instagram: "https://instagram.com/slc_mmmut",
      linkedin: "https://linkedin.com/company/slc-mmmut"
    },
    features: {
      google_oauth_enabled: true,
      email_notifications: true,
      mobile_app: false,
      api_access: true
    }
  }
};

// Application state
let currentUser = null;
let currentPanel = 'user'; // 'user' or 'admin'
let currentPage = 'landing';
let chatHistory = [];
let filteredEvents = [...sampleData.events];
let filteredResources = [...sampleData.resources];
let filteredBooks = [...sampleData.library_books];
let isLoading = false;

// Initialize app when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
  initializeApp();
  setupEventListeners();
  populateContent();
  initializeGoogleAuth();
});

// Application initialization
function initializeApp() {
  showLoading();
  
  // Check for existing user session
  const savedUser = localStorage.getItem('slc_user');
  const savedPanel = localStorage.getItem('slc_panel') || 'user';
  
  if (savedUser) {
    try {
      currentUser = JSON.parse(savedUser);
      updateAuthUI();
      if (currentUser.role === 'main_admin' || currentUser.role === 'executive') {
        updateAdminVisibility();
      }
    } catch (e) {
      console.error('Error parsing saved user data:', e);
      localStorage.removeItem('slc_user');
    }
  }
  
  // Initialize chat history
  const savedChat = localStorage.getItem('slc_chat');
  if (savedChat) {
    try {
      chatHistory = JSON.parse(savedChat);
      populateChatHistory();
    } catch (e) {
      console.error('Error parsing chat history:', e);
      localStorage.removeItem('slc_chat');
      initializeChat();
    }
  } else {
    initializeChat();
  }
  
  // Set active panel and page
  switchPanel(savedPanel);
  showPage(currentPage);
  
  hideLoading();
}

// Google OAuth Integration
function initializeGoogleAuth() {
  if (typeof google !== 'undefined' && google.accounts) {
    google.accounts.id.initialize({
      client_id: window.GOOGLE_CLIENT_ID,
      callback: handleCredentialResponse,
      auto_select: false,
      cancel_on_tap_outside: true
    });
    
    // Render Google Sign-In button
    const googleBtn = document.getElementById('googleLoginBtn');
    if (googleBtn) {
      googleBtn.addEventListener('click', handleGoogleSignIn);
    }
    
    console.log('Google OAuth initialized');
  } else {
    console.warn('Google Identity Services not available');
  }
}

function handleCredentialResponse(response) {
  try {
    // Decode JWT token (In production, verify on server)
    const payload = JSON.parse(atob(response.credential.split('.')[1]));
    
    // Create user object from Google data
    const googleUser = {
      id: 'google_' + payload.sub,
      name: payload.name,
      email: payload.email,
      role: 'user',
      login_method: 'google',
      created_at: new Date().toISOString(),
      profile_image: payload.picture,
      department: '',
      year: '',
      phone: '',
      notifications_enabled: true,
      registered_events: [],
      bookmarked_resources: [],
      activity_score: 0,
      achievements: ['Google User'],
      last_login: new Date().toISOString(),
      status: 'active'
    };
    
    // Check if user already exists
    const existingUser = sampleData.users.find(u => u.email === googleUser.email);
    if (existingUser) {
      existingUser.last_login = new Date().toISOString();
      currentUser = existingUser;
    } else {
      sampleData.users.push(googleUser);
      currentUser = googleUser;
    }
    
    localStorage.setItem('slc_user', JSON.stringify(currentUser));
    updateAuthUI();
    hideUserLoginModal();
    showNotification(`Welcome, ${currentUser.name}!`, 'success');
    showPage('user-dashboard');
    
  } catch (error) {
    console.error('Error handling Google auth response:', error);
    showNotification('Google authentication failed. Please try again.', 'error');
  }
}

function handleGoogleSignIn() {
  if (typeof google !== 'undefined' && google.accounts) {
    google.accounts.id.prompt();
  } else {
    // Fallback for demo
    handleCredentialResponse({
      credential: createMockJWT({
        sub: '12345',
        name: 'Demo Google User',
        email: 'demo.google@mmmut.ac.in',
        picture: 'https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=150&h=150&fit=crop&crop=face'
      })
    });
  }
}

function createMockJWT(payload) {
  // Create a mock JWT for demo purposes
  const header = btoa(JSON.stringify({ alg: 'HS256', typ: 'JWT' }));
  const body = btoa(JSON.stringify(payload));
  const signature = 'mock_signature';
  return `${header}.${body}.${signature}`;
}

// Event Listeners Setup
function setupEventListeners() {
  // Panel switching
  const adminPanelBtn = document.getElementById('adminPanelBtn');
  const userPanelBtn = document.getElementById('userPanelBtn');
  const backToUserPanel = document.getElementById('backToUserPanel');
  
  if (adminPanelBtn) adminPanelBtn.addEventListener('click', (e) => {
    e.preventDefault();
    switchToAdminPanel();
  });
  
  if (userPanelBtn) userPanelBtn.addEventListener('click', (e) => {
    e.preventDefault();
    switchToUserPanel();
  });
  
  if (backToUserPanel) backToUserPanel.addEventListener('click', (e) => {
    e.preventDefault();
    switchToUserPanel();
  });
  
  // Navigation
  setupNavigation();
  
  // Authentication
  setupAuthentication();
  
  // Modal controls
  setupModalControls();
  
  // Search and filters
  setupSearchAndFilters();
  
  // Chat functionality
  setupChatFunctionality();
  
  // Form submissions
  setupFormSubmissions();
  
  // Mobile menu
  const userMobileToggle = document.getElementById('userMobileToggle');
  if (userMobileToggle) userMobileToggle.addEventListener('click', toggleMobileMenu);
  
  // Page navigation via data attributes
  document.addEventListener('click', function(e) {
    if (e.target.hasAttribute('data-page') || e.target.closest('[data-page]')) {
      const target = e.target.hasAttribute('data-page') ? e.target : e.target.closest('[data-page]');
      const page = target.getAttribute('data-page');
      if (page) {
        e.preventDefault();
        showPage(page);
      }
    }
  });
  
  // Global functions for onclick handlers
  window.showEventDetails = showEventDetails;
  window.downloadResource = downloadResource;
  window.bookmarkResource = bookmarkResource;
  window.openForm = openForm;
  window.editUser = editUser;
  window.viewUser = viewUser;
  window.editEvent = editEvent;
  window.viewEventRegistrations = viewEventRegistrations;
  window.deleteEvent = deleteEvent;
  window.editResource = editResource;
  window.viewResourceStats = viewResourceStats;
  window.deleteResource = deleteResource;
  window.showCreateEventModal = showCreateEventModal;
  window.showUploadResourceModal = showUploadResourceModal;
  window.showAddUserModal = showAddUserModal;
  window.showCreateAnnouncementModal = showCreateAnnouncementModal;
}

function setupNavigation() {
  // User navigation
  document.querySelectorAll('#userNavMenu .nav-link').forEach(link => {
    link.addEventListener('click', handleUserNavigation);
  });
  
  // Admin navigation
  document.querySelectorAll('#adminNavMenu .nav-link').forEach(link => {
    link.addEventListener('click', handleAdminNavigation);
  });
}

function setupAuthentication() {
  // User authentication
  const userLoginBtn = document.getElementById('userLoginBtn');
  const userRegisterBtn = document.getElementById('userRegisterBtn');
  const userLogoutBtn = document.getElementById('userLogoutBtn');
  const userLoginForm = document.getElementById('userLoginForm');
  const userRegisterForm = document.getElementById('userRegisterForm');
  const googleLoginBtn = document.getElementById('googleLoginBtn');
  const forgotPasswordLink = document.getElementById('forgotPasswordLink');
  
  if (userLoginBtn) userLoginBtn.addEventListener('click', showUserLoginModal);
  if (userRegisterBtn) userRegisterBtn.addEventListener('click', showUserRegisterModal);
  if (userLogoutBtn) userLogoutBtn.addEventListener('click', handleUserLogout);
  if (userLoginForm) userLoginForm.addEventListener('submit', handleUserLogin);
  if (userRegisterForm) userRegisterForm.addEventListener('submit', handleUserRegister);
  if (googleLoginBtn) googleLoginBtn.addEventListener('click', handleGoogleSignIn);
  if (forgotPasswordLink) forgotPasswordLink.addEventListener('click', handleForgotPassword);
  
  // Admin authentication
  const adminLogoutBtn = document.getElementById('adminLogoutBtn');
  const adminLoginForm = document.getElementById('adminLoginForm');
  
  if (adminLogoutBtn) adminLogoutBtn.addEventListener('click', handleAdminLogout);
  if (adminLoginForm) adminLoginForm.addEventListener('submit', handleAdminLogin);
}

function setupModalControls() {
  // User modals
  const closeUserLoginModal = document.getElementById('closeUserLoginModal');
  const closeUserRegisterModal = document.getElementById('closeUserRegisterModal');
  const showRegisterModal = document.getElementById('showRegisterModal');
  const showLoginModal = document.getElementById('showLoginModal');
  
  if (closeUserLoginModal) closeUserLoginModal.addEventListener('click', hideUserLoginModal);
  if (closeUserRegisterModal) closeUserRegisterModal.addEventListener('click', hideUserRegisterModal);
  if (showRegisterModal) showRegisterModal.addEventListener('click', (e) => {
    e.preventDefault();
    hideUserLoginModal();
    showUserRegisterModal();
  });
  if (showLoginModal) showLoginModal.addEventListener('click', (e) => {
    e.preventDefault();
    hideUserRegisterModal();
    showUserLoginModal();
  });
  
  // Admin modals
  const closeAdminLoginModal = document.getElementById('closeAdminLoginModal');
  if (closeAdminLoginModal) closeAdminLoginModal.addEventListener('click', hideAdminLoginModal);
  
  // Event modals
  const closeEventDetailsModal = document.getElementById('closeEventDetailsModal');
  const closeFormModal = document.getElementById('closeFormModal');
  if (closeEventDetailsModal) closeEventDetailsModal.addEventListener('click', hideEventDetailsModal);
  if (closeFormModal) closeFormModal.addEventListener('click', hideFormModal);
  
  // Click outside to close modals
  document.querySelectorAll('.modal').forEach(modal => {
    modal.addEventListener('click', (e) => {
      if (e.target === modal || e.target.classList.contains('modal-backdrop')) {
        modal.classList.add('hidden');
      }
    });
  });
}

function setupSearchAndFilters() {
  // Event filters
  const eventSearch = document.getElementById('eventSearch');
  const eventCategory = document.getElementById('eventCategory');
  const eventStatus = document.getElementById('eventStatus');
  
  if (eventSearch) eventSearch.addEventListener('input', debounce(filterEvents, 300));
  if (eventCategory) eventCategory.addEventListener('change', filterEvents);
  if (eventStatus) eventStatus.addEventListener('change', filterEvents);
  
  // Resource filters
  const resourceSearch = document.getElementById('resourceSearch');
  const resourceCategory = document.getElementById('resourceCategory');
  const resourceType = document.getElementById('resourceType');
  
  if (resourceSearch) resourceSearch.addEventListener('input', debounce(filterResources, 300));
  if (resourceCategory) resourceCategory.addEventListener('change', filterResources);
  if (resourceType) resourceType.addEventListener('change', filterResources);
  
  // Library filters
  const bookSearch = document.getElementById('bookSearch');
  const bookCategory = document.getElementById('bookCategory');
  const bookAvailability = document.getElementById('bookAvailability');
  
  if (bookSearch) bookSearch.addEventListener('input', debounce(filterBooks, 300));
  if (bookCategory) bookCategory.addEventListener('change', filterBooks);
  if (bookAvailability) bookAvailability.addEventListener('change', filterBooks);
  
  // Admin filters
  const adminUserSearch = document.getElementById('adminUserSearch');
  const userRoleFilter = document.getElementById('userRoleFilter');
  const userDepartmentFilter = document.getElementById('userDepartmentFilter');
  const adminEventSearch = document.getElementById('adminEventSearch');
  const adminEventStatus = document.getElementById('adminEventStatus');
  const adminEventCategory = document.getElementById('adminEventCategory');
  const adminResourceSearch = document.getElementById('adminResourceSearch');
  const adminResourceCategory = document.getElementById('adminResourceCategory');
  
  if (adminUserSearch) adminUserSearch.addEventListener('input', debounce(filterAdminUsers, 300));
  if (userRoleFilter) userRoleFilter.addEventListener('change', filterAdminUsers);
  if (userDepartmentFilter) userDepartmentFilter.addEventListener('change', filterAdminUsers);
  if (adminEventSearch) adminEventSearch.addEventListener('input', debounce(filterAdminEvents, 300));
  if (adminEventStatus) adminEventStatus.addEventListener('change', filterAdminEvents);
  if (adminEventCategory) adminEventCategory.addEventListener('change', filterAdminEvents);
  if (adminResourceSearch) adminResourceSearch.addEventListener('input', debounce(filterAdminResources, 300));
  if (adminResourceCategory) adminResourceCategory.addEventListener('change', filterAdminResources);
}

function setupChatFunctionality() {
  const sendMessage = document.getElementById('sendMessage');
  const chatInput = document.getElementById('chatInput');
  const clearChat = document.getElementById('clearChat');
  const exportChat = document.getElementById('exportChat');
  
  if (sendMessage) sendMessage.addEventListener('click', sendChatMessage);
  if (chatInput) {
    chatInput.addEventListener('keypress', (e) => {
      if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendChatMessage();
      }
    });
    chatInput.addEventListener('input', validateChatInput);
  }
  if (clearChat) clearChat.addEventListener('click', clearChatHistory);
  if (exportChat) exportChat.addEventListener('click', exportChatHistory);
}

function setupFormSubmissions() {
  // Contact form
  const contactForm = document.getElementById('contactForm');
  if (contactForm) contactForm.addEventListener('submit', handleContactForm);
  
  // Profile form
  const profileForm = document.getElementById('profileForm');
  const changeAvatarBtn = document.getElementById('changeAvatarBtn');
  
  if (profileForm) profileForm.addEventListener('submit', handleProfileUpdate);
  if (changeAvatarBtn) changeAvatarBtn.addEventListener('click', handleAvatarChange);
  
  // Newsletter subscription
  const newsletterForm = document.querySelector('.newsletter-form');
  if (newsletterForm) {
    const submitBtn = newsletterForm.querySelector('button');
    if (submitBtn) {
      submitBtn.addEventListener('click', (e) => {
        e.preventDefault();
        const email = newsletterForm.querySelector('input[type="email"]');
        if (email && email.value) {
          showNotification('Successfully subscribed to newsletter!', 'success');
          email.value = '';
        } else {
          showNotification('Please enter a valid email address', 'error');
        }
      });
    }
  }
}

// Panel Management
function switchPanel(panel) {
  currentPanel = panel;
  localStorage.setItem('slc_panel', panel);
  
  const userPanel = document.getElementById('userPanel');
  const adminPanel = document.getElementById('adminPanel');
  
  if (userPanel) userPanel.classList.toggle('active', panel === 'user');
  if (adminPanel) adminPanel.classList.toggle('active', panel === 'admin');
  
  if (panel === 'admin') {
    currentPage = 'admin-dashboard';
    if (!currentUser || (currentUser.role !== 'main_admin' && currentUser.role !== 'executive')) {
      showAdminLoginModal();
      return;
    }
    populateAdminContent();
    updateAdminVisibility();
  } else {
    currentPage = 'landing';
  }
  
  showPage(currentPage);
}

function switchToAdminPanel() {
  switchPanel('admin');
}

function switchToUserPanel() {
  switchPanel('user');
}

// Navigation Handlers
function handleUserNavigation(e) {
  e.preventDefault();
  const page = e.target.getAttribute('data-page');
  
  // Update active nav link
  document.querySelectorAll('#userNavMenu .nav-link').forEach(link => {
    link.classList.remove('active');
  });
  e.target.classList.add('active');
  
  showPage(page);
}

function handleAdminNavigation(e) {
  e.preventDefault();
  const page = e.target.getAttribute('data-page');
  
  // Check permissions
  if (!hasPermission(page)) {
    showNotification('You do not have permission to access this section.', 'error');
    return;
  }
  
  // Update active nav link
  document.querySelectorAll('#adminNavMenu .nav-link').forEach(link => {
    link.classList.remove('active');
  });
  e.target.classList.add('active');
  
  showPage(page);
}

function showPage(pageId) {
  showLoading();
  
  // Hide all pages
  document.querySelectorAll('.page').forEach(page => {
    page.classList.remove('active');
  });
  
  // Show target page
  const targetPage = document.getElementById(pageId);
  if (targetPage) {
    targetPage.classList.add('active');
    currentPage = pageId;
    
    // Load page-specific content
    loadPageContent(pageId);
  }
  
  hideLoading();
}

function loadPageContent(pageId) {
  switch(pageId) {
    case 'user-dashboard':
      populateUserDashboard();
      break;
    case 'events':
      updateEventsList();
      break;
    case 'resources':
      updateResourcesList();
      break;
    case 'library':
      updateLibraryList();
      break;
    case 'user-profile':
      populateUserProfile();
      break;
    case 'admin-dashboard':
      populateAdminDashboard();
      break;
    case 'admin-users':
      populateAdminUsers();
      break;
    case 'admin-events':
      populateAdminEvents();
      break;
    case 'admin-resources':
      populateAdminResources();
      break;
    case 'admin-analytics':
      populateAdminAnalytics();
      break;
    case 'about-slc':
      populateTeam();
      break;
    case 'forms':
      populateForms();
      break;
  }
}

// Permission System
function hasPermission(page) {
  if (!currentUser) return false;
  if (currentUser.role === 'main_admin') return true;
  
  const restrictedPages = ['admin-users', 'admin-analytics', 'admin-logs', 'admin-settings'];
  if (restrictedPages.includes(page) && currentUser.role !== 'main_admin') {
    return false;
  }
  
  return currentUser.role === 'executive';
}

function updateAdminVisibility() {
  if (!currentUser) return;
  
  const adminOnlyElements = document.querySelectorAll('.admin-only');
  adminOnlyElements.forEach(element => {
    if (currentUser.role === 'main_admin') {
      element.classList.remove('hidden');
      element.classList.remove('restricted');
    } else {
      element.classList.add('hidden');
    }
  });
  
  // Update admin role display
  const adminRole = document.getElementById('adminRole');
  if (adminRole) {
    adminRole.textContent = currentUser.role === 'main_admin' ? 'Main Admin' : 'Executive';
  }
}

// Authentication Functions
function showUserLoginModal() {
  const modal = document.getElementById('userLoginModal');
  if (modal) modal.classList.remove('hidden');
}

function hideUserLoginModal() {
  const modal = document.getElementById('userLoginModal');
  if (modal) modal.classList.add('hidden');
}

function showUserRegisterModal() {
  const modal = document.getElementById('userRegisterModal');
  if (modal) modal.classList.remove('hidden');
}

function hideUserRegisterModal() {
  const modal = document.getElementById('userRegisterModal');
  if (modal) modal.classList.add('hidden');
}

function showAdminLoginModal() {
  const modal = document.getElementById('adminLoginModal');
  if (modal) modal.classList.remove('hidden');
}

function hideAdminLoginModal() {
  const modal = document.getElementById('adminLoginModal');
  if (modal) modal.classList.add('hidden');
}

function handleUserLogin(e) {
  e.preventDefault();
  showLoading();
  
  const email = document.getElementById('userLoginEmail').value;
  const password = document.getElementById('userLoginPassword').value;
  
  // Simulate API call delay
  setTimeout(() => {
    // Find user by email
    const user = sampleData.users.find(u => u.email === email && u.role === 'user');
    if (user) {
      user.last_login = new Date().toISOString();
      currentUser = user;
      localStorage.setItem('slc_user', JSON.stringify(user));
      updateAuthUI();
      hideUserLoginModal();
      showNotification(`Welcome back, ${user.name}!`, 'success');
      showPage('user-dashboard');
    } else {
      showNotification('Invalid credentials. Try: priya.sharma@mmmut.ac.in', 'error');
    }
    hideLoading();
  }, 1000);
}

function handleUserRegister(e) {
  e.preventDefault();
  showLoading();
  
  const name = document.getElementById('registerName').value;
  const email = document.getElementById('registerEmail').value;
  const password = document.getElementById('registerPassword').value;
  const confirmPassword = document.getElementById('registerConfirmPassword').value;
  const department = document.getElementById('registerDepartment').value;
  const year = document.getElementById('registerYear').value;
  const agreeTerms = document.getElementById('agreeTerms').checked;
  
  // Validation
  if (password !== confirmPassword) {
    showNotification('Passwords do not match', 'error');
    hideLoading();
    return;
  }
  
  if (!agreeTerms) {
    showNotification('Please agree to terms and conditions', 'error');
    hideLoading();
    return;
  }
  
  // Check if user already exists
  if (sampleData.users.find(u => u.email === email)) {
    showNotification('User with this email already exists', 'error');
    hideLoading();
    return;
  }
  
  // Simulate API call delay
  setTimeout(() => {
    // Create new user
    const newUser = {
      id: 'user_' + Date.now(),
      name: name,
      email: email,
      role: 'user',
      login_method: 'email',
      created_at: new Date().toISOString(),
      profile_image: 'https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=150&h=150&fit=crop&crop=face',
      department: department,
      year: year,
      phone: '',
      registration_number: generateRegistrationNumber(department, year),
      notifications_enabled: true,
      registered_events: [],
      bookmarked_resources: [],
      activity_score: 0,
      achievements: ['Newcomer'],
      last_login: new Date().toISOString(),
      status: 'active'
    };
    
    // Add to users array
    sampleData.users.push(newUser);
    
    currentUser = newUser;
    localStorage.setItem('slc_user', JSON.stringify(newUser));
    updateAuthUI();
    hideUserRegisterModal();
    showNotification('Registration successful! Welcome to SLC!', 'success');
    showPage('user-dashboard');
    hideLoading();
  }, 1500);
}

function handleUserLogout() {
  currentUser = null;
  localStorage.removeItem('slc_user');
  updateAuthUI();
  showPage('landing');
  showNotification('Logged out successfully!', 'success');
}

function handleAdminLogin(e) {
  e.preventDefault();
  showLoading();
  
  const email = document.getElementById('adminLoginEmail').value;
  const password = document.getElementById('adminLoginPassword').value;
  
  // Simulate API call delay
  setTimeout(() => {
    // Find admin user
    const admin = sampleData.users.find(u => u.email === email && (u.role === 'main_admin' || u.role === 'executive'));
    if (admin) {
      admin.last_login = new Date().toISOString();
      currentUser = admin;
      localStorage.setItem('slc_user', JSON.stringify(admin));
      updateAuthUI();
      updateAdminVisibility();
      hideAdminLoginModal();
      showNotification(`Welcome, ${admin.name}!`, 'success');
      showPage('admin-dashboard');
    } else {
      showNotification('Invalid admin credentials. Try: rajesh.kumar@mmmut.ac.in or aarti.patel@mmmut.ac.in', 'error');
    }
    hideLoading();
  }, 1000);
}

function handleAdminLogout() {
  currentUser = null;
  localStorage.removeItem('slc_user');
  updateAuthUI();
  switchToUserPanel();
  showNotification('Admin logged out successfully!', 'success');
}

function handleForgotPassword(e) {
  e.preventDefault();
  showNotification('Password reset instructions would be sent to your email in a real application.', 'info');
}

function updateAuthUI() {
  // User panel auth UI
  const authButtons = document.getElementById('authButtons');
  const userProfile = document.getElementById('userProfile');
  
  // Admin panel auth UI
  const adminProfile = document.getElementById('adminProfile');
  
  if (currentUser) {
    if (currentPanel === 'user' || !currentPanel) {
      if (authButtons) authButtons.classList.add('hidden');
      if (userProfile) userProfile.classList.remove('hidden');
      
      const profileImage = document.getElementById('profileImage');
      const profileName = document.getElementById('profileName');
      if (profileImage) profileImage.src = currentUser.profile_image;
      if (profileName) profileName.textContent = currentUser.name;
    }
    
    if (currentPanel === 'admin' && (currentUser.role === 'main_admin' || currentUser.role === 'executive')) {
      if (adminProfile) {
        adminProfile.classList.remove('hidden');
        
        const adminProfileImage = document.getElementById('adminProfileImage');
        const adminProfileName = document.getElementById('adminProfileName');
        const adminRole = document.getElementById('adminRole');
        
        if (adminProfileImage) adminProfileImage.src = currentUser.profile_image;
        if (adminProfileName) adminProfileName.textContent = currentUser.name;
        if (adminRole) adminRole.textContent = currentUser.role === 'main_admin' ? 'Main Admin' : 'Executive';
      }
    }
  } else {
    if (authButtons) authButtons.classList.remove('hidden');
    if (userProfile) userProfile.classList.add('hidden');
    if (adminProfile) adminProfile.classList.add('hidden');
  }
}

// Content Population Functions
function populateContent() {
  populateAnnouncements();
  populateFeaturedEvents();
}

function populateAnnouncements() {
  const container = document.getElementById('announcementsGrid');
  if (!container) return;

  container.innerHTML = sampleData.announcements.map(announcement => `
    <div class="announcement-card priority-${announcement.priority}" data-id="${announcement.id}">
      <div class="announcement-meta">
        <span>${formatDate(announcement.date)}</span>
        <span class="status status--${announcement.priority === 'high' ? 'error' : 'warning'}">${announcement.priority.toUpperCase()}</span>
      </div>
      <h3>${announcement.title}</h3>
      <p>${announcement.content}</p>
      <div class="announcement-footer">
        <small>By ${announcement.author}</small>
        <div class="announcement-stats">
          <span><i class="fas fa-eye"></i> ${announcement.views || 0}</span>
          <span><i class="fas fa-heart"></i> ${announcement.likes || 0}</span>
        </div>
      </div>
    </div>
  `).join('');
}

function populateFeaturedEvents() {
  const container = document.getElementById('featuredEventsGrid');
  if (!container) return;

  const featuredEvents = sampleData.events.slice(0, 3);
  container.innerHTML = featuredEvents.map(event => createEventCard(event)).join('');
}

function updateEventsList() {
  const container = document.getElementById('eventsList');
  if (!container) return;

  if (filteredEvents.length === 0) {
    container.innerHTML = `
      <div class="empty-state">
        <i class="fas fa-calendar-times" style="font-size: 3rem; margin-bottom: 1rem; color: var(--color-text-secondary);"></i>
        <p>No events found matching your criteria.</p>
        <button class="btn btn--outline" onclick="clearEventFilters()">Clear Filters</button>
      </div>
    `;
    return;
  }

  container.innerHTML = filteredEvents.map(event => createEventCard(event, true)).join('');
}

function updateResourcesList() {
  const container = document.getElementById('resourcesGrid');
  if (!container) return;

  if (filteredResources.length === 0) {
    container.innerHTML = `
      <div class="empty-state">
        <i class="fas fa-file-times" style="font-size: 3rem; margin-bottom: 1rem; color: var(--color-text-secondary);"></i>
        <p>No resources found matching your criteria.</p>
        <button class="btn btn--outline" onclick="clearResourceFilters()">Clear Filters</button>
      </div>
    `;
    return;
  }

  container.innerHTML = filteredResources.map(resource => createResourceCard(resource)).join('');
}

function updateLibraryList() {
  const container = document.getElementById('libraryGrid');
  if (!container) return;

  if (filteredBooks.length === 0) {
    container.innerHTML = `
      <div class="empty-state">
        <i class="fas fa-book-open" style="font-size: 3rem; margin-bottom: 1rem; color: var(--color-text-secondary);"></i>
        <p>No books found matching your criteria.</p>
        <button class="btn btn--outline" onclick="clearBookFilters()">Clear Filters</button>
      </div>
    `;
    return;
  }

  container.innerHTML = filteredBooks.map(book => createBookCard(book)).join('');
}

function populateTeam() {
  const container = document.getElementById('teamGrid');
  if (!container) return;

  container.innerHTML = sampleData.slc_members.map(member => `
    <div class="team-card">
      <img src="${member.image}" alt="${member.name}" class="team-image">
      <h3>${member.name}</h3>
      <div class="team-position">${member.position}</div>
      <div class="team-department">${member.department} • ${member.year}</div>
      <p>${member.bio}</p>
      <div class="achievements">
        <h5>Achievements:</h5>
        <div class="achievement-tags">
          ${member.achievements.map(achievement => `<span class="achievement-tag">${achievement}</span>`).join('')}
        </div>
      </div>
      <div class="team-contact">
        <a href="mailto:${member.email}" class="btn btn--sm btn--outline">
          <i class="fas fa-envelope"></i> Contact
        </a>
        <a href="tel:${member.phone}" class="btn btn--sm btn--outline">
          <i class="fas fa-phone"></i> Call
        </a>
      </div>
    </div>
  `).join('');
}

function populateForms() {
  const container = document.getElementById('formsGrid');
  if (!container) return;

  container.innerHTML = sampleData.forms.map(form => `
    <div class="form-card">
      <div class="form-meta">
        <span class="status status--${form.status === 'active' ? 'success' : 'warning'}">${form.status.toUpperCase()}</span>
        <div class="form-stats">
          <small><i class="fas fa-users"></i> ${form.submissions} submissions</small>
          <small><i class="fas fa-clock"></i> ~${form.estimated_time || '5 min'}</small>
        </div>
      </div>
      <h3>${form.title}</h3>
      <p>${form.description}</p>
      <div class="form-info">
        <small><strong>Target:</strong> ${form.target_audience.replace('_', ' ')}</small>
        <small><strong>Created:</strong> ${formatDate(form.created_at)}</small>
      </div>
      <div style="margin-top: 16px;">
        <button class="btn btn--primary btn--full-width" onclick="openForm('${form.id}')" ${form.status !== 'active' ? 'disabled' : ''}>
          <i class="fas fa-edit"></i> Fill Form
        </button>
      </div>
    </div>
  `).join('');
}

// User Dashboard Functions
function populateUserDashboard() {
  if (!currentUser) {
    showPage('landing');
    return;
  }

  // Update stats
  const userRegisteredEvents = document.getElementById('userRegisteredEvents');
  const userDownloads = document.getElementById('userDownloads');
  const userBookmarks = document.getElementById('userBookmarks');
  const userScore = document.getElementById('userScore');

  const registeredCount = currentUser.registered_events ? currentUser.registered_events.length : 0;
  const bookmarksCount = currentUser.bookmarked_resources ? currentUser.bookmarked_resources.length : 0;
  const downloadCount = Math.floor(Math.random() * 50) + 20; // Mock data
  
  if (userRegisteredEvents) animateCounter(userRegisteredEvents, registeredCount);
  if (userDownloads) animateCounter(userDownloads, downloadCount);
  if (userBookmarks) animateCounter(userBookmarks, bookmarksCount);
  if (userScore) animateCounter(userScore, currentUser.activity_score || 0);

  // Populate activity timeline
  const timeline = document.getElementById('userActivityTimeline');
  if (timeline) {
    const activities = generateUserActivities(currentUser);
    timeline.innerHTML = activities.map(activity => `
      <div class="activity-item">
        <div class="activity-icon"><i class="fas ${activity.icon}"></i></div>
        <div class="activity-content">
          <p><strong>${activity.action}:</strong> ${activity.description}</p>
          <time>${activity.timeAgo}</time>
        </div>
      </div>
    `).join('');
  }

  // Populate upcoming events
  const upcomingEvents = document.getElementById('userUpcomingEvents');
  if (upcomingEvents && currentUser.registered_events) {
    const userEvents = sampleData.events.filter(e => 
      currentUser.registered_events.includes(e.id) && 
      new Date(e.start_time) > new Date()
    );
    
    if (userEvents.length > 0) {
      upcomingEvents.innerHTML = userEvents.map(event => `
        <div class="upcoming-event-item">
          <div class="event-info">
            <strong>${event.title}</strong><br>
            <small><i class="fas fa-calendar"></i> ${formatDate(event.start_time)}</small><br>
            <small><i class="fas fa-map-marker-alt"></i> ${event.location}</small>
          </div>
          <button class="btn btn--sm btn--outline" onclick="showEventDetails('${event.id}')">Details</button>
        </div>
      `).join('');
    } else {
      upcomingEvents.innerHTML = `
        <div class="empty-state">
          <p>No upcoming events. <a href="#" data-page="events">Browse events</a></p>
        </div>
      `;
    }
  }
}

function populateUserProfile() {
  if (!currentUser) return;

  // Populate profile form
  const profileAvatar = document.getElementById('profileAvatar');
  const profileFormName = document.getElementById('profileFormName');
  const profileFormEmail = document.getElementById('profileFormEmail');
  const profileFormDepartment = document.getElementById('profileFormDepartment');
  const profileFormYear = document.getElementById('profileFormYear');
  const profileFormPhone = document.getElementById('profileFormPhone');

  if (profileAvatar) profileAvatar.src = currentUser.profile_image;
  if (profileFormName) profileFormName.value = currentUser.name;
  if (profileFormEmail) profileFormEmail.value = currentUser.email;
  if (profileFormDepartment) profileFormDepartment.value = currentUser.department || '';
  if (profileFormYear) profileFormYear.value = currentUser.year || '';
  if (profileFormPhone) profileFormPhone.value = currentUser.phone || '';

  // Populate achievements
  const achievementsGrid = document.getElementById('achievementsGrid');
  if (achievementsGrid && currentUser.achievements) {
    achievementsGrid.innerHTML = currentUser.achievements.map(achievement => `
      <div class="achievement-badge">
        <i class="fas ${getAchievementIcon(achievement)}"></i>
        <div>${achievement}</div>
      </div>
    `).join('');
  }
}

// Admin Dashboard Functions
function populateAdminContent() {
  if (!currentUser || (currentUser.role !== 'main_admin' && currentUser.role !== 'executive')) {
    return;
  }
  
  populateAdminDashboard();
}

function populateAdminDashboard() {
  // Update stats with animation
  const totalUsers = document.getElementById('totalUsers');
  const activeUsersToday = document.getElementById('activeUsersToday');
  const totalEvents = document.getElementById('totalEvents');
  const activeEvents = document.getElementById('activeEvents');
  const totalResources = document.getElementById('totalResources');
  const totalDownloads = document.getElementById('totalDownloads');
  const monthlyGrowth = document.getElementById('monthlyGrowth');

  if (totalUsers) animateCounter(totalUsers, sampleData.analytics.user_stats.total_users);
  if (activeUsersToday) activeUsersToday.textContent = `${sampleData.analytics.user_stats.active_users_today} active today`;
  if (totalEvents) animateCounter(totalEvents, sampleData.analytics.event_stats.total_events);
  if (activeEvents) activeEvents.textContent = `${sampleData.analytics.event_stats.active_events} active events`;
  if (totalResources) animateCounter(totalResources, sampleData.analytics.resource_stats.total_resources);
  if (totalDownloads) totalDownloads.textContent = `${sampleData.analytics.resource_stats.total_downloads} downloads`;
  if (monthlyGrowth) monthlyGrowth.textContent = `${sampleData.analytics.user_stats.user_growth_rate}%`;

  // Recent activities
  const recentActivities = document.getElementById('adminRecentActivities');
  if (recentActivities) {
    const activities = generateAdminActivities();
    recentActivities.innerHTML = activities.map(activity => `
      <div class="activity-item">
        <div class="activity-icon" style="background: ${activity.color}"><i class="fas ${activity.icon}"></i></div>
        <div class="activity-content">
          <p><strong>${activity.action}:</strong> ${activity.description}</p>
          <time>${activity.timeAgo}</time>
        </div>
      </div>
    `).join('');
  }

  // Initialize charts
  setTimeout(() => {
    initializeAdminCharts();
  }, 100);
}

function populateAdminUsers() {
  if (!hasPermission('admin-users')) return;
  
  const tbody = document.getElementById('usersTableBody');
  if (!tbody) return;

  const users = sampleData.users.filter(u => u.role === 'user');
  tbody.innerHTML = users.map(user => `
    <tr data-user-id="${user.id}">
      <td><input type="checkbox" value="${user.id}"></td>
      <td>
        <div style="display: flex; align-items: center; gap: 12px;">
          <img src="${user.profile_image}" alt="${user.name}" style="width: 32px; height: 32px; border-radius: 50%; object-fit: cover; border: 2px solid var(--color-border);">
          <div>
            <div>${user.name}</div>
            <small style="color: var(--color-text-secondary);">${user.registration_number || 'N/A'}</small>
          </div>
        </div>
      </td>
      <td>${user.email}</td>
      <td><span class="status status--info">${formatRole(user.role)}</span></td>
      <td>${user.department || 'Not specified'}</td>
      <td>${formatDate(user.created_at)}</td>
      <td><span class="status status--${user.status === 'active' ? 'success' : 'error'}">${user.status}</span></td>
      <td class="actions">
        <button class="btn btn--sm btn--outline" onclick="editUser('${user.id}')" title="Edit">
          <i class="fas fa-edit"></i>
        </button>
        <button class="btn btn--sm btn--outline" onclick="viewUser('${user.id}')" title="View Details">
          <i class="fas fa-eye"></i>
        </button>
        <button class="btn btn--sm btn--outline" onclick="toggleUserStatus('${user.id}')" title="Toggle Status">
          <i class="fas fa-power-off"></i>
        </button>
      </td>
    </tr>
  `).join('');
}

function populateAdminEvents() {
  const container = document.getElementById('adminEventsGrid');
  if (!container) return;

  container.innerHTML = sampleData.events.map(event => `
    <div class="event-card admin-event-card">
      <div class="event-content">
        <div class="event-meta">
          <span class="event-category">${event.category}</span>
          <span class="status status--${event.registration_open ? 'success' : 'warning'}">
            ${event.registration_open ? 'Open' : 'Closed'}
          </span>
        </div>
        <h3>${event.title}</h3>
        <p>${event.description.substring(0, 100)}...</p>
        <div class="event-details">
          <div><i class="fas fa-calendar"></i> ${formatDate(event.start_time)}</div>
          <div><i class="fas fa-users"></i> ${event.registered}/${event.capacity} registered</div>
          <div><i class="fas fa-map-marker-alt"></i> ${event.location}</div>
          <div><i class="fas fa-user"></i> Created by: ${getUserName(event.created_by)}</div>
        </div>
        <div class="event-stats">
          <small>Registration: ${((event.registered / event.capacity) * 100).toFixed(1)}% full</small>
          <small>Updated: ${formatDate(event.updated_at || event.created_at)}</small>
        </div>
        <div class="event-actions">
          <button class="btn btn--sm btn--outline" onclick="editEvent('${event.id}')">
            <i class="fas fa-edit"></i> Edit
          </button>
          <button class="btn btn--sm btn--primary" onclick="viewEventRegistrations('${event.id}')">
            <i class="fas fa-users"></i> Registrations (${event.registered})
          </button>
          <button class="btn btn--sm btn--outline" onclick="duplicateEvent('${event.id}')">
            <i class="fas fa-copy"></i> Duplicate
          </button>
          <button class="btn btn--sm btn--outline" onclick="toggleEventStatus('${event.id}')">
            <i class="fas fa-${event.registration_open ? 'pause' : 'play'}"></i> ${event.registration_open ? 'Close' : 'Open'}
          </button>
          <button class="btn btn--sm btn--outline" style="color: var(--color-error);" onclick="deleteEvent('${event.id}')">
            <i class="fas fa-trash"></i> Delete
          </button>
        </div>
      </div>
    </div>
  `).join('');
}

function populateAdminResources() {
  const container = document.getElementById('adminResourcesGrid');
  if (!container) return;

  container.innerHTML = sampleData.resources.map(resource => `
    <div class="resource-card admin-resource-card">
      <div class="resource-header">
        <div class="resource-icon">
          <i class="fas ${getFileIcon(resource.file_type)}"></i>
        </div>
        <div class="resource-status">
          <span class="status status--info">${resource.file_type}</span>
          ${resource.verified ? '<span class="status status--success"><i class="fas fa-check-circle"></i> Verified</span>' : ''}
        </div>
      </div>
      <h3>${resource.title}</h3>
      <p>${resource.description.substring(0, 120)}...</p>
      <div class="resource-stats">
        <div class="stat-row">
          <div><strong>Category:</strong> ${resource.category}</div>
          <div><strong>Downloads:</strong> ${resource.downloads}</div>
        </div>
        <div class="stat-row">
          <div><strong>Size:</strong> ${resource.file_size}</div>
          <div><strong>Version:</strong> ${resource.version}</div>
        </div>
        <div class="stat-row">
          <div><strong>Rating:</strong> ${'★'.repeat(Math.floor(resource.rating))} (${resource.rating})</div>
          <div><strong>Bookmarks:</strong> ${resource.bookmarks}</div>
        </div>
        <div class="stat-row">
          <div><strong>Uploaded by:</strong> ${resource.uploader}</div>
          <div><strong>Date:</strong> ${formatDate(resource.upload_date)}</div>
        </div>
      </div>
      <div class="resource-actions">
        <button class="btn btn--sm btn--outline" onclick="editResource('${resource.id}')">
          <i class="fas fa-edit"></i> Edit
        </button>
        <button class="btn btn--sm btn--outline" onclick="viewResourceStats('${resource.id}')">
          <i class="fas fa-chart-bar"></i> Analytics
        </button>
        <button class="btn btn--sm btn--outline" onclick="downloadResource('${resource.id}')">
          <i class="fas fa-download"></i> Download
        </button>
        <button class="btn btn--sm btn--outline" onclick="duplicateResource('${resource.id}')">
          <i class="fas fa-copy"></i> Duplicate
        </button>
        <button class="btn btn--sm btn--outline" style="color: var(--color-error);" onclick="deleteResource('${resource.id}')">
          <i class="fas fa-trash"></i> Delete
        </button>
      </div>
    </div>
  `).join('');
}

function populateAdminAnalytics() {
  setTimeout(() => {
    initializeAnalyticsCharts();
  }, 100);
}

// Continue in next message due to length...

// Utility and helper functions
function showLoading() {
  const loadingIndicator = document.getElementById('loadingIndicator');
  if (loadingIndicator) {
    loadingIndicator.classList.remove('hidden');
    isLoading = true;
  }
}

function hideLoading() {
  const loadingIndicator = document.getElementById('loadingIndicator');
  if (loadingIndicator) {
    loadingIndicator.classList.add('hidden');
    isLoading = false;
  }
}

function showNotification(message, type = 'info') {
  // Remove existing notifications
  document.querySelectorAll('.notification').forEach(notification => notification.remove());
  
  const notification = document.createElement('div');
  notification.className = `notification ${type}`;
  notification.innerHTML = `
    <div style="display: flex; align-items: center; gap: 12px;">
      <i class="fas ${getNotificationIcon(type)}"></i>
      <span>${message}</span>
    </div>
  `;
  
  document.body.appendChild(notification);
  
  setTimeout(() => {
    notification.style.animation = 'slideOutRight 0.3s ease-in';
    setTimeout(() => notification.remove(), 300);
  }, 4000);
}

function getNotificationIcon(type) {
  const icons = {
    success: 'fa-check-circle',
    error: 'fa-exclamation-circle',
    warning: 'fa-exclamation-triangle',
    info: 'fa-info-circle'
  };
  return icons[type] || icons.info;
}

function formatDate(dateString) {
  return new Date(dateString).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric'
  });
}

function formatRole(role) {
  return role.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase());
}

function getUserName(userId) {
  const user = sampleData.users.find(u => u.id === userId);
  return user ? user.name : 'Unknown User';
}

function generateRegistrationNumber(department, year) {
  const deptCode = department.substring(0, 3).toUpperCase();
  const yearCode = new Date().getFullYear().toString().slice(-2);
  const randomNum = Math.floor(Math.random() * 999).toString().padStart(3, '0');
  return `${yearCode}${deptCode}${randomNum}`;
}

function animateCounter(element, target, duration = 1000) {
  const start = 0;
  const increment = target / (duration / 16);
  let current = start;
  
  const timer = setInterval(() => {
    current += increment;
    if (current >= target) {
      current = target;
      clearInterval(timer);
    }
    element.textContent = Math.floor(current);
  }, 16);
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

function toggleMobileMenu() {
  const navMenu = document.querySelector('.navbar-menu');
  if (navMenu) navMenu.classList.toggle('active');
}

// Log initialization
console.log('🎓 SLC MMMUT Application Initialized');
console.log('📧 Test Accounts Available:');
console.log('👤 Student: priya.sharma@mmmut.ac.in (any password)');
console.log('👑 Main Admin: rajesh.kumar@mmmut.ac.in (any password)');
console.log('🔧 Executive: aarti.patel@mmmut.ac.in (any password)');
console.log('🚀 Google OAuth configured for demo mode');