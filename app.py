import calendar
import json
import os
import sqlite3
from datetime import date, datetime, timedelta

from flask import Flask, abort, g, jsonify, redirect, render_template, request, url_for

from prep_data import CATEGORIES, QUESTIONS, TIPS
from resume_data import TEMPLATES, from_form, sample

app = Flask(__name__)
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jobapp.db")
KINDS = {"important": "Important date", "reminder": "Reminder", "due": "Due date", "interview": "Interview"}

SCHEMA = """
CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, date TEXT NOT NULL, time TEXT,
    kind TEXT NOT NULL DEFAULT 'reminder', notes TEXT, done INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS prep_notes (
    question_id INTEGER PRIMARY KEY, answer TEXT NOT NULL DEFAULT '', practiced INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS resumes (
    id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, template TEXT NOT NULL, data TEXT NOT NULL,
    updated TEXT NOT NULL);
"""


def db():
    if "db" not in g:
        g.db = sqlite3.connect(DB, timeout=10)
        g.db.row_factory = sqlite3.Row
    return g.db


def init_db():
    with sqlite3.connect(DB) as conn:
        conn.executescript(SCHEMA)


init_db()


@app.teardown_appcontext
def close_db(_):
    conn = g.pop("db", None)
    if conn:
        conn.close()


@app.context_processor
def inject_globals():
    return {"kinds": KINDS}


# ---------- Calendar ----------
@app.route("/")
def index():
    today = date.today()
    try:
        y, m = map(int, request.args.get("month", today.strftime("%Y-%m")).split("-"))
        first = date(y, m, 1)
    except ValueError:
        first = today.replace(day=1)

    weeks = calendar.Calendar(firstweekday=6).monthdatescalendar(first.year, first.month)
    rows = db().execute(
        "SELECT * FROM events WHERE date BETWEEN ? AND ? ORDER BY time",
        (weeks[0][0].isoformat(), weeks[-1][-1].isoformat()),
    ).fetchall()
    by_day = {}
    for r in rows:
        by_day.setdefault(r["date"], []).append(r)

    overdue = db().execute(
        "SELECT * FROM events WHERE done=0 AND date < ? ORDER BY date", (today.isoformat(),)
    ).fetchall()
    upcoming = db().execute(
        "SELECT * FROM events WHERE done=0 AND date BETWEEN ? AND ? ORDER BY date, time",
        (today.isoformat(), (today + timedelta(days=14)).isoformat()),
    ).fetchall()
    return render_template(
        "calendar.html", weeks=weeks, by_day=by_day, first=first, today=today, overdue=overdue,
        upcoming=upcoming, selected=request.args.get("date", today.isoformat()),
        prev_m=(first - timedelta(days=1)).strftime("%Y-%m"),
        next_m=(first + timedelta(days=32)).replace(day=1).strftime("%Y-%m"),
    )


@app.post("/add")
def add():
    f = request.form
    db().execute(
        "INSERT INTO events (title, date, time, kind, notes) VALUES (?,?,?,?,?)",
        (f["title"].strip(), f["date"], f.get("time") or None,
         f.get("kind") if f.get("kind") in KINDS else "reminder", f.get("notes", "").strip()),
    )
    db().commit()
    return redirect(url_for("index", month=f["date"][:7], date=f["date"]))


@app.post("/done/<int:event_id>")
def toggle_done(event_id):
    db().execute("UPDATE events SET done = 1 - done WHERE id=?", (event_id,))
    db().commit()
    return redirect(request.referrer or url_for("index"))


@app.post("/delete/<int:event_id>")
def delete(event_id):
    db().execute("DELETE FROM events WHERE id=?", (event_id,))
    db().commit()
    return redirect(request.referrer or url_for("index"))


@app.get("/api/due")
def api_due():
    now = datetime.now()
    today = now.date().isoformat()
    rows = db().execute(
        "SELECT id, title, kind, date, time FROM events WHERE done=0 AND date <= ?", (today,)
    ).fetchall()
    return jsonify([dict(r) for r in rows
                    if r["date"] < today or not r["time"] or r["time"] <= now.strftime("%H:%M")])


