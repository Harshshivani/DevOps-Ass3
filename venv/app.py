from flask import Flask, jsonify, render_template, request, redirect
import json
from pymongo import MongoClient

app = Flask(__name__)

# -------------------------
# MongoDB Atlas Connection
# -------------------------
MONGO_URI = "mongodb+srv://harshmishra37992_db_user:YtVX9SsNjnAn1uGm@harshdb.k1p6ncj.mongodb.net/?retryWrites=true&w=majority&appName=HarshDB"
client = MongoClient(MONGO_URI)
db = client["testdb"]
collection = db["formData"]

# -------------------------
# API Route to return JSON data from a file
# -------------------------
@app.route('/api')
def get_data():
    with open('data.json', 'r') as f:
        data = json.load(f)
    return jsonify(data)

# -------------------------
# Route to render the form
# -------------------------
@app.route('/')
def index():
    return render_template('index.html')

# -------------------------
# Handle form submission
# -------------------------
@app.route('/submit', methods=['POST'])
def submit():
    try:
        user_data = {
            "name": request.form.get("name"),
            "email": request.form.get("email"),
            "message": request.form.get("message")
        }

        # Insert into MongoDB
        collection.insert_one(user_data)

        # Redirect to success page
        return redirect('/success')

    except Exception as e:
        # Show error on the same page
        return render_template('index.html', error=str(e))

# -------------------------
# Success Page
# -------------------------
@app.route('/success')
def success():
    return render_template('Success.html')

# -------------------------
if __name__ == '__main__':
    app.run(debug=True)
