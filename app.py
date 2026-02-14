from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os

app = Flask(__name__)
CORS(app)  # Frontend ကေနခေါ်သုံးလို့ရအောင်

# SocialBoostMM API Configuration
SOCIALBOOST_API_URL = "https://socialboostmm.com/api/v2"
API_KEY = "4b61223059a290ac056214a7f4de15ed"  # ဒီမှာထည့်ပါ

@app.route('/')
def home():
    return jsonify({
        "message": "SocialBoostMM Backend API",
        "status": "running",
        "endpoints": [
            "/api/services",
            "/api/balance",
            "/api/add-order",
            "/api/status/<order_id>",
            "/api/refill",
            "/api/cancel"
        ]
    })

@app.route('/api/services', methods=['GET'])
def get_services():
    try:
        response = requests.post(SOCIALBOOST_API_URL, json={
            "key": API_KEY,
            "action": "services"
        })
        return jsonify(response.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/balance', methods=['GET'])
def get_balance():
    try:
        response = requests.post(SOCIALBOOST_API_URL, json={
            "key": API_KEY,
            "action": "balance"
        })
        return jsonify(response.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/add-order', methods=['POST'])
def add_order():
    data = request.json
    try:
        response = requests.post(SOCIALBOOST_API_URL, json={
            "key": API_KEY,
            "action": "add",
            "service": data.get('service'),
            "link": data.get('link'),
            "quantity": data.get('quantity')
        })
        return jsonify(response.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/status/<order_id>', methods=['GET'])
def get_status(order_id):
    try:
        response = requests.post(SOCIALBOOST_API_URL, json={
            "key": API_KEY,
            "action": "status",
            "order": order_id
        })
        return jsonify(response.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/refill', methods=['POST'])
def create_refill():
    data = request.json
    try:
        response = requests.post(SOCIALBOOST_API_URL, json={
            "key": API_KEY,
            "action": "refill",
            "order": data.get('order')
        })
        return jsonify(response.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/cancel', methods=['POST'])
def cancel_order():
    data = request.json
    try:
        response = requests.post(SOCIALBOOST_API_URL, json={
            "key": API_KEY,
            "action": "cancel",
            "orders": data.get('orders')
        })
        return jsonify(response.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))