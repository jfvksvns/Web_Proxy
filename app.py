import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Function to fetch the URL via the proxy
def fetch_url(url):
    try:
        response = requests.get(url)
        return response
    except requests.exceptions.RequestException as e:
        return str(e)

# Home route to display the form
@app.route('/')
def index():
    return render_template('index.html')

# Proxy route that handles the user input URL and returns the response in JSON format
@app.route('/proxy', methods=['POST'])
def proxy():
    url = request.form.get('url')
    
    if not url:
        return jsonify({"error": "Missing 'url' parameter"}), 400
    
    # Fetch the URL through the proxy
    response = fetch_url(url)
    
    if isinstance(response, str):  # If there's an error, return it
        return jsonify({"error": response}), 500
    
    # Format the response in JSON
    response_json = {
        "url": url,
        "status_code": response.status_code,
        "headers": dict(response.headers),
        "content": response.text[:500]  # Show a snippet of the content for large responses
    }
    
    return jsonify(response_json)

if __name__ == '__main__':
    app.run(debug=True, port=5001)
