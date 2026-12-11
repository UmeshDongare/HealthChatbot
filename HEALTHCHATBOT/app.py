from flask import Flask, render_template, request, jsonify, send_file
import pandas as pd
import os
import re
import random
from datetime import datetime
from difflib import get_close_matches

app = Flask(__name__)

@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

DATA_FILE = "disease_symptom_dataset.csv"
if not os.path.exists(DATA_FILE):
    raise FileNotFoundError(f"{DATA_FILE} not found! Make sure it exists in the project folder.")

dataset = pd.read_csv(DATA_FILE)
symptom_cols = [col for col in dataset.columns if col.lower() != 'disease']

all_symptoms = set(symptom_cols)
for symptom in symptom_cols:
    all_symptoms.add(symptom.replace('_', ' '))

def normalize_symptom(symptom_name):
    return symptom_name.replace(' ', '_').lower()

def extract_symptoms(text):
    text_lower = text.lower()
    found_symptoms = []

    for symptom in symptom_cols:
        symptom_lower = symptom.lower()
        symptom_spaces = symptom_lower.replace('_', ' ')

        if re.search(r'\b' + re.escape(symptom_spaces) + r'\b', text_lower):
            found_symptoms.append(symptom)
            continue

        if '_' in symptom_lower:
            words = symptom_lower.split('_')
            if len(words) == 2:
                pattern = r'\b' + re.escape(words[0]) + r'\b.*?\b' + re.escape(words[1]) + r'\b'
                if re.search(pattern, text_lower, re.IGNORECASE):
                    found_symptoms.append(symptom)
            else:
                if re.search(r'\b' + re.escape(symptom_lower) + r'\b', text_lower):
                    found_symptoms.append(symptom)
        else:
            if re.search(r'\b' + re.escape(symptom_lower) + r'\b', text_lower):
                found_symptoms.append(symptom)

    return list(set(found_symptoms))

def match_symptom(input_symptom):
    input_lower = input_symptom.lower().strip()
    normalized_input = normalize_symptom(input_lower)
    for symptom in symptom_cols:
        if symptom.lower() == normalized_input or symptom.lower().replace('_', ' ') == input_lower:
            return symptom

    match = get_close_matches(input_lower, list(all_symptoms), n=1, cutoff=0.5)
    if match:
        matched = match[0]
        if matched in symptom_cols:
            return matched
        return normalize_symptom(matched)
    return None

def predict_disease(symptoms_input):
    recognized = []
    unrecognized = []

    extracted = extract_symptoms(symptoms_input)
    recognized.extend(extracted)

    symptoms_list = [s.strip() for s in symptoms_input.split(",") if s.strip()]
    for symptom in symptoms_list:
        if symptom.lower().replace(' ', '_') in [s.lower() for s in recognized]:
            continue
        matched = match_symptom(symptom)
        if matched and matched not in recognized:
            recognized.append(matched)
        elif not matched:
            unrecognized.append(symptom)

    recognized = list(dict.fromkeys(recognized))
    if not recognized:
        return None, unrecognized, []

    temp_df = dataset.copy()
    temp_df['match_count'] = temp_df[recognized].sum(axis=1)

    max_count = temp_df['match_count'].max()
    if max_count == 0:
        return "Unknown / No matching symptoms found", unrecognized, recognized

    best_matches = temp_df[temp_df['match_count'] == max_count]
    disease = best_matches['disease'].mode().iloc[0]

    return disease, unrecognized, recognized

def handle_conversation(message, name=""):
    message_lower = message.lower().strip()
    greetings = ['hello', 'hi', 'hey', 'good morning', 'good afternoon', 'good evening', 'greetings', 'what\'s up', 'sup', 'howdy']
    if any(msg in message_lower for msg in greetings):
        return f"Hello {name}! How can I assist you today?" if name else "Hello! How can I help you today?"

    thanks = ['thank you', 'thanks', 'thank', 'appreciate', 'grateful', 'ty', 'thx']
    if any(msg in message_lower for msg in thanks):
        responses = [
            "You're very welcome! Is there anything else you'd like to know?",
            "You're welcome! Feel free to ask if you have other health questions."
        ]
        return random.choice(responses)

    how_are_you = ['how are you', 'how are things', 'how\'s it going', 'how do you do']
    if any(msg in message_lower for msg in how_are_you):
        return "I'm doing well! Ready to help you with any health questions."

    goodbyes = ['bye', 'goodbye', 'see you', 'farewell', 'later', 'cya', 'good night']
    if any(msg in message_lower for msg in goodbyes):
        return f"Goodbye {name}! Take care!" if name else "Goodbye! Take care!"

    help_words = ['help', 'what can you do', 'what do you do', 'how does this work']
    if any(msg in message_lower for msg in help_words):
        available_symptoms = ", ".join([s.replace('_', ' ') for s in sorted(symptom_cols)])
        return f"I'm a Health AI Assistant that predicts diseases from symptoms. You can write symptoms naturally or as a list. Available symptoms: {available_symptoms}"

    polite = ['please', 'could you', 'would you', 'can you help']
    if any(msg in message_lower for msg in polite) and len(message_lower.split()) < 5:
        return "Of course! Please tell me your symptoms."

    return None

def save_report(name, age, gender, symptoms, disease):
    df = pd.DataFrame([{
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Name": name,
        "Age": age,
        "Gender": gender,
        "Symptoms": symptoms,
        "Predicted Disease": disease
    }])
    header = not os.path.exists("reports.csv")
    df.to_csv("reports.csv", mode="a", index=False, header=header)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"response": "Invalid request. Please provide your information."}), 400
        
        name = data.get("name", "").strip()
        age = data.get("age", "").strip()
        gender = data.get("gender", "").strip()
        symptoms_input = data.get("message", "").strip()

        if not symptoms_input:
            return jsonify({"response": "Please provide your symptoms!"})

        conversation_response = handle_conversation(symptoms_input, name)
        if conversation_response:
            return jsonify({"response": conversation_response})

        disease, unrecognized, recognized = predict_disease(symptoms_input)

        if disease is None:
            available_symptoms = ", ".join([s.replace('_', ' ') for s in sorted(symptom_cols)])
            response_text = f"I couldn't recognize any symptoms. Try: {available_symptoms}."
            return jsonify({"response": response_text})

        recognized_display = [s.replace('_', ' ') for s in recognized]

        try:
            save_report(name, age, gender, ", ".join(recognized_display), disease)
        except Exception as e:
            print(f"Error saving report: {e}")

        response_text = f"Hi {name}, based on the symptoms ({', '.join(recognized_display)}), you may have: **{disease}**. "
        response_text += "This is AI-based, not a substitute for professional advice. Please consult a healthcare professional. "
        if unrecognized:
            response_text += f"\nNote: Unrecognized symptoms: {', '.join(unrecognized)}."

        return jsonify({"response": response_text})
    
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"response": f"Error: {str(e)}"}), 500

@app.route("/download_report")
def download_report():
    if os.path.exists("reports.csv"):
        return send_file("reports.csv", as_attachment=True)
    return "No report available yet."

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    is_cloud = "PORT" in os.environ and os.environ.get("PORT") != "5000"
    host = "0.0.0.0" if is_cloud else "127.0.0.1"
    debug = os.environ.get("FLASK_DEBUG", "False").lower() == "true" and not is_cloud

    print(f"\n{'='*50}")
    print(f" Starting Flask server...")
    if is_cloud:
        print(f"️ Cloud deployment mode on port {port}")
    else:
        print(f"Local development mode at http://127.0.0.1:{port}")
    print(f"{'='*50}\n")
    app.run(debug=debug, host=host, port=port)
