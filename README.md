# Water-Quality-Prediction-using-Machine-Learning-Algorithms
This project predicts water quality using Machine Learning models like Logistic Regression, Naive Bayes, SVM, KNN, Random Forest, and Decision Tree. It analyzes parameters such as pH, hardness, and turbidity to determine water potability and compares model performance using accuracy and other metrics.
 💧 Water Quality Prediction using Machine Learning

This project predicts whether water is safe to drink or not using Machine Learning techniques. A simple GUI is built using Tkinter where users can input water quality parameters and get instant predictions.

---

## 🚀 Features
- Predicts water potability (Safe / Not Safe)
- Uses Random Forest Classifier
- GUI built with Tkinter
- Handles missing values in dataset
- User-friendly interface

---

## 🧠 Machine Learning Model
- Algorithm: Random Forest Classifier
- Preprocessing:
  - Missing values filled using mean
  - Feature scaling using StandardScaler

---

## 📊 Input Parameters
The model takes the following inputs:
- pH
- Hardness
- Solids
- Chloramines
- Sulfate
- Conductivity
- Organic Carbon
- Trihalomethanes
- Turbidity

---

## 🖥️ How to Run

1. Clone the repository:
git clone https://github.com/your-username/water-quality-predictor.git
2. Navigate to project folder:
cd water-quality-predictor
3. Install required libraries:
pip install -r requirements.txt
4. Run the application:
python app.py
---

## 📁 Project Structure
water-quality-predictor/
│
├── app.py
├── water_potability.csv
├── README.md
└── requirements.txt
