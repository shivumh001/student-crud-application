# Grand Stay Hotel – Registration CRUD App

A visually enhanced Flask web application for managing hotel guest
registrations, featuring a navigation bar, animated buttons, glass-style
UI, and a hotel background image — backed by SQLite.

## Project Structure

project/
│── app.py
│── templates/
│   └── index.html
│── instance/
│   └── example.db   (auto-created on first run)

## Features

- Sticky navigation bar with smooth hover-underline animation
- Hero section with a hotel background image (fetched via URL, no
  extra image files required)
- Glassmorphism-style form and table container
- Animated gradient buttons with hover/press effects
- Add, edit, and delete guest registrations
- Flash messages with slide-in animation for success/error feedback
- Fully responsive layout (mobile-friendly navbar and form)
- Uses Flask's `instance` folder for the SQLite database
- Automatically creates the `registrations` table using
  `CREATE TABLE IF NOT EXISTS`, so if `example.db` already exists
  (with other tables), it will simply add the new table without
  affecting existing data

## Requirements

- Python 3.8+
- Flask
- Internet connection (for the background hotel image loaded from
  Unsplash CDN)

Install dependencies:

    pip install flask

## Setup & Run

1. Place `app.py` in your project root.
2. Create a `templates` folder and place `index.html` inside it.
3. Run the app:

       python app.py

4. The `instance/example.db` SQLite file and `registrations` table
   are created automatically on startup.
5. Open your browser at:

       http://127.0.0.1:5000

## Database Notes

- Database file: `instance/example.db`
- Table: `registrations`
  - id (INTEGER, Primary Key, Auto-increment)
  - name (TEXT, Required)
  - email (TEXT, Required, Unique)
  - phone (TEXT, Required)
  - address (TEXT, Optional)

## UI Notes

- The background image is loaded from an external Unsplash URL, so
  no image files need to be stored locally.
- Navigation links (`Home`, `Register`, `Guest List`) scroll to
  matching sections on the same page via anchor IDs.
- All animations are pure CSS (no JavaScript required).

## Security Note

Change the `app.secret_key` value in `app.py` to a strong, random
secret before deploying to production. Example:

    import secrets
    print(secrets.token_hex(16))

Use the generated value as your secret key instead of the
placeholder string.

## License

Free to use and modify for personal or educational purposes.
