import pandas as pd
import pickle
import os
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

class Trainer:
    def __init__(self):
         self.ml_folder = os.path.dirname(__file__)
         self.file_path = os.path.join(self.ml_folder,"model.pkl")

    def create_grade(self,mark):
        if mark < 40:
            return "Fail"
        elif mark < 60:
            return "Pass"
        elif mark < 80:
            return "Credit"
        else:
            return "Distinction"


    def train_model(self):
        file_path = os.path.join(self.ml_folder, ".." ,"students.json")

        if not os.path.exists(file_path):
            print("No student data found. Add students first.")
            return
        df=pd.read_json(file_path)
        if df.empty:
            print("No students to train on.")
            return
        df['grade']= df['marks'].apply(self.create_grade)

        y=df['grade']
        x=df[['marks']]
        x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
        model=DecisionTreeClassifier()
        model.fit(x_train,y_train)
        y_pred=model.predict(x_test)
        accuracy=accuracy_score(y_test,y_pred)
    
        with open(self.file_path, "wb") as f:
            pickle.dump(model,f)

        print(f"Model trained on {len(x_train)} students")
        print(f"Model tested on {len(x_test)} students")
        print(f"Accuracy: {accuracy * 100:.2f}%")
        print("Model saved to model.pkl")

       

    