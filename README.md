## Django Login & Signup System

A beginner-friendly user authentication project built using Python and Django.

## Features

- User Registration (Signup)
- User Login
- Phone Number Verification
- Forgot Password
- Password Reset
- Dynamic Welcome Page

## Technologies Used

- Python
- Django
- HTML
- SQLite

## Project Structure

```text
myapp/
├── loginapp/
│   ├── migrations/
│   ├── templates/
│   │   ├── index.html
│   │   ├── signup.html
│   │   ├── verify.html
│   │   ├── newpassword.html
│   │   └── welcome.html
│   ├── models.py
│   ├── views.py
│   └── admin.py
├── myapp/
│   ├── settings.py
│   └── urls.py
├── manage.py
└── .gitignore
```

## How to Run Locally

1. Clone the repository:

```bash
git clone https://github.com/Naveens-code/django-login-signup.git
```

2. Navigate to the project directory:

```bash
cd django-login-signup
```

3. Install Django:

```bash
pip install django
```

4. Apply migrations:

```bash
python manage.py migrate
```

5. Start the development server:

```bash
python manage.py runserver
```

6. Open `http://127.0.0.1:8000/` in your browser.

## Learning Objectives

This project helped me understand Django fundamentals, including:

- Models and database operations
- Views and URL routing
- Templates and dynamic content
- GET and POST requests
- Form handling
- Try-except error handling
- Django sessions

## Author

Naveenkannan
