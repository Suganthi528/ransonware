from flask import Flask, request
import datetime

app = Flask(__name__)

@app.route("/alert", methods=["POST"])
def alert():
    try:
        data = request.json
        print(f"Received data: {data}")
        msg = f"\n🚨 RANSOMWARE ALERT!\nTime: {datetime.datetime.now()}\nMachine: {data['machine']}\nIP: {data['ip']}\n"
        
        print(msg)

        with open("alert_log.txt", "a") as f:
            f.write(msg)

        return {"status": "received"}
    except Exception as e:
        print(f"Error: {e}")
        return {"error": str(e)}, 500

app.run(host="0.0.0.0", port=5000, debug=True)
