import pandas as pd   #data handling
from sklearn.model_selection import train_test_split #for training
from sklearn.preprocessing import LabelEncoder #convert text
from sklearn.tree import DecisionTreeClassifier #machine learning model
import pickle #save and load

# Load dataset
data = pd.read_csv('diet_data.csv')

# Encode categorical variables
le_gender = LabelEncoder()
le_activity = LabelEncoder()
data['Gender'] = le_gender.fit_transform(data['Gender'])
data['Activity_Level'] = le_activity.fit_transform(data['Activity_Level'])

# Features and target
X = data[['Age', 'Weight', 'Height', 'Gender', 'Activity_Level']]
y = data['Recommended_Diet']

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Save model and encoders
pickle.dump(model, open('model.pkl', 'wb'))
pickle.dump(le_gender, open('le_gender.pkl', 'wb'))
pickle.dump(le_activity, open('le_activity.pkl', 'wb'))

print("Model and encoders saved!")
