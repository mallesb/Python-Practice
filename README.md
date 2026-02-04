# IT Recruiting Consulting Website

A professional web application for an IT recruiting consulting company built with Python Flask.

## Features

- **Modern Responsive Design**: Fully responsive layout that works on all devices
- **Multiple Pages**: Home, About Us, Services, and Contact pages
- **Interactive Contact Form**: Form validation with Flask-WTF
- **Professional UI**: Clean, modern design with smooth animations
- **SEO Friendly**: Proper meta tags and semantic HTML
- **Production Ready**: Proper project structure following best practices

## Technology Stack

- **Backend**: Python 3.x, Flask 3.0
- **Frontend**: HTML5, CSS3, JavaScript
- **Forms**: Flask-WTF, WTForms
- **Styling**: Custom CSS with CSS Grid and Flexbox
- **Icons**: Font Awesome 6.4
- **Fonts**: Google Fonts (Poppins)

## Project Structure

```
Python-Practice/
├── app/
│   ├── __init__.py          # Application factory
│   ├── config.py            # Configuration settings
│   ├── routes.py            # URL routes and view functions
│   ├── forms.py             # WTForms definitions
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css    # Main stylesheet
│   │   └── js/
│   │       └── main.js      # JavaScript functionality
│   └── templates/
│       ├── base.html        # Base template
│       ├── index.html       # Home page
│       ├── about.html       # About Us page
│       ├── services.html    # Services page
│       └── contact.html     # Contact page
├── requirements.txt         # Python dependencies
└── run.py                   # Application entry point
```

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone or Navigate to Project Directory

```bash
cd c:\Learning\Python-Practice
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Set Environment Variables (Optional)

For production, set a secure secret key:

```bash
# Windows
set SECRET_KEY=your-secret-key-here

# macOS/Linux
export SECRET_KEY=your-secret-key-here
```

## Running the Application

### Development Mode

```bash
python run.py
```

The application will start on `http://localhost:5000`

### Production Mode

For production deployment, use a production WSGI server like Gunicorn:

```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 "app:create_app()"
```

## Configuration

Edit `app/config.py` to customize:

- **Company Information**: Name, contact details, address
- **Social Media Links**: LinkedIn, Twitter, Facebook
- **Security Settings**: Secret key, session lifetime
- **Environment Configs**: Development, Production, Testing

## Features Overview

### Home Page
- Hero section with call-to-action buttons
- Feature highlights
- Statistics showcase
- Company overview

### About Us Page
- Company introduction
- Mission and vision statements
- Core values
- Leadership team

### Services Page
- Comprehensive service offerings
- Detailed service descriptions
- Technology specializations
- Service features

### Contact Page
- Contact form with validation
- Company contact information
- Social media links
- Interactive form submission

## Customization

### Changing Colors

Edit CSS variables in `app/static/css/style.css`:

```css
:root {
    --primary-color: #2563eb;
    --secondary-color: #10b981;
    --dark-color: #1f2937;
    /* ... */
}
```

### Adding New Pages

1. Create route in `app/routes.py`
2. Create template in `app/templates/`
3. Update navigation in `base.html`

### Modifying Company Information

Update values in `app/config.py`:

```python
COMPANY_NAME = "Your Company Name"
COMPANY_EMAIL = "info@yourcompany.com"
# ... etc
```

## Form Handling

The contact form includes:
- Name validation (2-100 characters)
- Email validation
- Subject validation (5-200 characters)
- Message validation (10-1000 characters)
- CSRF protection
- Server-side and client-side validation

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers

## Security Features

- CSRF protection on forms
- Secret key configuration
- Input validation and sanitization
- Secure session management

## Deployment

### Heroku

1. Create `Procfile`:
```
web: gunicorn "app:create_app()"
```

2. Deploy:
```bash
heroku create your-app-name
git push heroku main
```

### Docker

1. Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:create_app()"]
```

2. Build and run:
```bash
docker build -t recruiting-website .
docker run -p 5000:5000 recruiting-website
```

## Future Enhancements

- Database integration for storing inquiries
- Email notifications for form submissions
- Admin dashboard
- Blog/News section
- Job listings functionality
- Candidate portal
- Client portal
- Analytics integration

## Troubleshooting

### Port Already in Use
```bash
# Change port in run.py
app.run(debug=True, port=5001)
```

### Module Not Found Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

## License

This project is created for educational purposes.

## Support

For questions or issues, please contact: info@testcompany.com

## Author

Created as a professional IT recruiting consulting website template.

---

**Note**: Remember to update sensitive information (SECRET_KEY, company details, contact information) before deploying to production.