# ---------- Interview prep ----------
@app.route("/prep")
def prep():
    cat = request.args.get("cat", "All")
    notes = {r["question_id"]: r for r in db().execute("SELECT * FROM prep_notes")}
    shown = [q for q in QUESTIONS if cat in ("All", q["cat"])]
    today = date.today()
    nxt = db().execute(
        "SELECT * FROM events WHERE kind='interview' AND done=0 AND date >= ? ORDER BY date, time LIMIT 1",
        (today.isoformat(),),
    ).fetchone()
    return render_template(
        "prep.html", questions=shown, notes=notes, cat=cat, categories=CATEGORIES, tips=TIPS,
        practiced=sum(1 for n in notes.values() if n["practiced"]), total=len(QUESTIONS), nxt=nxt,
        days_left=(date.fromisoformat(nxt["date"]) - today).days if nxt else None,
    )


@app.post("/prep/save/<int:qid>")
def prep_save(qid):
    db().execute(
        """INSERT INTO prep_notes (question_id, answer, practiced) VALUES (?,?,?)
           ON CONFLICT(question_id) DO UPDATE SET answer=excluded.answer, practiced=excluded.practiced""",
        (qid, request.form.get("answer", "").strip(), 1 if request.form.get("practiced") else 0),
    )
    db().commit()
    return redirect(url_for("prep", cat=request.form.get("cat", "All")) + f"#q{qid}")


# ---------- Resumes ----------
def get_resume(rid):
    row = db().execute("SELECT * FROM resumes WHERE id=?", (rid,)).fetchone()
    if not row:
        abort(404)
    return {"id": row["id"], "name": row["name"],
            "template": row["template"] if row["template"] in TEMPLATES else "classic",
            "data": json.loads(row["data"]), "updated": row["updated"]}


@app.route("/resumes")
def resumes():
    rows = db().execute("SELECT id, name, template, updated FROM resumes ORDER BY updated DESC").fetchall()
    items = [{"id": r["id"], "name": r["name"], "updated": r["updated"],
              "template": r["template"] if r["template"] in TEMPLATES else "classic"} for r in rows]
    return render_template("resumes.html", resumes=items, templates=TEMPLATES)


@app.post("/resumes/new")
def resume_new():
    t = request.form.get("template", "classic")
    if t not in TEMPLATES:
        t = "classic"
    cur = db().execute(
        "INSERT INTO resumes (name, template, data, updated) VALUES (?,?,?,?)",
        (f"My {TEMPLATES[t]['name']} resume", t, json.dumps(sample()), datetime.now().isoformat(timespec="minutes")),
    )
    db().commit()
    return redirect(url_for("resume_edit", rid=cur.lastrowid))


@app.route("/resumes/<int:rid>/edit", methods=["GET", "POST"])
def resume_edit(rid):
    r = get_resume(rid)
    if request.method == "POST":
        db().execute(
            "UPDATE resumes SET name=?, data=?, updated=? WHERE id=?",
            (request.form.get("resume_name", r["name"]).strip() or r["name"],
             json.dumps(from_form(request.form)), datetime.now().isoformat(timespec="minutes"), rid),
        )
        db().commit()
        return redirect(url_for("resume_view", rid=rid))
    return render_template("resume_edit.html", r=r, templates=TEMPLATES)


@app.route("/resumes/<int:rid>")
def resume_view(rid):
    return render_template("resume_view.html", r=get_resume(rid), templates=TEMPLATES)


@app.post("/resumes/<int:rid>/template")
def resume_template(rid):
    t = request.form.get("template")
    if t in TEMPLATES:
        db().execute("UPDATE resumes SET template=? WHERE id=?", (t, rid))
        db().commit()
    return redirect(url_for("resume_view", rid=rid))


@app.post("/resumes/<int:rid>/delete")
def resume_delete(rid):
    db().execute("DELETE FROM resumes WHERE id=?", (rid,))
    db().commit()
    return redirect(url_for("resumes"))


if __name__ == "__main__":
    app.run(debug=True)
