# Student Library Council (SLC) - MMMUT Gorakhpur Website

A comprehensive, modern web application for the Student Library Council of Madan Mohan Malviya University of Technology, Gorakhpur. This application features separate user and admin panels with role-based access control, event management, resource sharing, PARTH AI chatbot, and much more.

## 🚀 Features

### User Panel
- **Public Landing Page**: Hero section, announcements, featured events
- **Student Dashboard**: Personalized dashboard with activity timeline
- **Event Management**: Browse, filter, and register for events
- **Digital Resources**: Search, download, and bookmark academic resources
- **Digital Library**: Browse books, check availability, make reservations
- **PARTH AI Chatbot**: Interactive AI assistant for academic queries
- **Forms System**: Submit various forms (feedback, requests, applications)
- **Profile Management**: Update profile, preferences, and settings
- **About SLC**: Team information and organizational structure
- **Contact**: Contact information and query submission

### Admin Panel
- **Separate Admin Login**: Secure authentication for administrators
- **Role-Based Access**: Different permissions for Main Admin vs Executive Admin
- **User Management**: Manage users, assign roles (Main Admin only)
- **Event Management**: Create, edit, and manage events
- **Resource Management**: Upload resources with version control
- **Content Management**: Manage announcements and website content
- **Analytics Dashboard**: Interactive charts and system metrics
- **Activity Logs**: Complete audit trail (Main Admin only)
- **System Settings**: Configure system preferences (Main Admin only)

### Technical Features
- **Responsive Design**: Mobile-first approach with touch optimization
- **Modern UI/UX**: Smooth animations and micro-interactions
- **Accessibility**: WCAG compliant with ARIA labels and keyboard navigation
- **Google OAuth**: Integration ready for Google authentication
- **Security**: Role-based access control and session management
- **Performance**: Optimized for fast loading and smooth interactions

## 📋 Prerequisites

Before deploying this application, ensure you have:

1. **Node.js** (version 14 or higher) - for local development
2. **Git** - for version control
3. **Modern Web Browser** - for testing
4. **Google OAuth Credentials** - for authentication (optional)
5. **Hosting Account** - Vercel, Netlify, or similar platform

## 🛠 Installation & Setup

### Local Development

1. **Download and Extract**
   ```bash
   # Extract the downloaded ZIP file
   unzip SLC-MMMUT-Website.zip
   cd SLC-MMMUT-Website
   ```

2. **Install Dependencies** (Optional - for development tools)
   ```bash
   npm install
   ```

3. **Configure Environment** (Optional)
   ```bash
   # Copy environment template
   cp .env.example .env
   
   # Edit .env file with your configurations
   nano .env
   ```

4. **Run Local Server**
   ```bash
   # Using Python (if installed)
   python -m http.server 8000
   
   # Using Node.js (if live-server is installed)
   npx live-server
   
   # Or simply open index.html in your browser
   ```

5. **Access Application**
   - Open http://localhost:8000 in your browser
   - Or directly open `index.html` file

### Testing Accounts

The application includes pre-configured test accounts:

#### User Accounts
- **Student**: priya.sharma@mmmut.ac.in / password123
- **Student**: rahul.kumar@mmmut.ac.in / password123

#### Admin Accounts  
- **Main Admin**: rajesh.kumar@mmmut.ac.in / admin123
- **Executive**: aarti.patel@mmmut.ac.in / exec123

## 🌐 Deployment Options

### Option 1: Vercel Deployment

1. **Install Vercel CLI**
   ```bash
   npm i -g vercel
   ```

2. **Login to Vercel**
   ```bash
   vercel login
   ```

3. **Deploy**
   ```bash
   vercel
   ```

4. **Follow Prompts**
   - Project name: `slc-mmmut-website`
   - Framework: `Other`
   - Build command: Leave empty (static site)
   - Output directory: `./`

### Option 2: Netlify Deployment

1. **Via Netlify CLI**
   ```bash
   # Install Netlify CLI
   npm install -g netlify-cli
   
   # Login
   netlify login
   
   # Deploy
   netlify deploy --dir=./ --prod
   ```

