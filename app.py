from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
from model.predict import model, MODEL_VERSION, predict_insurance_category
from schema.prediction_response import PredictionResponse

app=FastAPI()

#human readable endpoint
@app.get("/")
def hello():
    return {"message": "Welcome to the Insurance Premium Category Predictor API!"}

#machine readable endpoint for health check
@app.get("/health")
def health_check():
    return {"status": "ok",
            "model_version": MODEL_VERSION,
            "model_status": model is not None
            }

#model endpoint
@app.post("/model", response_model=PredictionResponse)
def get_model(user_input: UserInput):
    data={ "bmi": user_input.bmi,
                    "age_group": user_input.age_group,
                    "lifestyle_risk": user_input.lifestyle_risk,
                    "city_tier": user_input.city_tier,
                    "income_lpa": user_input.income_lpa,
                    "occupation": user_input.occupation}

    try:
        prediction = predict_insurance_category(data)
        return JSONResponse(status_code=200, content={"predicted_insurance_category": prediction})  
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

