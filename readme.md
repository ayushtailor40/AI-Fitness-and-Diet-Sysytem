friendly

🧠 AI Fitness and Diet System

An intelligent web-based system that predicts a personalized diet plan and fitness recommendations based on age, weight, gender, and activity level. Built using Python, Flask, HTML, CSS, Machine Learning, and contains proper project structure for deployment.

🚀 Features

✅ Predicts personalized daily calorie intake
✅ Generates a customized diet plan for the user
✅ Uses Machine Learning model trained on fitness dataset
✅ Collects user inputs (age, weight, gender, activity level)
✅ Clean user interface with HTML + CSS
✅ Tracks user progress (optional CSV storage)
✅ Fully runnable on VS Code
✅ Easy-to-extend architecture

🏗️ Project Architecture
AI-Fitness-Diet-System/
│── app.py
│── model.pkl
│── le_gender.pkl
│── le_activity.pkl
│── progress.csv
│── static/
│   └── style.css
│── templates/
│   ├── index.html
│   └── result.html
│── README.md
└── requirements.txt

🛠️ Technologies Used

Python 3.x

Flask (Web Framework)

HTML5 / CSS3

Machine Learning (Pickle Model)

NumPy, Pandas

Bootstrap / CSS Framework (optional)

⚙️ Installation & Setup
✅ 1. Clone the Repository
git clone https://github.com/your-username/AI-Fitness-Diet-System.git
cd AI-Fitness-Diet-System

✅ 2. Create Virtual Environment
python -m venv venv

✅ 3. Activate Virtual Environment

Windows:

venv\Scripts\activate


If you get “script execution disabled” error:

Set-ExecutionPolicy Unrestricted -Scope Process

✅ 4. Install Dependencies
pip install -r requirements.txt

▶️ Run the Application
python app.py


Now open your browser:
👉 http://127.0.0.1:5000

🏋️ Input Fields

Users must provide:

Field	Description
Age	User's age
Weight	Current body weight
Gender	Male / Female
Activity Level	Sedentary, Moderate, Active
📊 Output Generated

The system predicts:

✅ 1. Recommended daily calorie intake
✅ 2. Suggested diet plan
✅ 3. Fitness suggestions (basic workouts)
✅ 4. Optional progress tracking saved in CSV
📁 Example Code Snippets
✅ app.py
from flask import Flask, render_template, request
import pickle
import numpy as np
import pandas as pd

app = Flask(__name__)

model = pickle.load(open('model.pkl', 'rb'))
le_gender = pickle.load(open('le_gender.pkl', 'rb'))
le_activity = pickle.load(open('le_activity.pkl', 'rb'))

PROGRESS_FILE = 'progress.csv'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    age = int(request.form['age'])
    weight = float(request.form['weight'])
    gender = le_gender.transform([request.form['gender']])[0]
    activity = le_activity.transform([request.form['activity']])[0]

    features = np.array([[age, weight, gender, activity]])
    prediction = model.predict(features)[0]

    df = pd.DataFrame([[age, weight, request.form['gender'], request.form['activity'], prediction]])
    df.to_csv(PROGRESS_FILE, mode='a', header=False, index=False)

    return render_template('result.html', calories=prediction)

if __name__ == '__main__':
    app.run(debug=True)

🧪 Machine Learning Model

The model is trained to predict daily calories using:

Age

Weight

Gender (Label-Encoded)

Activity-Level (Label-Encoded)

After training, the model is saved as:

model.pkl  
le_gender.pkl  
le_activity.pkl

🎨 UI Preview

✅ Home Page (User Input Form)
✅ Results Page (Predicted Calories + Diet Plan)

📌 Future Enhancements

✅ Add BMI calculator
✅ Add weekly progress dashboard
✅ Add workout recommendation system
✅ Add user authentication
✅ Deploy on Render / Railway / Heroku

🤝 Contributing

Pull requests are welcome!
For major changes, please open an issue first to discuss what you would like to improve.

📄 License

This project is licensed under the MIT License.

⭐ Show Your Support

If you like this project, don’t forget to star ⭐ the repository!