from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import date

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    
    c.execute("""CREATE TABLE IF NOT EXISTS seats
                 (seat_no INTEGER, name TEXT, entry_date TEXT)""")
                 
    c.execute("""CREATE TABLE IF NOT EXISTS team
                 (name TEXT, entry_date TEXT)""")
    
    conn.commit()
    conn.close()

@app.route("/")
def home():
    today = str(date.today())
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    
    c.execute("SELECT seat_no, name FROM seats WHERE entry_date=?", (today,))
    seats = c.fetchall()
    
    c.execute("SELECT name FROM team WHERE entry_date=?", (today,))
    team = c.fetchall()
    
    conn.close()
    
    seat_dict = {seat[0]: seat[1] for seat in seats}
    
    return render_template("index.html", seats=seat_dict, team=team, today=today)

@app.route("/add_seat", methods=["POST"])
def add_seat():
    seat_no = request.form["seat_no"]
    name = request.form["name"]
    today = str(date.today())
    
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    
    c.execute("INSERT INTO seats VALUES (?, ?, ?)", (seat_no, name, today))
    
    conn.commit()
    conn.close()
    
    return redirect("/")

@app.route("/add_team", methods=["POST"])
def add_team():
    name = request.form["name"]
    today = str(date.today())
    
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("INSERT INTO team VALUES (?, ?)", (name, today))
    
    conn.commit()
    conn.close()
    
    return redirect("/")

@app.route("/reset")
def reset():
    today = str(date.today())
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    
    c.execute("DELETE FROM seats WHERE entry_date=?", (today,))
    c.execute("DELETE FROM team WHERE entry_date=?", (today,))
    
    conn.commit()
    conn.close()
    
    return redirect("/")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)