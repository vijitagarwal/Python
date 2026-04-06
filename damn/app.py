from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():
    return "Server is running"

@app.route('/health')
def health():
    return jsonify(status= "ok", version= "1.0")

@app.route('/echo', methods=['POST'])
def handle_post():
    # Extracts the JSON body as a Python dictionary
    data = request.get_json()
    
    if data is None:
        return jsonify({"error": "No JSON data provided"}), 400
        
    message = data.get('message')
    return jsonify({"you_sent": message}), 200


if __name__ == '__main__':
    app.run(debug=True)     