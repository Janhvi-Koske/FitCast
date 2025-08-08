from flask import Flask, request, jsonify, render_template
from tensorflow.keras.models import load_model
import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allow cross-origin requests

# Load the model
model = load_model('fitcast_model.h5')

# Prepare the scaler based on training data
df = pd.read_csv(r'C:\Users\hp\Desktop\Projects\Fitcast\weatherHistory.csv')
df['Formatted Date'] = pd.to_datetime(df['Formatted Date'])
df.set_index('Formatted Date', inplace=True)
features = ['Temperature (C)']
data = df[features].fillna(method='ffill')
scaler = MinMaxScaler()
scaler.fit(data)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        temp = float(request.form['temperature'])
        input_data = np.array([[temp]])
        input_data = scaler.transform(input_data)
        input_data = input_data.reshape((1, 1, 1))  # 1 sample, 1 timestep, 1 feature

        prediction = model.predict(input_data)
        prediction = scaler.inverse_transform(
            np.concatenate((prediction, np.zeros((prediction.shape[0], 1))), axis=1)
        )[:, 0]

        return jsonify({'prediction': round(float(prediction[0]), 2)})
    except Exception as e:
        print("Prediction error:", e)
        return jsonify({'error': 'Prediction failed'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
