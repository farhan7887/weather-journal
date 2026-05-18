# 🌤️ Weather Journal — Flask Web App

Apni daily weather aur mood track karne ka sundar app!

## Features
- Rozana ki entry add karein (date, mausam, mood, temperature, notes)
- Saari entries ek jagah dekhein
- Entries delete karein
- Stats bar (total entries, common mood, common weather)

## Local Chalane Ka Tarika

```bash
# 1. Dependencies install karein
pip install -r requirements.txt

# 2. App run karein
python app.py

# 3. Browser mein kholein
# http://localhost:5000
```

## GitHub pe Deploy (Render.com — FREE)

### Step 1: GitHub pe Upload karein
```bash
git init
git add .
git commit -m "Weather Journal - first commit"
git branch -M main
git remote add origin https://github.com/TUMHARA_USERNAME/weather-journal.git
git push -u origin main
```

### Step 2: Render.com pe Deploy
1. [render.com](https://render.com) pe account banayein (free)
2. "New Web Service" click karein
3. GitHub repo connect karein
4. Settings:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
5. "Deploy" dabayein — done! ✅

## Project Structure
```
weather-journal/
├── app.py              ← Main Flask app (Python logic)
├── requirements.txt    ← Dependencies list
├── Procfile            ← Deployment config
├── entries.json        ← Data file (auto banta hai)
└── templates/
    ├── index.html      ← Home page
    └── add.html        ← Entry add karne ka page
```

## Concepts Used (1st Semester)
- Variables, Functions, Lists
- File I/O (JSON read/write)
- Loops & Conditionals
- Flask (Web Framework)
- HTML Templates (Jinja2)
