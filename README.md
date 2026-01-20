# TOPSIS Web Service (Streamlit)

This project implements a **web-based TOPSIS (Technique for Order Preference by Similarity to Ideal Solution)** service using **Streamlit**.

Users can upload a CSV file, provide weights and impacts for the criteria, and receive the TOPSIS result file via **email**.

This project is developed as **Part-III** of the TOPSIS assignment.

---

## 🌐 Deployed Web Application

The application is deployed using **Streamlit Community Cloud**.

🔗 **Live Application URL**  
👉 **https://topsis-web-service-gfrpdszz6n3zcf7oggqjdl.streamlit.app/**


---

## 🚀 Features

- Upload CSV input file
- Input weights and impacts (comma separated)
- Email ID validation
- TOPSIS score and ranking computation
- Result CSV file sent directly to user email
- Fully deployed web service

---

## 📄 Input Requirements

### CSV File
- Must be a `.csv` file
- Minimum **3 columns**
- **First column**: Alternative names (non-numeric)
- **Remaining columns**: Numeric criteria values only

### Weights
- Comma-separated numeric values  
- Number of weights must match number of criteria columns

Example:
**1,1,1,1,1**


### Impacts
- Comma-separated values
- Each value must be `+` or `-`
- Number of impacts must match number of criteria columns

Example:
**+,+,-,-,+**

### Email ID
- Must be a valid email format
- Result CSV file is sent to this email

---

## 📤 Output

The output CSV file contains:
- Original input data
- **Topsis Score**
- **Rank** (Rank 1 = best alternative)

The result file is delivered via email.

---

## ❗ Validations Handled

- Missing or invalid CSV file
- Non-numeric criteria values
- Mismatch between number of criteria, weights, and impacts
- Invalid impact symbols
- Invalid email format
- Email sending errors

All errors are displayed clearly on the web interface.

---

## 🛠️ Technology Stack

- Python
- Streamlit
- Pandas
- NumPy
- SMTP (Gmail App Password)

---

## 🔐 Email Security

- Gmail **App Password** is used for sending emails
- Credentials are stored securely using **Streamlit Secrets**
- No sensitive data is hardcoded in the repository

---

## 📁 Project Structure

topsis-web-service/
│
├── app.py # Streamlit UI and controller
├── topsis_logic.py # Core TOPSIS logic
├── email_utils.py # Email sending functionality
├── requirements.txt
└── README.md


---

## 👤 Author

**Tushar Garg**  
Roll Number: **102303674**  
Thapar Institute of Engineering and Technology  

---

## 📌 Notes

- This project is developed for academic purposes
- No user authentication or database is used
- The application is stateless and processes each request independently


