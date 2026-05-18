from flask import Flask, render_template, request, redirect, url_for, jsonify
import json
import os
from datetime import datetime
from collections import Counter

app = Flask(__name__)

@app.template_filter('most_common')
def most_common_filter(lst):
    if not lst:
        return '—'
    counter = Counter(lst)
    return counter.most_common(1)[0][0]

DATA_FILE = 'entries.json'

def load_entries():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

def save_entries(entries):
    with open(DATA_FILE, 'w') as f:
        json.dump(entries, f, indent=2)

@app.route('/')
def index():
    entries = load_entries()
    entries_sorted = sorted(entries, key=lambda x: x['date'], reverse=True)
    return render_template('index.html', entries=entries_sorted)

@app.route('/add', methods=['GET', 'POST'])
def add_entry():
    if request.method == 'POST':
        entries = load_entries()
        entry = {
            'id': int(datetime.now().timestamp()),
            'date': request.form['date'],
            'mood': request.form['mood'],
            'weather': request.form['weather'],
            'temperature': request.form['temperature'],
            'note': request.form['note'],
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        entries.append(entry)
        save_entries(entries)
        return redirect(url_for('index'))
    today = datetime.now().strftime('%Y-%m-%d')
    return render_template('add.html', today=today)

@app.route('/delete/<int:entry_id>', methods=['POST'])
def delete_entry(entry_id):
    entries = load_entries()
    entries = [e for e in entries if e['id'] != entry_id]
    save_entries(entries)
    return redirect(url_for('index'))

@app.route('/api/entries')
def api_entries():
    return jsonify(load_entries())

if __name__ == '__main__':
    app.run(debug=True)
