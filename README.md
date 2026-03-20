# 🤖 AI Sentiment Analyzer (Bi-LSTM)

A modern, production-style **Sentiment Analysis Web Application** powered by **Deep Learning (Bidirectional LSTM)**.
This app analyzes user reviews in real-time and predicts whether the sentiment is **Positive or Negative**, along with a confidence score.

---

## 🚀 Features

* 🔍 Real-time sentiment prediction
* 🧠 Deep Learning model (Bi-LSTM)
* 📊 Confidence score visualization
* 🎨 Modern glassmorphism UI
* ⚡ Fast Flask backend
* 📱 Responsive and clean design

---

## 🧠 Model Overview

This project uses a **Bidirectional LSTM (Bi-LSTM)** network to understand contextual relationships in text.

### Architecture:

```
Embedding → Bi-LSTM → Bi-LSTM → Dense → Dropout → Output
```

* Captures both past and future context
* Handles sequential text efficiently
* Suitable for real-world NLP tasks

---

## 📊 Performance Comparison

| Model               | Accuracy |
| ------------------- | -------- |
| Logistic Regression | ~88%     |
| SVM                 | ~88%     |
| Random Forest       | ~83%     |
| Gradient Boosting   | ~79%     |
| **Bi-LSTM (DL)**    | ~85–87%  |

> ⚠️ Note: Deep learning models require larger datasets to outperform traditional ML models.

---

## 🎯 How It Works

### 🔹 Input

* User enters a review or text

### 🔹 Processing

* Tokenization using trained tokenizer
* Sequence padding
* Passed into Bi-LSTM model

### 🔹 Output

* Sentiment (Positive 😊 / Negative 😠)
* Confidence score
* Visual progress bar

---

## 🖥️ UI Preview

> Add screenshots here after uploading images

```
📸 Main Interface  
📸 Prediction Result  
```

---

## 🛠️ Tech Stack

| Category      | Technology         |
| ------------- | ------------------ |
| Backend       | Flask              |
| Deep Learning | TensorFlow / Keras |
| NLP           | Tokenization       |
| Frontend      | HTML, CSS          |
| Visualization | CSS Progress Bars  |

---

## 📂 Project Structure

```
sentiment-ai/
│
├── app.py
├── requirements.txt
│
├── ml_models/
│   ├── model.weights.h5   ❌ (not included)
│   └── tokenizer.pkl      ❌ (not included)
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
```

---

## 🎥 Live Demo

![Demo](./assets/i1.png)
![Demo](./assets/i2.png)
![Demo](./assets/i3.png)

## ⚠️ Important Note

Model files are not included due to GitHub size limitations.

To run this project locally, you need:

* `model.weights.h5`
* `tokenizer.pkl`

---

## ▶️ Run Locally

```bash
git clone https://github.com/your-username/ai-sentiment-analyzer-bilstm.git
cd ai-sentiment-analyzer-bilstm

pip install -r requirements.txt
python app.py
```

Open in browser:

```
http://127.0.0.1:5000
```

---

## 🔥 Key Learnings

* Handling TensorFlow/Keras version compatibility
* Deploying deep learning models in Flask
* Building real-world NLP applications
* Designing modern UI for AI products

---

## 🚀 Future Improvements

* 📊 Add sentiment visualization charts
* 🌐 Deploy on cloud (Render / AWS)
* 🧠 Use pretrained embeddings (GloVe / BERT)
* 🗂️ Add user history tracking

---

## 👨‍💻 Author

Tanish Agrawal

---

## ⭐ Support

If you like this project:

* ⭐ Star the repository
* 🍴 Fork it
* 📢 Share it

---

## 📜 License

This project is licensed under the MIT License.
