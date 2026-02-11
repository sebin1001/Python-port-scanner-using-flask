# Python Port Scanner with Flask

A Flask-powered web application that performs TCP port scanning using Python socket programming. Features a modern dark UI with real-time progress tracking and service name detection.

## Features

### Core Functionality
- 🔍 TCP port scanning with customizable port ranges (1-65535)
- 🌐 Resolves domain names to IP addresses
- ⚡ Fast scanning with timeout handling
- 🎯 Service name detection for common ports (HTTP, HTTPS, SSH, FTP, MySQL, etc.)

### Web Interface
- 🎨 Modern dark gradient UI
- 📊 Real-time progress bar with percentage
- 🔄 Loading animation during scans
- 📱 Responsive design
- ⚠️ Error handling and validation

### API Endpoints
- `/` - Web interface
- `/api/scan` - JSON API for programmatic access

## Technologies

- **Backend**: Python 3, Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Networking**: Socket Programming

## Project Structure

```
├── app/
│   ├── __init__.py          # Flask app initialization
│   ├── routes.py            # Routes and scanning logic
│   └── templates/
│       └── index.html       # Web interface
├── run.py                   # Application entry point
├── scanner.py               # Original CLI scanner
└── README.md
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/sebin1001/Python-port-scanner-using-flask.git
cd Python-port-scanner-using-flask
```

2. Create a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
```

3. Install dependencies:
```bash
pip install flask
```

## Usage

### Web Application

1. Start the Flask server:
```bash
python run.py
```

2. Open your browser and navigate to:
```
http://127.0.0.1:5000
```

3. Enter a target IP or domain, select port range, and click "Start Scan"

### CLI Scanner (Original)

```bash
python scanner.py
```

## API Usage

Send a POST request to `/api/scan`:

```json
{
  "target": "scanme.nmap.org",
  "start_port": 1,
  "end_port": 1024
}
```

Response:
```json
{
  "success": true,
  "ip": "45.33.32.156",
  "total_scanned": 1024,
  "open_ports": [
    {"port": 22, "service": "SSH"},
    {"port": 80, "service": "HTTP"}
  ]
}
```

## Disclaimer

⚠️ **Important**: This tool is for educational purposes only. Only scan systems you own or have explicit permission to test. Unauthorized port scanning may be illegal in your jurisdiction.
