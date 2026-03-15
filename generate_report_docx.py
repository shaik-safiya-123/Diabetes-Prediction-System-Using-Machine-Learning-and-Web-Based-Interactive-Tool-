
try:
    from docx import Document
    from docx.shared import Pt
    from docx.enum.text import WD_ALIGN_PARAGRAPH
except ImportError:
    print("Error: python-docx is not installed. Please install it using 'pip install python-docx'")
    exit(1)

def create_report():
    document = Document()

    # Title
    title = document.add_heading('End-to-End Diabetes Prediction Application Using Machine Learning', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # 1. Abstract
    document.add_heading('1. Abstract', level=1)
    p = document.add_paragraph(
        "The prevalence of diabetes is rising globally, making early detection crucial for effective management and "
        "prevention of complications. This project aims to develop an end-to-end machine learning application to "
        "predict the likelihood of diabetes in patients based on diagnostic measurements. Using the Pima Indians "
        "Diabetes Database, we employed a Random Forest Classifier to build a predictive model. The model is "
        "deployed as a web application using Flask, allowing users to input medical details (e.g., Glucose, BMI, "
        "Age) and receive real-time predictions. This tool demonstrates the potential of machine learning in "
        "assisting healthcare professionals with early diagnosis."
    )

    # 2. Introduction
    document.add_heading('2. Introduction', level=1)
    document.add_paragraph(
        "Diabetes Mellitus is a chronic disease that affects how the body turns food into energy. Late diagnosis often "
        "leads to severe health issues such as heart disease, kidney failure, and vision loss. Traditional diagnostic "
        "methods can be time-consuming. Machine Learning (ML) offers a data-driven approach to predict diabetes risk "
        "by identifying patterns in historical medical data."
    )
    document.add_paragraph("In this project, we focus on:")
    document.add_paragraph("1. Data Analysis: Exploring the Pima Indians Diabetes dataset.", style='List Number')
    document.add_paragraph("2. Model Development: Training a Random Forest Classifier to distinguish between diabetic and non-diabetic patients.", style='List Number')
    document.add_paragraph("3. Deployment: Creating a user-friendly web interface using Flask to make the model accessible.", style='List Number')
    
    document.add_paragraph(
        "The application considers key health indicators including number of pregnancies, glucose level, blood pressure, "
        "skin thickness, insulin level, BMI, Diabetes Pedigree Function, and age."
    )

    # 3. Literature Review
    document.add_heading('3. Literature Review', level=1)
    document.add_paragraph(
        "Machine learning has been extensively researched for disease prediction. In the context of diabetes, various "
        "algorithms have been compared and utilized:"
    )
    
    document.add_heading('Algorithms', level=2)
    document.add_paragraph(
        "Common approaches include Logistic Regression, Support Vector Machines (SVM), K-Nearest Neighbors (KNN), and "
        "Decision Trees. Random Forest is often favored for its robustness against overfitting and ability to handle "
        "non-linear relationships. Deep Learning models (ANNs, CNNs) have also shown promise but require larger datasets."
    )

    document.add_heading('Key Features', level=2)
    document.add_paragraph(
        "Research consistently identifies Glucose levels, BMI, and Age as significant predictors. The Pima Indians "
        "Diabetes Dataset is a standard benchmark in literature, with studies achieving prediction accuracies ranging "
        "from 70% to over 90% depending on the preprocessing and algorithm used."
    )

    document.add_heading('Challenges', level=2)
    document.add_paragraph(
        "Key challenges cited in literature include handling missing values (zeros in physiological data like blood "
        "pressure), class imbalance (fewer positive diabetes cases than negative), and ensuring model interpretability "
        "for clinical adoption. This project addresses data quality by imputing missing values with statistical measures "
        "(mean/median)."
    )

    # 4. Methodology / Design
    document.add_heading('4. Methodology / Design', level=1)

    document.add_heading('4.1 Dataset', level=2)
    document.add_paragraph(
        "The dataset consists of medical records for female patients of Pima Indian heritage, aged 21 and older. "
        "It includes the following features:"
    )
    features = [
        "Pregnancies: Number of times pregnant.",
        "Glucose: Plasma glucose concentration.",
        "BloodPressure: Diastolic blood pressure (mm Hg).",
        "SkinThickness: Triceps skin fold thickness (mm).",
        "Insulin: 2-Hour serum insulin (mu U/ml).",
        "BMI: Body mass index.",
        "DiabetesPedigreeFunction (DPF): A function indicative of diabetes based on family history.",
        "Age: Age in years.",
        "Outcome: Class variable (0 or 1)."
    ]
    for f in features:
        document.add_paragraph(f, style='List Bullet')

    document.add_heading('4.2 Data Preprocessing', level=2)
    document.add_paragraph(
        "Real-world medical data often contains errors. In this dataset, values of 0 for Glucose, Blood Pressure, "
        "Skin Thickness, Insulin, and BMI are physically impossible and indicate missing data."
    )
    document.add_paragraph("Cleaning: Zeros are replaced with NaN.", style='List Bullet')
    document.add_paragraph("Imputation: NaN values are filled with the Mean (for normally distributed features like Glucose and Blood Pressure) or Median (for skewed features like Skin Thickness, Insulin, and BMI).", style='List Bullet')

    document.add_heading('4.3 Model Building', level=2)
    document.add_paragraph("We selected the Random Forest Classifier for this classification task.")
    document.add_paragraph("Split: The data is split into 80% training and 20% testing sets.", style='List Bullet')
    document.add_paragraph("Training: An ensemble of 20 decision trees (n_estimators=20) is trained on the preprocessed data.", style='List Bullet')
    document.add_paragraph("Serialization: The trained model is saved (pickled) as diabetes-prediction-rfc-model.pkl for later use in the web application.", style='List Bullet')

    document.add_heading('4.4 System Architecture', level=2)
    document.add_paragraph(
        "The application follows a client-server architecture:\n"
        "1. Frontend: HTML pages (index.html, result.html) with a form for user input.\n"
        "2. Backend: A Flask web server (app.py) aimed at handling HTTP requests.\n"
        "3. Model: The serialized Random Forest model is loaded by the backend to perform inference on new data."
    )

    # 5. Partial Coding Implementation
    document.add_heading('5. Partial Coding Implementation', level=1)
    document.add_paragraph("Below are key snippets from the project implementation.")

    document.add_heading('5.1 Data Preprocessing and Training', level=2)
    code_snippet_1 = """# Importing essential libraries
import numpy as np
import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Loading the dataset
df = pd.read_csv("diabetes.csv")

# Renaming DiabetesPedigreeFunction as DPF
df = df.rename(columns={'DiabetesPedigreeFunction':'DPF'})

# Replacing the 0 values with NaN
df_copy = df.copy(deep=True)
df_copy[['Glucose','BloodPressure','SkinThickness','Insulin','BMI']] = \\
    df_copy[['Glucose','BloodPressure','SkinThickness','Insulin','BMI']].replace(0, np.nan)

# Imputing missing values
df_copy['Glucose'].fillna(df_copy['Glucose'].mean(), inplace=True)
df_copy['BloodPressure'].fillna(df_copy['BloodPressure'].mean(), inplace=True)
df_copy['SkinThickness'].fillna(df_copy['SkinThickness'].median(), inplace=True)
df_copy['Insulin'].fillna(df_copy['Insulin'].median(), inplace=True)
df_copy['BMI'].fillna(df_copy['BMI'].median(), inplace=True)

# Model Building
X = df.drop(columns='Outcome')
y = df['Outcome']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=0)

# Creating Random Forest Model
classifier = RandomForestClassifier(n_estimators=20)
classifier.fit(X_train, y_train)

# Saving the model
pickle.dump(classifier, open('diabetes-prediction-rfc-model.pkl', 'wb'))
"""
    p1 = document.add_paragraph(code_snippet_1, style='No Spacing')
    for run in p1.runs:
        run.font.name = 'Courier New'

    document.add_heading('5.2 Web Application Logic (app.py)', level=2)
    code_snippet_2 = """from flask import Flask, render_template, request
import pickle
import numpy as np
import os

# Load model safely
model_path = os.path.join(os.path.dirname(__file__), "diabetes-prediction-rfc-model.pkl")
classifier = pickle.load(open(model_path, "rb"))

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        # Extract features from form
        preg = int(request.form['pregnancies'])
        glucose = int(request.form['glucose'])
        bp = int(request.form['bloodpressure'])
        st = int(request.form['skinthickness'])
        insulin = int(request.form['insulin'])
        bmi = float(request.form['bmi'])
        dpf = float(request.form['dpf'])
        age = int(request.form['age'])

        # Prepare data for prediction
        data = np.array([[preg, glucose, bp, st, insulin, bmi, dpf, age]])
        my_prediction = classifier.predict(data)

        # Return result
        return render_template('result.html', prediction=my_prediction)

if __name__ == '__main__':
    app.run(debug=True)
"""
    p2 = document.add_paragraph(code_snippet_2, style='No Spacing')
    for run in p2.runs:
        run.font.name = 'Courier New'

    document.save('Diabetes_Prediction_Report.docx')
    print("Document saved successfully as Diabetes_Prediction_Report.docx")

if __name__ == "__main__":
    create_report()
