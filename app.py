from flask import Flask, render_template, redirect
import sqlite3

app = Flask(__name__)

# DATABASE SETUP
def init_db():

    conn = sqlite3.connect('coffee.db')

    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS coffees (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT,

            votes INTEGER
        )
    ''')

    # Insert default coffees only once
    cursor.execute("SELECT * FROM coffees")

    if len(cursor.fetchall()) == 0:

        coffees = [
            ('Cappuccino', 0),
            ('Espresso', 0),
            ('Latte', 0),
            ('Cold Coffee', 0)
        ]

        cursor.executemany(
            "INSERT INTO coffees(name, votes) VALUES (?,?)",
            coffees
        )

    conn.commit()
    conn.close()

init_db()

# HOME PAGE
@app.route('/')
def home():

    conn = sqlite3.connect('coffee.db')

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM coffees")

    coffees = cursor.fetchall()

    conn.close()

    return render_template(
        'index.html',
        coffees=coffees
    )

# VOTE ROUTE
@app.route('/vote/<int:id>')
def vote(id):

    conn = sqlite3.connect('coffee.db')

    cursor = conn.cursor()

    cursor.execute(
        "UPDATE coffees SET votes = votes + 1 WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)