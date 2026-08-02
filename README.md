# ☕ CoWo — Co-Working Cafe Finder

A Flask web app for discovering cafes that are good for working from — rating each spot on WiFi strength and coffee quality, with a detail page for opening hours and location.

## ✨ Features
- Browse all cafes in a responsive card grid (name, image, location)
- Click into a cafe for full details: WiFi rating, coffee rating, opening/closing hours, and a Google Maps link
- Cafe records stored in a relational database via SQLAlchemy ORM
- Form (WTForms + CKEditor) ready for adding new cafes with rich-text descriptions

## 🛠 Tech Stack
`Python` · `Flask` · `Flask-SQLAlchemy` · `Flask-WTF` · `Flask-CKEditor` · `SQLite` · `Bootstrap 5` · `python-dotenv`

## 📁 Project Structure
```
├── main.py              # Flask app, routes, and Cafe model
├── forms.py              # WTForms form for adding a cafe
├── templates/
│   ├── index.html         # Cafe grid / home page
│   ├── cafe.html           # Single cafe detail page
│   ├── add_cafes.html    # Add-cafe form
│   ├── header.html / footer.html
├── static/assets/         # CSS and images
└── instance/cafes.db     # SQLite database
```

## 🚀 Getting Started

1. **Clone the repo**
   ```bash
   git clone https://github.com/Anushree876/cowo-cafe-finder.git
   cd cowo-cafe-finder
   ```

2. **Install dependencies**
   ```bash
   pip install flask flask-sqlalchemy flask-wtf flask-ckeditor python-dotenv
   ```

3. **Set up environment variables** — create a `.env` file:
   ```
   FLASK_KEY=your-secret-key
   DB_URI=sqlite:///cafes.db
   ```

4. **Run the app**
   ```bash
   python main.py
   ```
   Visit `http://127.0.0.1:5000` in your browser.

## 🗺 Routes
| Route | Method | Description |
|---|---|---|
| `/` | GET | List all cafes |
| `/cafes/<cafe_id>` | GET, POST | View a single cafe's details |

## 📌 Notes
- The database seeds itself on first run (`db.create_all()`); a commented-out block in `main.py` shows how to add sample cafe entries.
- Built as a portfolio project to practice Flask, SQLAlchemy ORM, and WTForms with rich-text fields.
