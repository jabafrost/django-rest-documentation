### Project Title

Django REST Documentation Project

### Description

This Django project provides a documentation site with authentication functionality. Users can register, log in, log out, reset passwords, and manage their account. The project uses Django 5.1 and Django REST Framework.

### Features

User registration, login, and logout

Password reset and change functionality

User dashboard

Static templates with CSS styling

### Requirements

Python 3.10+

Django 5.1

djangorestframework 3.15.2

### Project Structure
JoseAbarcaFrost_documentation_6/
├── manage.py
├── documentation/
│   ├── urls.py
│   ├── views.py
│   ├── templates/documentation/...
│   └── static/...
└── JoseAbarcaFrost_documentation_6/
    ├── settings.py
    └── urls.py

### URL Endpoints
Path	View	Description
/	index	Homepage
/login/	login_doc	User login page
/logout/	logout_doc	User logout page
/register/	register_doc	User registration page
/user/	user_doc	User dashboard
/password_reset/	pass_reset_doc	Password reset page
/password_reset_confirm/	pass_reset_confirm_doc	Password reset confirmation
/password_change/	pass_change_doc	Change password page

### Running the Project

Navigate to the project folder:

cd JoseAbarcaFrost_documentation_6


Apply migrations:

python manage.py migrate


Create a superuser (optional):

python manage.py createsuperuser


Run the development server:

python manage.py runserver


Open http://127.0.0.1:8000/ in your browser.

### Static Files

CSS and images are located in documentation/static/. Templates are located in documentation/templates/documentation/.

### Author

Jose Abarca Frost