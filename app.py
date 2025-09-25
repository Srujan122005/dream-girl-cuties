from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Database setup for storing contact form submissions
def init_db():
    conn = sqlite3.connect('babycare.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS contacts
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                 name TEXT NOT NULL,
                 email TEXT NOT NULL,
                 message TEXT NOT NULL,
                 date TEXT NOT NULL)''')
    conn.commit()
    conn.close()

# Home page
@app.route('/')
def home():
    return render_template('index.html')

# About page
@app.route('/about')
def about():
    return render_template('about.html')

# Tips page
@app.route('/tips')
def tips():
    return render_template('tips.html')

# Contact page
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        conn = sqlite3.connect('babycare.db')
        c = conn.cursor()
        c.execute("INSERT INTO contacts (name, email, message, date) VALUES (?, ?, ?, ?)",
                  (name, email, message, date))
        conn.commit()
        conn.close()
        
        return redirect(url_for('contact_success'))
    
    return render_template('contact.html')

# Contact success page
@app.route('/contact_success')
def contact_success():
    return render_template('contact_success.html')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)