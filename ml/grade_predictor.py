import pickle
import os 
import pandas as pd


class GradePredictor:
    def __init__(self):
        ml_folder=os.path.dirname(__file__)
        self.file_path=os.path.join(ml_folder,"model.pkl")
        self.model=None
        self.load_model()

    def load_model(self):
        if not os.path.exists(self.file_path):
             raise FileNotFoundError("Model file not found. Run train_model.py first.")
        with open(self.file_path,"rb") as f:
            self.model=pickle.load(f)
    def predict(self,marks):
        if self.model is None:
             return "Error: Model not loaded"
        if marks < 0 or marks > 100:
             return "Error: Marks must be between 0 and 100"
        marks_df=pd.DataFrame([[marks]],columns=['marks'])
        prediction=self.model.predict(marks_df)
        return prediction[0]
        
