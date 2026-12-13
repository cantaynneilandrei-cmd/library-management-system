<<<<<<< HEAD

from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Connect to the database
def get_db():
    conn = sqlite3.connect("contacts.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create or update the database
def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT,
            last_name TEXT,
            home_address TEXT,
            contact_number TEXT
        )
    """)

    # Add new columns if the old database is being used
    columns = [
        row["name"]
        for row in conn.execute("PRAGMA table_info(contacts)").fetchall()
    ]

    new_columns = {
        "first_name": "TEXT",
        "last_name": "TEXT",
        "home_address": "TEXT",
        "contact_number": "TEXT"
    }

    for column, data_type in new_columns.items():
        if column not in columns:
            conn.execute(
                f"ALTER TABLE contacts ADD COLUMN {column} {data_type}"
            )

    # Preserve information from the previous database format
    if "name" in columns:
        old_contacts = conn.execute(
            "SELECT id, name FROM contacts"
        ).fetchall()

        for contact in old_contacts:
            if not contact["name"]:
                continue

            parts = contact["name"].strip().split(" ", 1)
            first = parts[0]
            last = parts[1] if len(parts) > 1 else ""

            conn.execute("""
                UPDATE contacts
                SET first_name = COALESCE(NULLIF(first_name, ''), ?),
                    last_name = COALESCE(NULLIF(last_name, ''), ?)
                WHERE id = ?
            """, (first, last, contact["id"]))

    if "address" in columns:
        conn.execute("""
            UPDATE contacts
            SET home_address = address
            WHERE (home_address IS NULL OR home_address = '')
        """)

    if "phone" in columns:
        conn.execute("""
            UPDATE contacts
            SET contact_number = phone
            WHERE (contact_number IS NULL OR contact_number = '')
        """)

    conn.commit()
    conn.close()

# Homepage and search
@app.route("/")
def home():
    search = request.args.get("search", "").strip()

    conn = get_db()

    if search:
        contacts = conn.execute("""
            SELECT * FROM contacts
            WHERE first_name LIKE ?
               OR last_name LIKE ?
               OR home_address LIKE ?
               OR contact_number LIKE ?
            ORDER BY first_name, last_name
        """, tuple([f"%{search}%"] * 4)).fetchall()
    else:
        contacts = conn.execute("""
            SELECT * FROM contacts
            ORDER BY first_name, last_name
        """).fetchall()

    conn.close()

    return render_template(
        "index.html",
        contacts=contacts,
        search=search
    )

# Add a contact
@app.route("/add", methods=["POST"])
def add():
    first_name = request.form.get("first_name", "").strip()
    last_name = request.form.get("last_name", "").strip()
    home_address = request.form.get("home_address", "").strip()
    contact_number = request.form.get("contact_number", "").strip()

    if not first_name or not last_name:
        return "First name and last name are required.", 400

    conn = get_db()

    conn.execute("""
        INSERT INTO contacts
        (first_name, last_name, home_address, contact_number)
        VALUES (?, ?, ?, ?)
    """, (first_name, last_name, home_address, contact_number))

    conn.commit()
    conn.close()

    return redirect(url_for("home"))

# View a contact
@app.route("/view/<int:id>")
def view(id):
    conn = get_db()

    contact = conn.execute(
        "SELECT * FROM contacts WHERE id = ?", (id,)
    ).fetchone()

    conn.close()

    if contact is None:
        return "Contact not found.", 404

    return render_template("view.html", contact=contact)

# Edit a contact
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    conn = get_db()

    contact = conn.execute(
        "SELECT * FROM contacts WHERE id = ?", (id,)
    ).fetchone()

    if contact is None:
        conn.close()
        return "Contact not found.", 404

    if request.method == "POST":
        first_name = request.form.get("first_name", "").strip()
        last_name = request.form.get("last_name", "").strip()
        home_address = request.form.get("home_address", "").strip()
        contact_number = request.form.get("contact_number", "").strip()

        if not first_name or not last_name:
            conn.close()
            return "First name and last name are required.", 400

        conn.execute("""
            UPDATE contacts
            SET first_name = ?,
                last_name = ?,
                home_address = ?,
                contact_number = ?
            WHERE id = ?
        """, (first_name, last_name, home_address, contact_number, id))

        conn.commit()
        conn.close()

        return redirect(url_for("home"))

    conn.close()

    return render_template("edit.html", contact=contact)

# Delete a contact
@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    conn = get_db()

    conn.execute(
        "DELETE FROM contacts WHERE id = ?", (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True, use_reloader=False)
else:
=======

from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Connect to the database
def get_db():
    conn = sqlite3.connect("contacts.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create or update the database
def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT,
            last_name TEXT,
            home_address TEXT,
            contact_number TEXT
        )
    """)

    # Add new columns if the old database is being used
    columns = [
        row["name"]
        for row in conn.execute("PRAGMA table_info(contacts)").fetchall()
    ]

    new_columns = {
        "first_name": "TEXT",
        "last_name": "TEXT",
        "home_address": "TEXT",
        "contact_number": "TEXT"
    }

    for column, data_type in new_columns.items():
        if column not in columns:
            conn.execute(
                f"ALTER TABLE contacts ADD COLUMN {column} {data_type}"
            )

    # Preserve information from the previous database format
    if "name" in columns:
        old_contacts = conn.execute(
            "SELECT id, name FROM contacts"
        ).fetchall()

        for contact in old_contacts:
            if not contact["name"]:
                continue

            parts = contact["name"].strip().split(" ", 1)
            first = parts[0]
            last = parts[1] if len(parts) > 1 else ""

            conn.execute("""
                UPDATE contacts
                SET first_name = COALESCE(NULLIF(first_name, ''), ?),
                    last_name = COALESCE(NULLIF(last_name, ''), ?)
                WHERE id = ?
            """, (first, last, contact["id"]))

    if "address" in columns:
        conn.execute("""
            UPDATE contacts
            SET home_address = address
            WHERE (home_address IS NULL OR home_address = '')
        """)

    if "phone" in columns:
        conn.execute("""
            UPDATE contacts
            SET contact_number = phone
            WHERE (contact_number IS NULL OR contact_number = '')
        """)

    conn.commit()
    conn.close()

