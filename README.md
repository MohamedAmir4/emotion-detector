# oaqp-ai-emotion-detector
## AI-Based Emotion Detection Web Application

This project is a final project submission for the IBM AI Engineering course. It implements a web-based emotion detection application using the **Watson NLP** library and **Flask**.

### Project Structure

```
final_project/
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py
├── templates/
│   └── index.html
├── server.py
├── test_emotion_detection.py
└── README.md
```

### Features
- Detects 5 emotions: **anger, disgust, fear, joy, sadness**
- Returns dominant emotion
- Error handling for blank or invalid input
- Flask web interface
- Unit tested with `unittest`
- Static code analysis with `pylint` (10/10 score)

### How to Run

```bash
python3 server.py
```

Then open `http://localhost:5000` in your browser.

### Run Tests

```bash
python3 -m pytest test_emotion_detection.py -v
```

### Technologies Used
- Python 3
- Flask
- Watson NLP (IBM Skills Network)
- Pylint
