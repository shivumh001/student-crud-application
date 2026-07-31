# Student Registration - Flask CRUD Application

A simple Flask web application to perform CRUD (Create, Read, Update, Delete) operations for student registration, using SQLite as the database.

## Project Structure

```
project/
│
├── app.py                  # Main Flask application (routes, models, DB config)
├── templates/
│   └── index.html          # Frontend template (form + student table)
└── instance/
    └── example.db          # SQLite database (auto-created on first run)
```

## Features

- **Create**: Add new student records (name, email, course, age)
- **Read**: View all registered students in a table
- **Update**: Edit existing student details inline
- **Delete**: Remove a student record with confirmation prompt
- Flash messages for success/error feedback

## Requirements

- Python 3.7+
- Flask
- Flask-SQLAlchemy

## Installation

1. Clone or download the project files.

2. (Optional but recommended) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install flask flask_sqlalchemy
   ```

4. Ensure an `instance` folder exists in the project root (Flask uses this by convention to store instance-specific files like the database). It will be created automatically if it doesn't exist, but you can also create it manually:
   ```bash
   mkdir instance
   ```

## Running the App

Start the development server:

```bash
python app.py
```

The app will run at:

```
http://127.0.0.1:5000/
```

The SQLite database (`example.db`) will be created automatically inside the `instance/` folder on first run.

## Usage

- **Add a student**: Fill out the "Add New Student" form at the top of the page and click **Add Student**.
- **Update a student**: Edit the fields directly in the table row and click **Update**.
- **Delete a student**: Click **Delete** next to a row and confirm the prompt.

## Database Schema

**Student Table**

| Column | Type         | Constraints                  |
|--------|--------------|-------------------------------|
| id     | Integer      | Primary Key, Auto-increment   |
| name   | String(100)  | Not Null                      |
| email  | String(120)  | Not Null, Unique              |
| course | String(100)  | Not Null                      |
| age    | Integer      | Not Null                      |

## Notes

- `app.secret_key` is required for flash messages to work — change it to a secure random value before deploying.
- `debug=True` is enabled for development; disable it in production.
- This app uses server-rendered HTML (Jinja2 templates) with no external JS frameworks or extra files.

## License

Free to use and modify for learning or personal projects.
