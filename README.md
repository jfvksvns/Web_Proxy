🧠 Web Proxy Server
Overview

The Web Proxy Server is a lightweight Python application designed to forward and manage HTTP requests between clients and web servers. It acts as an intermediary — helping to filter, cache, log, and monitor traffic. This tool can be used for testing, educational purposes, or lightweight proxy management in controlled environments.

🚀 Features

HTTP request forwarding and response relaying

Basic caching mechanism for improved performance

Request and response logging

URL filtering and access control

Support for multiple clients

Simple and extensible Python codebase

🛠️ Installation
Prerequisites

Python 3.8+

pip package manager

Clone or Download
git clone https://github.com/your-username/web-proxy-server.git
cd web-proxy-server

Install Dependencies

If a requirements.txt file exists:

pip install -r requirements.txt


If not, you can manually install common dependencies (adjust as needed):

pip install requests flask

⚙️ Usage
Start the Proxy Server

Run the main script:

python app.py


By default, the proxy may listen on port 8080 or the one defined in app.py.
You can modify this in the script if needed:

HOST = '127.0.0.1'
PORT = 8080


Then access the proxy in your browser or HTTP client using:

http://localhost:8080

🧩 Configuration

You can modify proxy behavior by editing app.py:

Change the port or host address

Add domain filtering rules

Enable/disable caching or logging

Integrate custom authentication mechanisms

🧪 Example
# Run the proxy
python app.py

# Use curl to test
curl -x http://127.0.0.1:8080 https://www.example.com


You’ll see logs of each request handled by the proxy.

🧾 License

This project is licensed under the MIT License — feel free to modify and distribute as needed.

👨‍💻 Author

Developed by M H PRASHANTH
If you use this project, please consider giving credit or linking back to this repository.
