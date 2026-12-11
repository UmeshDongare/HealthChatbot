# Health AI Chatbot - Project Overview

## 📋 Project Description

A **web-based AI health assistant** that helps users predict potential diseases based on their symptoms. The application uses a symptom-disease dataset to analyze user input and provides predictions through an interactive chat interface.

## 🎯 Key Features

### 1. **Intelligent Symptom Recognition**
- Natural language processing - understands conversational input
- Handles both natural language and comma-separated symptom lists
- Example inputs:
  - "I have fever and headache"
  - "fever, headache, cough"
  - "I'm experiencing joint pain and muscle pain"

### 2. **Conversational AI Interface**
- ChatGPT-like conversation capabilities
- Responds to greetings, thank you messages, and casual conversation
- Personalized responses using user's name
- Help and guidance features

### 3. **Disease Prediction**
- Analyzes symptoms against a medical dataset
- Predicts most likely disease based on symptom patterns
- Handles multiple symptoms simultaneously
- Fuzzy matching for symptom recognition (handles spelling variations)

### 4. **User Management**
- Collects patient information (name, age, gender)
- Saves consultation reports to CSV
- Downloadable reports feature

### 5. **Modern Web Interface**
- Clean, user-friendly chat interface
- Real-time typing indicators
- Responsive design (works on mobile and desktop)
- Smooth animations and transitions

## 🛠️ Technology Stack

### Backend
- **Flask** (v3.0+) - Python web framework
- **Pandas** (v2.0+) - Data processing and analysis
- **Gunicorn** - Production WSGI server

### Frontend
- **HTML5/CSS3** - Structure and styling
- **JavaScript/jQuery** - Interactive functionality
- **AJAX** - Asynchronous server communication

### Data
- **CSV Dataset** - Symptom-disease mapping data
- Stores consultation history in CSV format

## 📁 Project Structure

```
health_chatbot/
├── app.py                          # Main Flask application
├── disease_symptom_dataset.csv     # Medical symptom-disease dataset
├── requirements.txt                 # Python dependencies
├── Procfile                        # Deployment config (Heroku/Render)
├── render.yaml                      # Render.com deployment config
├── .gitignore                      # Git ignore rules
├── templates/
│   └── index.html                  # Frontend HTML/CSS/JavaScript
├── reports.csv                      # Generated consultation reports
└── reports/                         # Individual report files
```

## 🔧 Core Functionality

### 1. **Symptom Extraction** (`extract_symptoms()`)
- Parses natural language to identify symptoms
- Uses regex pattern matching
- Handles variations (underscores vs spaces)
- Example: "joint pain" → recognizes `joint_pain`

### 2. **Fuzzy Matching** (`match_symptom()`)
- Uses `difflib.get_close_matches()` for approximate matching
- Threshold: 50% similarity
- Handles typos and variations

### 3. **Disease Prediction** (`predict_disease()`)
- Filters dataset by recognized symptoms
- Finds rows where symptoms match (value = 1)
- Returns most common disease (mode)
- Handles edge cases (no matches, multiple matches)

### 4. **Conversational AI** (`handle_conversation()`)
- Detects greetings, thanks, goodbyes, help requests
- Provides contextual responses
- Randomizes thank you messages for variety

### 5. **Report Generation** (`save_report()`)
- Saves each consultation with timestamp
- Stores: name, age, gender, symptoms, predicted disease
- Appends to CSV file for history tracking

## 🌐 API Endpoints

### `GET /`
- Serves the main chat interface (index.html)

### `POST /predict`
- Receives: `name`, `age`, `gender`, `message` (symptoms)
- Processes symptoms and predicts disease
- Returns: JSON with prediction and recognized symptoms

### `GET /download_report`
- Downloads the complete consultation history CSV

## 💡 How It Works

1. **User Input**
   - User fills in personal info (name, age, gender)
   - User describes symptoms in natural language or list format

2. **Processing**
   - System extracts symptoms from input using NLP
   - Matches symptoms to dataset using fuzzy matching
   - Filters dataset to find matching disease patterns

3. **Prediction**
   - Identifies most common disease for matched symptoms
   - Handles unrecognized symptoms gracefully

4. **Response**
   - Provides disease prediction
   - Includes medical disclaimer
   - Saves report to database

5. **History**
   - All consultations saved to `reports.csv`
   - Downloadable for user records

## 📊 Dataset Information

- **Format**: CSV with binary symptom indicators (0/1)
- **Columns**: 
  - Symptom columns: `fever`, `headache`, `nausea`, `vomiting`, `fatigue`, `joint_pain`, `cough`, `chills`, `sore_throat`, `rash`, `diarrhea`, `loss_of_appetite`, `muscle_pain`
  - Disease column: `disease`
- **Supported Diseases**: Dengue, Typhoid, Flu, COVID-19, Food Poisoning

## 🚀 Deployment Options

### Local Development
```bash
python app.py
# Runs on http://localhost:5000
```

### Cloud Deployment
- **Render.com** (Recommended - Free tier available)
- **Railway.app** (Free tier)
- **PythonAnywhere** (Free beginner tier)
- **Heroku** (Paid, but has free alternatives)
- **ngrok** (Temporary tunnel for testing)

See `DEPLOY.md` for detailed deployment instructions.

## 📝 Features in Detail

### Natural Language Processing
- Understands natural language: "I have a fever"
- Handles lists: "fever, headache"
- Extracts symptoms from sentences

### Error Handling
- Comprehensive error handling with user-friendly messages
- Handles missing symptoms gracefully
- Provides suggestions when symptoms aren't recognized

### User Experience
- Real-time typing indicators
- Smooth message animations
- Responsive design
- Accessibility considerations

## ⚠️ Important Notes

1. **Medical Disclaimer**: This is an AI-based prediction tool and NOT a substitute for professional medical advice. Users are advised to consult healthcare professionals.

2. **Data Privacy**: Reports are stored locally/in cloud - ensure compliance with healthcare data regulations if deploying publicly.

3. **Dataset Limitations**: The accuracy depends on the quality and completeness of the symptom-disease dataset.

## 🔮 Future Enhancement Possibilities

- Integration with medical APIs
- Multi-language support
- Symptom severity analysis
- Treatment recommendations
- User authentication
- Database integration (instead of CSV)
- Machine learning model integration
- Admin dashboard for managing dataset

## 📄 License

This is a personal/educational project. Ensure proper licensing for commercial use.

## 🤝 Contributing

This is a standalone project, but suggestions and improvements are welcome!

---

**Built with ❤️ using Flask, Pandas, and modern web technologies**

