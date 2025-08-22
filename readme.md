********************
CardStore
********************

CardStore is a Django-based web application for browsing and purchasing greeting cards. It includes automated Selenium tests for verifying front-end functionality.

---

## Table of Contents ##

- [Features](#features)  
- [Technologies](#technologies)  
- [Setup & Installation](#setup--installation)  
- [Running the Server](#running-the-server)  
- [Running Tests](#running-tests)  
- [Project Structure](#project-structure)  


---

## Features ##

- Browse greeting cards by category  
- View card details with images, description, and price  
- Add cards to cart (future enhancement)  
- Responsive UI using Bootstrap 5  
- Automated Selenium tests for pages  

---

## Technologies ##

- Python 3.12  
- Django 4.x  
- Pillow 10.0.0
- Selenium  4.10
- Chrome WebDriver  
- Bootstrap 5  
- SQLite (default)  

---

## Setup & Installation ##

1. **Clone the repository:**

```bash
git clone https://github.com/yourusername/CardStore.git
cd CardStore


2.Create a virtual environment and activate it:

python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

3.Install dependencies:

pip install -r requirements.txt

4.Apply migrations:

python manage.py migrate

5.Create a superuser (optional, for admin access):

python manage.py createsuperuser

6.Running the Server

python manage.py runserver

Access the application at: http://127.0.0.1:8000/


## Running Tests ##


1. Django Tests:

python manage.py test

2.Selenium Tests:
Make sure the Django server is running, then:


python manage.py test cards.selenium_tests.test_card_list


## Project Structure ##


CardStore/
|   db.sqlite3
|   manage.py
|   New Text Document.txt
|   project_structure.txt
|   requirements.txt
|
+---cards			# Django app for card management
|   |   admin.py
|   |   apps.py
|   |   models.py
|   |   tests.py
|   |   urls.py
|   |   views.py
|   |   __init__.py
|   |
|   +---migrations
|   |       0001_initial.py
|   |       0002_card_image.py
|   |       0003_alter_card_price.py
|   |       0004_product.py
|   |       0005_card_description.py
|   |       __init__.py
|   |
|   +---selenium_tests            # Selenium test scripts
|   |       test_card_list.py
|   |       _init_.py
|   |
|   +---tests
|   |       test_views.py
|   |       _init_.py
|   |
|   \---__pycache__
+---CardStore              # Project settings
|       asgi.py
|       settings.py
|       urls.py
|       wsgi.py
|       __init__.py
|
├─ venv/                  # Virtual environment
+---media
|   \---cards
|           birthday.jpeg
|           birthday.webp
|           christmas1.jpeg
|           christmasII.webp
|           holiday.webp
|           thankyou.jpeg
|
+---static
|   +---css
|   |       styles.css
|   |
|   \---slider
|           slide1.jpg
|           slide2.jpg
|           slide3.jpg
|
\---templates
    |   base.html
    |
    \---cards
            about.html
            product_detail.html
            shop.html

