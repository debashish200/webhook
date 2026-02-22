from flask import Flask, request, jsonify, render_template
from pymongo import MongoClient
from datetime import datetime

app = Flask(__name__)

client = MongoClient("mongodb://localhost:27017/")
db = client["github_events"]
collection = db["events"]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    event = request.headers.get("X-GitHub-Event")

    if event == "push":
        author = data["pusher"]["name"]
        to_branch = data["ref"].split("/")[-1]

        record = {
            "author": author,
            "action": "push",
            "from_branch": None,
            "to_branch": to_branch,
            "timestamp": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
        }

    elif event == "pull_request":
        author = data["pull_request"]["user"]["login"]
        from_branch = data["pull_request"]["head"]["ref"]
        to_branch = data["pull_request"]["base"]["ref"]

        action_name = "merge" if data["action"] == "closed" and data["pull_request"]["merged"] else "pull_request"

        record = {
            "author": author,
            "action": action_name,
            "from_branch": from_branch,
            "to_branch": to_branch,
            "timestamp": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
        }

    else:
        return jsonify({"msg": "ignored"}), 200

    collection.insert_one(record)
    return jsonify({"status": "saved"}), 200


@app.route("/events")
def events():
    data = list(collection.find({}, {"_id": 0}).sort("timestamp", -1).limit(10))
    return jsonify(data)

app.run(debug=True)