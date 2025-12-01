from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# LED state (ON/OFF)
led_state = "OFF"

# ---------- WEBPAGE GUI ----------
html_page = """
<!DOCTYPE html>
<html>
<head>
    <title>LED Control</title>
    <style>
        body { text-align:center; font-family:Arial; margin-top:60px; }
        button { padding:20px; margin:20px; font-size:24px; width:150px; }
        .on  { background:#28a745; color:white; }
        .off { background:#dc3545; color:white; }
    </style>
</head>
<body>
    <h1>ESP8266 LED Controller</h1>
    <button class="on" onclick="fetch('/set?state=ON')">LED ON</button>
    <button class="off" onclick="fetch('/set?state=OFF')">LED OFF</button>

    <h2>Status: <span id="status">{{ state }}</span></h2>

    <script>
        setInterval(() => {
            fetch('/get').then(res => res.json()).then(data => {
                document.getElementById('status').innerText = data.state;
            });
        }, 1000);
    </script>
</body>
</html>
"""

# ---------- ROUTES ----------
@app.route("/")
def index():
    return render_template_string(html_page, state=led_state)

@app.route("/set")
def set_state():
    global led_state
    new_state = request.args.get("state")
    if new_state in ["ON", "OFF"]:
        led_state = new_state
    return jsonify({"status":"ok", "state":led_state})

@app.route("/get")
def get_state():
    return jsonify({"state": led_state})

# ---------- RUN SERVER ----------
app.run(host="192.168.137.1", port=5000, debug=True)
