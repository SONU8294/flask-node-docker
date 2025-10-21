from flask import Flask, request, jsonify
from pymongo import MongoClient
import uuid

app = Flask(__name__)

# MongoDB connection
client = MongoClient("mongodb+srv://sonupd8294_db_user:Y6eT3NsBBFwZTGyJ@cluster0.kx2umfo.mongodb.net/")
db = client.todo_db
collection = db.items

@app.route('/')
def home():
    return jsonify({"message": "Flask backend is running!"})

@app.route('/submittodoitem', methods=['POST'])
def submit_todo():
    data = request.get_json()
    item_id = data.get('itemID')
    item_name = data.get('itemName')
    item_desc = data.get('itemDescription')

    collection.insert_one({
        "_id": str(uuid.uuid4()),
        "itemID": item_id,
        "itemName": item_name,
        "itemDescription": item_desc
    })
    return jsonify({"message": "Item added successfully!"})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
