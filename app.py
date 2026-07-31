from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Ensure instance folder exists
os.makedirs(app.instance_path, exist_ok=True)
DB_PATH = os.path.join(app.instance_path, 'example.db')


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    # Creates table only if it doesn't already exist -
    # safe even if example.db already exists with other tables
    conn.execute('''
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT NOT NULL,
            address TEXT
        )
    ''')
    conn.commit()
    conn.close()


@app.route('/')
def index():
    conn = get_db_connection()
    registrations = conn.execute('SELECT * FROM registrations ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('index.html', registrations=registrations, edit_row=None)


@app.route('/add', methods=['POST'])
def add():
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()
    phone = request.form.get('phone', '').strip()
    address = request.form.get('address', '').strip()

    if not name or not email or not phone:
        flash('Name, email and phone are required.', 'error')
        return redirect(url_for('index'))

    try:
        conn = get_db_connection()
        conn.execute(
            'INSERT INTO registrations (name, email, phone, address) VALUES (?, ?, ?, ?)',
            (name, email, phone, address)
        )
        conn.commit()
        conn.close()
        flash('Registration added successfully.', 'success')
    except sqlite3.IntegrityError:
        flash('Email already registered.', 'error')

    return redirect(url_for('index'))


@app.route('/edit/<int:reg_id>', methods=['GET', 'POST'])
def edit(reg_id):
    conn = get_db_connection()
    registration = conn.execute('SELECT * FROM registrations WHERE id = ?', (reg_id,)).fetchone()

    if registration is None:
        conn.close()
        flash('Registration not found.', 'error')
        return redirect(url_for('index'))

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()
        address = request.form.get('address', '').strip()

        try:
            conn.execute(
                'UPDATE registrations SET name = ?, email = ?, phone = ?, address = ? WHERE id = ?',
                (name, email, phone, address, reg_id)
            )
            conn.commit()
            flash('Registration updated successfully.', 'success')
        except sqlite3.IntegrityError:
            flash('Email already registered.', 'error')
        finally:
            conn.close()
        return redirect(url_for('index'))

    conn.close()
    conn2 = get_db_connection()
    registrations = conn2.execute('SELECT * FROM registrations ORDER BY id DESC').fetchall()
    conn2.close()
    return render_template('index.html', registrations=registrations, edit_row=registration)


@app.route('/delete/<int:reg_id>')
def delete(reg_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM registrations WHERE id = ?', (reg_id,))
    conn.commit()
    conn.close()
    flash('Registration deleted successfully.', 'success')
    return redirect(url_for('index'))


if __name__ == '__main__':
    init_db()
    app.run(debug=True)