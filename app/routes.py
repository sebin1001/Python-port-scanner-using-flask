from flask import render_template, request, jsonify
import socket
from app import app

# Common port to service name mapping
PORT_SERVICES = {
    20: "FTP Data", 21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
    53: "DNS", 80: "HTTP", 110: "POP3", 143: "IMAP", 443: "HTTPS",
    465: "SMTPS", 587: "SMTP", 993: "IMAPS", 995: "POP3S", 3306: "MySQL",
    3389: "RDP", 5432: "PostgreSQL", 5900: "VNC", 6379: "Redis", 8080: "HTTP Alt",
    8443: "HTTPS Alt", 27017: "MongoDB"
}

def scan_ports(target, start_port=1, end_port=1024, progress_callback=None):
    try:
        target_ip = socket.gethostbyname(target)
        open_ports = []
        total_ports = end_port - start_port + 1
        
        for i, port in enumerate(range(start_port, end_port + 1)):
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            result = s.connect_ex((target_ip, port))
            if result == 0:
                service = PORT_SERVICES.get(port, "Unknown")
                open_ports.append({"port": port, "service": service})
            s.close()
            
            if progress_callback:
                progress = int((i + 1) / total_ports * 100)
                progress_callback(progress)
        
        return {"success": True, "open_ports": open_ports, "ip": target_ip, "total_scanned": total_ports}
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
