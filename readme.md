 Loan Approval Prediction API (Flask + ML)

This project is a simple *Machine Learning API* built using *Flask*.  
It predicts whether a loan will be approved (1) or rejected (0) based on input features like Income, Credit_Score, and Loan_Amount.

---

## 🚀 Features
- /train → Train the ML model on uploaded dataset (CSV file)  
- /test → Evaluate the trained model on uploaded test dataset (CSV file) and return accuracy  
- /predict → Predict loan approval status from a given JSON object  

---

## 📂 Project Structure
LoanPrediction/
│── app.py # Flask backend
│── requirements.txt # Python dependencies
│── datasets/
│ ├── loan_train.csv # Training dataset
│ ├── loan_test.csv # Testing dataset
│── models/
│ ├── model.pkl # Saved trained model
│── README.md # Project documentation

yaml
Copy code

---

## 📊 Dataset Format
CSV files should contain these columns:
- Income  
- Credit_Score  
- Loan_Amount  
- Loan_Status (only in training & testing dataset)  

Example row:
```csv
Income,Credit_Score,Loan_Amount,Loan_Status
35000,650,150000,0
60000,720,200000,1
⚙ Installation
Clone the repository:

bash
Copy code
git clone https://github.com/your-username/LoanPrediction.git
cd LoanPrediction
Create a virtual environment (optional but recommended):

bash
Copy code
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Run the Flask app:

bash
Copy code
python app.py
🛠 API Endpoints
1. Train the model
POST /train

Body → form-data

Key = file (type = File)

Value = loan_train.csv

Response:

json
Copy code
{"message": "Model trained successfully"}
2. Test the model
POST /test

Body → form-data

Key = file (type = File)

Value = loan_test.csv

Response:

json
Copy code
{"accuracy": 0.85}
3. Predict loan status
POST /predict

Body → raw → JSON

Input:

json
Copy code
{
  "Income": 35000,
  "Credit_Score": 650,
  "Loan_Amount": 150000
}
Response:

json
Copy code
{
  "prediction": 0,
}
📌 Tools & Libraries Used
Python

Flask

Scikit-learn

Pandas

Pickle
