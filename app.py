from flask import Flask, render_template, jsonify
import psutil
from datetime import datetime

app = Flask(__name__)

LOG_FILE = "health_log.txt"

# Function to collect and log system stats
def get_system_stats():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    net = psutil.net_io_counters()

    stats = {
        "cpu": cpu,
        "memory": memory,
        "disk": disk,
        "bytes_sent": net.bytes_sent,
        "bytes_recv": net.bytes_recv,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    # Append to log file
    with open(LOG_FILE, "a") as log:
        log.write(f"{stats['timestamp']} | CPU: {cpu}% | Memory: {memory}% | Disk: {disk}% | "
                  f"Sent: {stats['bytes_sent']} | Recv: {stats['bytes_recv']}\n")

    return stats


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/stats")
def stats():
    return jsonify(get_system_stats())


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5001)
