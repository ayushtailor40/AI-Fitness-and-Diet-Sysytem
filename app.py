from flask import Flask, render_template, request #web framework
import pickle  #save and load
import numpy as np
import os #checking file exist or not
import csv # for read and write
from datetime import datetime

app = Flask(__name__)

# Load AI model and encoders
model = pickle.load(open('model.pkl', 'rb')) #'rb'read in binary
le_gender = pickle.load(open('le_gender.pkl', 'rb'))
le_activity = pickle.load(open('le_activity.pkl', 'rb'))

PROGRESS_FILE = 'progress.csv'

# Sample diet info
diet_info = {
    "High Protein": {
        "Calories": 2200, "Protein": "150g", "Carbs": "180g", "Fat": "60g",
        "Meals": ["Oats + Eggs", "Chicken Salad", "Protein Shake + Almonds", "Grilled Fish + Veggies"]
    },
    "Balanced": {
        "Calories": 2000, "Protein": "100g", "Carbs": "250g", "Fat": "60g",
        "Meals": ["Oats + Milk", "Vegetable Salad + Rice", "Fruits", "Dal + Roti + Veggies"]
    },
    "Low Calorie": {
        "Calories": 1500, "Protein": "70g", "Carbs": "180g", "Fat": "40g",
        "Meals": ["Smoothie", "Salad", "Grilled Veggies", "Soup"]
    },
    "Low Carb": {
        "Calories": 1800, "Protein": "120g", "Carbs": "100g", "Fat": "70g",
        "Meals": ["Eggs + Avocado", "Chicken Salad", "Steamed Fish + Veggies", "Nuts"]
    }
}

@app.route('/')
def home():
    progress_data = []
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                row['Weight'] = float(row['Weight'])
                row['BMI'] = float(row['BMI'])
                progress_data.append(row)
    return render_template('index.html', progress_data=progress_data)

@app.route('/predict', methods=['POST'])
def predict():
    age = int(request.form['age'])
    weight = float(request.form['weight'])
    height = float(request.form['height'])
    gender = request.form['gender']
    activity = request.form['activity']

    # Encode categorical
    gender_encoded = le_gender.transform([gender])[0]
    activity_encoded = le_activity.transform([activity])[0]

    # Predict diet
    prediction = model.predict(np.array([[age, weight, height, gender_encoded, activity_encoded]]))
    diet = prediction[0]

    # Calculate BMI
    bmi = round(weight / ((height/100)**2), 1)
    if bmi < 18.5:
        bmi_category = "Underweight"
    elif 18.5 <= bmi < 24.9:
        bmi_category = "Normal"
    elif 25 <= bmi < 29.9:
        bmi_category = "Overweight"
    else:
        bmi_category = "Obese"

    # Get diet details
    diet_details = diet_info.get(diet, {})

    # Save progress
    if not os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Date','Age','Weight','Height','BMI','Diet'])
    with open(PROGRESS_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now().strftime('%Y-%m-%d'), age, weight, height, bmi, diet])

    # Load progress for charts
    progress_data = []
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                row['Weight'] = float(row['Weight'])
                row['BMI'] = float(row['BMI'])
                progress_data.append(row)

    return render_template('index.html', diet=diet, bmi=bmi, bmi_category=bmi_category, diet_details=diet_details, progress_data=progress_data)

if __name__ == "__main__":
    app.run(debug=True)
