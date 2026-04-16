import pickle
import pandas as pd


model_path = "model/model.pkl"
with open(model_path, "rb") as f:
    model = pickle.load(f)

MODEL_VERSION = "1.0.0"


def predict_insurance_category(user_input:dict):
    input_data = pd.DataFrame([user_input])

    output = model.predict(input_data)[0]
    return output