# Homepage and search
@app.route("/")
def home():
    search = request.args.get("search", "").strip()

    conn = get_db()

    if search:
        contacts = conn.execute("""
            SELECT * FROM contacts
            WHERE first_name LIKE ?
               OR last_name LIKE ?
               OR home_address LIKE ?
               OR contact_number LIKE ?
            ORDER BY first_name, last_name
        """, tuple([f"%{search}%"] * 4)).fetchall()
    else:
        contacts = conn.execute("""
            SELECT * FROM contacts
            ORDER BY first_name, last_name
        """).fetchall()

    conn.close()

    return render_template(
        "index.html",
        contacts=contacts,
        search=search
    )

# Add a contact
@app.route("/add", methods=["POST"])
def add():
    first_name = request.form.get("first_name", "").strip()
    last_name = request.form.get("last_name", "").strip()
    home_address = request.form.get("home_address", "").strip()
    contact_number = request.form.get("contact_number", "").strip()

    if not first_name or not last_name:
        return "First name and last name are required.", 400

    conn = get_db()

    conn.execute("""
        INSERT INTO contacts
        (first_name, last_name, home_address, contact_number)
        VALUES (?, ?, ?, ?)
    """, (first_name, last_name, home_address, contact_number))

    conn.commit()
    conn.close()

    return redirect(url_for("home"))

# View a contact
@app.route("/view/<int:id>")
def view(id):
    conn = get_db()

    contact = conn.execute(
        "SELECT * FROM contacts WHERE id = ?", (id,)
    ).fetchone()

    conn.close()

    if contact is None:
        return "Contact not found.", 404

    return render_template("view.html", contact=contact)

# Edit a contact
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    conn = get_db()

    contact = conn.execute(
        "SELECT * FROM contacts WHERE id = ?", (id,)
    ).fetchone()

    if contact is None:
        conn.close()
        return "Contact not found.", 404

    if request.method == "POST":
        first_name = request.form.get("first_name", "").strip()
        last_name = request.form.get("last_name", "").strip()
        home_address = request.form.get("home_address", "").strip()
        contact_number = request.form.get("contact_number", "").strip()

        if not first_name or not last_name:
            conn.close()
            return "First name and last name are required.", 400

        conn.execute("""
            UPDATE contacts
            SET first_name = ?,
                last_name = ?,
                home_address = ?,
                contact_number = ?
            WHERE id = ?
        """, (first_name, last_name, home_address, contact_number, id))

        conn.commit()
        conn.close()

        return redirect(url_for("home"))

    conn.close()

    return render_template("edit.html", contact=contact)

# Delete a contact
@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    conn = get_db()

    conn.execute(
        "DELETE FROM contacts WHERE id = ?", (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True, use_reloader=False)
else:
    init_db()