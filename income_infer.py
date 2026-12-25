import joblib as jb

#Local Testing of Inference
def main():
    loaded_model = load_model('income_model.pkl')
    result = predict(loaded_model, 70, 5, 1, 3, 1, 40, 0, 1, 2)
    print(f"Predicted income: {result}")

#Load the model
def load_model(model_path) -> object:
    model = jb.load(model_path)
    return model

#Predict using the model
def predict(model, weight, agegap, gender, education, work_ref, total_hour, immigrant, marital_status, province) -> float:
    X = [[weight, agegap, gender, education, work_ref, total_hour, immigrant, marital_status, province]]
    return model.predict(X)[0]


if __name__ == "__main__":
    main()