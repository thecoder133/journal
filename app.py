from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///journal.db"
db = SQLAlchemy(app)


class Entry(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(30), nullable=True)
    entry = db.Column(db.String(300), nullable=True)


with app.app_context():
    db.create_all()

entries = []


@app.route("/")
def index():
    return render_template("index.html", entries=Entry.query.all())


@app.route("/create", methods=["POST", "GET"])
def newEntry():
    if request.method == "POST":
        new_entry = Entry(title=request.form["title"], entry=request.form["entry"])
        db.session.add(new_entry)
        db.session.commit()
    return render_template("newEntry.html")


@app.route("/delete/<id>", methods=["POST", "GET"])
def delete(id):
    entry = Entry.query.get(id)
    db.session.delete(entry)
    db.session.commit()
    return redirect(url_for("index"))


@app.route("/update/<id>", methods=["POST", "GET"])
def update(id):
    entry = Entry.query.get(id)
    if request.method == "POST":
        entry.title = request.form["title"]
        entry.entry = request.form["entry"]
        db.session.commit()
        return redirect(url_for("index"))
    else:
        return render_template("update.html", entry=entry)


if __name__ == "__main__":
    app.run(debug=True)