2. **Via Netlify Web Interface**
   - Go to [Netlify](https://netlify.com)
   - Drag and drop the extracted folder
   - Or connect your Git repository

### Option 3: GitHub Pages

1. **Create GitHub Repository**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/yourusername/slc-mmmut.git
   git push -u origin main
   ```

2. **Enable GitHub Pages**
   - Go to repository Settings → Pages
   - Select source: Deploy from a branch
   - Branch: main / (root)

### Option 4: Manual Hosting

1. **Upload Files**
   - Upload all files to your web hosting provider
   - Ensure `index.html` is in the root directory

2. **Configure Server** (if needed)
   - Ensure proper MIME types for CSS and JS files
   - Configure HTTPS if available

## ⚙️ Configuration

### Google OAuth Setup (Optional)

1. **Google Cloud Console**
   - Go to [Google Cloud Console](https://console.cloud.google.com)
   - Create a new project or select existing
   - Enable Google+ API

2. **Create OAuth Credentials**
   - Navigate to APIs & Services → Credentials
   - Create OAuth 2.0 Client ID
   - Add your domain to authorized origins

3. **Update Configuration**
   ```javascript
   // In assets/js/app.js, update:
   const GOOGLE_CLIENT_ID = 'your-google-client-id-here';
   ```

### Environment Variables

Create `.env` file for sensitive configurations:
```env
GOOGLE_CLIENT_ID=your_google_client_id_here
ADMIN_EMAIL=admin@mmmut.ac.in
SMTP_HOST=your_smtp_host
SMTP_PORT=587
SMTP_USER=your_email
SMTP_PASS=your_password
```

## 📱 Mobile Responsiveness

The application is fully responsive and optimized for:
- **Desktop**: 1920px and above
- **Laptop**: 1366px - 1919px  
- **Tablet**: 768px - 1365px
- **Mobile**: 320px - 767px

## 🔐 Security Features

- **Role-Based Access Control**: Different permissions for users and admins
- **Session Management**: Secure session handling
- **Input Validation**: Client-side form validation
- **XSS Protection**: Sanitized user inputs
- **CSRF Prevention**: Token-based protection (ready for backend integration)

## 🧪 Testing

### Manual Testing
1. **User Flow Testing**
   - Register new user account
   - Login with different user types
   - Navigate through all pages
   - Test form submissions
   - Verify role-based access

2. **Admin Flow Testing**
   - Login as admin
   - Test content management features
   - Verify analytics dashboard
   - Check activity logs

### Browser Testing
Test in multiple browsers:
- Chrome (recommended)
- Firefox
- Safari
- Edge

## 📊 Analytics & Monitoring

The application includes built-in analytics:
- **User Engagement**: Page views, session duration
- **Event Analytics**: Registration rates, popular events
- **Resource Usage**: Download statistics, popular resources
- **System Health**: Performance metrics, error tracking

## 🔧 Customization

### Branding
- Update colors in `assets/css/style.css`
- Replace logo and images in `assets/images/`
- Modify university information in JavaScript data

### Content
- Edit dummy data in `assets/js/app.js`
- Update static content in HTML files
- Customize forms and fields

### Features
- Enable/disable features in configuration
- Add new pages following existing patterns
- Integrate with external APIs

## 🐛 Troubleshooting

### Common Issues

1. **Blank Page**
   - Check browser console for errors
   - Ensure all files are properly uploaded
   - Verify file paths and permissions

2. **Styles Not Loading**
   - Check CSS file path in HTML
   - Verify MIME type configuration
   - Clear browser cache

3. **JavaScript Errors**
   - Check browser console
   - Ensure all dependencies are loaded
   - Verify file permissions

4. **Forms Not Working**
   - Check form validation
   - Verify event listeners are attached
   - Test with browser developer tools

### Getting Help

- Check browser developer tools console
- Verify all files are present and accessible
- Test with different browsers
- Check hosting provider documentation

## 📝 License

This project is developed for educational and institutional use at MMMUT Gorakhpur.

## 👥 Contributing

For contributions and improvements:
1. Fork the repository
2. Create feature branch
3. Submit pull request with detailed description

## 📞 Support

For technical support and queries:
- **Email**: slc@mmmut.ac.in  
- **Phone**: +91-551-2273958
- **Address**: Central Library, MMMUT Gorakhpur

## 🚀 Deployment Checklist

Before deploying to production:

- [ ] Update all placeholder content with actual data
- [ ] Configure Google OAuth credentials
- [ ] Set up SSL certificate (HTTPS)
- [ ] Test all functionality thoroughly
- [ ] Optimize images and assets
- [ ] Configure error pages (404, 500)
- [ ] Set up monitoring and analytics
- [ ] Create backup strategy
- [ ] Document admin procedures
- [ ] Train admin users on system usage

## 📈 Future Enhancements

Planned features for future releases:
- **Backend Integration**: Database and API implementation
- **Mobile App**: React Native mobile application
- **Advanced Analytics**: Detailed reporting and insights
- **Integration**: LMS and university system integration
- **AI Enhancement**: Advanced PARTH AI capabilities
- **Multilingual Support**: Hindi and English language options

---

**Developed for Student Library Council, MMMUT Gorakhpur**  
*Empowering academic excellence through digital innovation*