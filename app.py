from flask import Flask, jsonify, request

app = Flask(__name__)

# 1. Simple text greeting
@app.route('/')
def home():
    return "Hello! Welcome to my simple Flask backend."

# 2. Dynamic greeting using a URL parameter
@app.route('/greet/<name>')
def greet_user(name):
    return f"Hello, {name.capitalize()}! Great to meet you."

# 3. JSON greeting using a query parameter (e.g., /api/greet?name=Alex)
@app.route('/api/greet')
def api_greet():
    # Get 'name' from the URL query string, defaulting to 'Guest'
    user_name = request.args.get('name', 'Guest')
    return jsonify({
        "greeting": f"Hello, {user_name}!",
        "status": "success"
    })

if __name__ == '__main__':
    # Runs the local development server
    app.run(debug=True, port=5000)