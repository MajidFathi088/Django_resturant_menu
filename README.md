# Django Restaurant Menu

A full-stack restaurant menu web application built with **Django** and **SQLite**, featuring an admin panel for managing menu items, item detail views, and a **QR code generator** so guests can open the digital menu from a table QR code.

## Features
- Menu listing page and individual item detail pages (`templates/index.html`, `templates/menu_item_detail.html`)
- Django Admin integration (`resturant_menu/admin.py`) for adding and updating dishes
- Built-in QR code script (`QR.py`) using `qrcode` to generate a scannable `qrcode.png` for the menu URL

## Project Structure
- `mysite/` — Django project configuration and root URL routing
- `resturant_menu/` — Menu app (models, views, URLs, admin configuration)
- `templates/` — HTML templates (`base.html`, `index.html`, `menu_item_detail.html`)
- `QR.py` — Generates `qrcode.png` pointing to the menu URL

## Setup & Usage
1. Install dependencies:
   ```bash
   pip install django qrcode pillow
   ```
2. Run migrations and start the development server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
3. Visit `http://127.0.0.1:8000` in your browser (or `/admin` to manage menu items).
4. Optional: run `python QR.py` to regenerate `qrcode.png`.
