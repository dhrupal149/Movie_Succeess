from flask import Flask, jsonify, request
import pickle

app = Flask(__name__)
model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return "Movie Success Prediction API 🎬"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    
    features = [[
        data['budget'],
        data['duration'],
        data['genre'],
        data['star_power'],
        data['marketing']
    ]]
    
    prediction = model.predict(features)[0]
    
    return jsonify({'prediction': int(prediction)})

import os
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 3000))
    app.run(host='0.0.0.0', port=port, debug=True)