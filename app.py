from flask import Flask, render_template, request, jsonify
import socket

app = Flask(__name__)

def scan_ports(target, start_port=1, end_port=1024):
    try:
        target_ip = socket.gethostbyname(target)
        open_ports = []
        for port in range(start_port, end_port + 1):
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            result = s.connect_ex((target_ip, port))
            if result == 0:
                open_ports.append(port)
            s.close()
        return {"success": True, "open_ports": open_ports, "ip": target_ip}
    except socket.gaierror:
        return {"success": False, "error": "Hostname could not be resolved"}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        target = request.form.get("target")
        start_port = int(request.form.get("start_port", 1))
        end_port = int(request.form.get("end_port", 1024))
        result = scan_ports(target, start_port, end_port)
        return render_template("index.html", result=result)
    return render_template("index.html", result=None)

@app.route("/api/scan", methods=["POST"])
def api_scan():
    data = request.get_json()
    target = data.get("target")
    start_port = int(data.get("start_port", 1))
    end_port = int(data.get("end_port", 1024))
    result = scan_ports(target, start_port, end_port)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
