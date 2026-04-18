\# Student Management System with AI Grade Prediction



A console-based student management system built with Python that uses machine learning to predict student grades based on marks.



\## Features



\- Add, view, search, update, and delete students

\- Persistent storage using JSON

\- AI-powered grade prediction (Fail, Pass, Credit, Distinction)

\- Automatic model retraining after data changes

\- MVC architecture



\## Tech Stack



\- Python 3.13

\- pandas

\- scikit-learn (Decision Tree Classifier)

\- JSON for data persistence

\- pickle for model serialization



\## Project Structure



student\_management/

├── models/          # Student entity

├── repositories/    # Data access layer

├── services/        # Business logic

├── controllers/     # Application flow

├── views/           # Console UI

├── utils/           # File handler

├── ml/              # Machine learning module

└── main.py          # Entry point



\## How to Run



1\. Clone the repository

2\. Install dependencies: `pip install pandas scikit-learn`

3\. Run: `python main.py`



\## Author



ZamTech

