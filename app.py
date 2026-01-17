from flask import Flask, jsonify, render_template, request, redirect, url_for, session
import pickle
import pandas as pd
from digital_twin import DigitalTwin
from attack_simulator import generate_traffic

app = Flask(__name__)
app.secret_key = "digital_twin_secret"

model = pickle.load(open("model/ids_model.pkl", "rb"))
twin = DigitalTwin()

normal_count = 0
attack_count = 0
dos_count = 0
scan_count = 0
attack_log = []

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form["username"] == "admin" and request.form["password"] == "admin":
            session["user"] = "admin"
            return redirect(url_for("home"))
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

@app.route("/")
def home():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("index.html")

@app.route("/simulate")
def simulate():
    return process_traffic(None)

@app.route("/simulate/<atype>")
def simulate_manual(atype):
    return process_traffic(atype)

def process_traffic(atype):
    global normal_count, attack_count, dos_count, scan_count, attack_log

    traffic = generate_traffic(atype)
    twin.update_state(traffic)

    features = pd.DataFrame([{
        "packet_size": traffic["packet_size"],
        "packet_rate": traffic["packet_rate"],
        "protocol": traffic["protocol"],
        "duration": traffic["duration"]
    }])

    ml_prediction = model.predict(features)[0]
    confidence = max(model.predict_proba(features)[0]) * 100

    if traffic["attack_type"] == "DoS":
        attack_label = "DoS"
    elif traffic["attack_type"] == "Port Scan":
        attack_label = "Port Scan"
    else:
        attack_label = "Normal"

    if attack_label == "Normal":
        normal_count += 1
    else:
        attack_count += 1

    if attack_label == "DoS":
        dos_count += 1
    elif attack_label == "Port Scan":
        scan_count += 1

    network_health = max(0, 100 - attack_count * 10)

    action = None
    if attack_label != "Normal":
        action = "Blocked suspicious IP (simulated)"

    attack_log.append({
        "type": attack_label,
        "confidence": round(confidence, 2)
    })
    attack_log = attack_log[-10:]

    return jsonify({
        "traffic": traffic,
        "attack_type": attack_label,
        "confidence": round(confidence, 2),
        "alert": action,
        "normal": normal_count,
        "attack": attack_count,
        "dos": dos_count,
        "scan": scan_count,
        "network_health": network_health,
        "log": attack_log
    })

if __name__ == "__main__":
    app.run(debug=True)
