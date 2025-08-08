 🌦️ FitCast – AI-Powered Weather & Outfit Recommendation App

FitCast is a smart web app that uses Artificial Intelligence (AI) and Machine Learning (ML) to predict weather and suggest the best outfits based on forecasted temperature.

---

 🚀 Features

- 🔍 Real-time weather using OpenWeatherMap API
- 🤖 Temperature prediction using an LSTM-based ML model
- 👕 Outfit recommendations based on predicted weather (cold, mild, hot)
- 🧠 Built using AI concepts with practical ML implementation
- ✨ Clean and aesthetic UI with dynamic image carousel

---

🧠 How It Uses AI

FitCast uses Machine Learning, a subset of Artificial Intelligence, to learn patterns in historical weather data and predict future temperature.

| Component            | Technology                  |
|---------------------|-----------------------------|
| Data Source          | Historical weather dataset  |
| ML Model             | LSTM (Keras/TensorFlow)     |
| API Integration      | OpenWeatherMap              |
| Frontend             | HTML, CSS, JavaScript       |
| Backend              | Python (Flask)              |
| Deployment Ready     | Yes                         |

---

📦 Project Structure

```
Fitcast/
├── app.py                        # Flask backend + ML inference
├── fitcast_model.h5              # Trained ML model (LSTM)
├── weatherHistory.csv            # Dataset used for training
├── templates/
│   └── index.html                # Main frontend HTML file
└── static/
    └── outfits/                  # Outfit images (cold, mild, hot)
```

---

🖥️ How to Run

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the app**
   ```bash
   python app.py
   ```

3. **Visit in browser**
   ```
   http://127.0.0.1:5000/
   ```

---

## 📸 Screenshots

> UI showcases real-time weather, predicted temperature, and stylish outfit cards.
![Home Screen](screenshots/Final_output.png)

---

## 📚 Tech Stack

- **Frontend**: HTML5, CSS3, JavaScript
- **Backend**: Python + Flask
- **ML Framework**: TensorFlow / Keras
- **APIs**: OpenWeatherMap

---

## 🤝 Author

Made with ❤️ by Janhvi Koske

---

## 📜 License

This project is open-source and available under the [MIT License](LICENSE).