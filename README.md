# Admin Dashboard

A simple Flask-based admin dashboard with a left-side navigation menu.

## Features

- **Responsive Left Sidebar Menu** - Easy navigation between sections
- **Dashboard** - Overview page with statistics
- **Customers** - View and manage customer information
- **About Us** - Company information and values
- **Contact Us** - Contact form with submission handling
- **Modern UI** - Clean and professional design with gradient styling

## Installation

1. Install Python 3.7 or higher

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Navigate to the project directory:
```bash
cd "d:\python project 2"
```

2. Run the Flask application:
```bash
python "admin pannel.py"
```

3. Open your browser and go to:
```
http://localhost:5000
```

## Project Structure

```
admin pannel.py          - Main Flask application
requirements.txt         - Python dependencies
templates/
  ├── dashboard.html    - Main dashboard page
  ├── customers.html    - Customer management page
  ├── about.html        - About Us page
  └── contact.html      - Contact Us page
static/
  └── style.css         - Stylesheet
```

## Navigation

The left sidebar menu includes:
- **Dashboard** - Overview with statistics
- **Customers** - Customer management
- **About Us** - Company information
- **Contact Us** - Contact form

## Features

- Clean and modern UI design
- Responsive layout for mobile devices
- Interactive forms
- Contact form submission
- Sample customer data
- Gradient styling with purple theme

## Customization

You can customize:
- Company name in the logo
- Menu items and routes
- Colors in `static/style.css`
- Customer data by modifying the route handlers
- About Us information in `app.py`

## Notes

The application uses:
- Flask for the backend
- HTML5 for structure
- CSS3 for styling
- Vanilla JavaScript for form handling

The customer data is currently static (mock data). To use a real database, integrate with SQLAlchemy or another ORM.
