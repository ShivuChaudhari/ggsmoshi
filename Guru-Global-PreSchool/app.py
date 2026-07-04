import csv
import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ---------------- CSV SETUP ----------------
ENQUIRY_FILE = os.path.join(os.path.dirname(__file__), "enquiries.csv")
ENQUIRY_HEADERS = [
    "timestamp", "parent_name", "child_name", "age",
    "mobile", "class", "message"
]

def init_enquiry_file():
    """Create the CSV file with headers if it doesn't already exist."""
    if not os.path.exists(ENQUIRY_FILE):
        with open(ENQUIRY_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(ENQUIRY_HEADERS)

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("index.html")

# ---------------- ABOUT ----------------
@app.route("/about")
def about():
    return render_template("about.html")

# ---------------- CAREERS ----------------
@app.route("/careers")
def careers():
    return render_template("careers.html")

# ---------------- PROGRAMS / ADMISSIONS ----------------
@app.route("/admissions", methods=["GET", "POST"])
def admissions():
    success = False

    if request.method == "POST":
        init_enquiry_file()

        row = [
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            request.form.get("parent_name", "").strip(),
            request.form.get("child_name", "").strip(),
            request.form.get("age", "").strip(),
            request.form.get("mobile", "").strip(),
            request.form.get("class", "").strip(),
            request.form.get("message", "").strip(),
        ]

        try:
            with open(ENQUIRY_FILE, "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(row)
        except PermissionError:
            fallback_file = os.path.join(
                os.path.dirname(__file__),
                f"enquiries_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            )
            with open(fallback_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(ENQUIRY_HEADERS)
                writer.writerow(row)

        return redirect(url_for("admissions", success=1))

    success = request.args.get("success") == "1"
    return render_template("admissions_premium.html", success=success)

# ---------------- GALLERY ----------------
@app.route("/gallery")
def gallery():
    return render_template("gallery.html")

# ---------------- EVENTS ----------------
@app.route("/events")
def events():
    return render_template("events.html")

# ---------------- CONTACT ----------------
@app.route("/contact")
def contact():
    return render_template("contact.html")

# ---------------- LOGIN ----------------
@app.route("/login")
def login():
    return render_template("login.html")

# ---------------- ADMIN DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


if __name__ == "__main__":
    init_enquiry_file()
    app.run(debug=True)