from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
import os

basedir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'instance', 'example.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'change-this-secret-key'

db = SQLAlchemy(app)


class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False, unique=True)
    course = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)


with app.app_context():
    db.create_all()


# READ (list all students) + CREATE form is on same page
@app.route('/')
def index():
    students = Student.query.all()
    return render_template('index.html', students=students)


# CREATE
@app.route('/add', methods=['POST'])
def add_student():
    name = request.form.get('name')
    email = request.form.get('email')
    course = request.form.get('course')
    age = request.form.get('age')

    if not name or not email or not course or not age:
        flash('All fields are required.')
        return redirect(url_for('index'))

    new_student = Student(name=name, email=email, course=course, age=age)
    db.session.add(new_student)
    db.session.commit()
    flash('Student added successfully.')
    return redirect(url_for('index'))


# UPDATE
@app.route('/update/<int:id>', methods=['POST'])
def update_student(id):
    student = Student.query.get_or_404(id)
    student.name = request.form.get('name')
    student.email = request.form.get('email')
    student.course = request.form.get('course')
    student.age = request.form.get('age')
    db.session.commit()
    flash('Student updated successfully.')
    return redirect(url_for('index'))


# DELETE
@app.route('/delete/<int:id>')
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    flash('Student deleted successfully.')
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)