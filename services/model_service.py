from pathlib import Path
import pickle
import numpy as np

class ModelService:
    def __init__(self, model_config):
        self.model_config = model_config
        self.models = {}

    def load_model(self, disease_key):
        if disease_key in self.models:
            return self.models[disease_key]
        model_path = Path(self.model_config[disease_key]["path"])
        if not model_path.exists():
            raise FileNotFoundError(f"Model file not found: {model_path}")
        with model_path.open("rb") as file:
            model = pickle.load(file)
        self.models[disease_key] = model
        return model

    def predict(self, disease_key, values):
        model = self.load_model(disease_key)
        arr = np.array(values, dtype=float).reshape(1, -1)
        prediction = model.predict(arr)[0]
        probability = None
        if hasattr(model, "predict_proba"):
            try:
                probability = max(model.predict_proba(arr)[0].tolist())
            except Exception:
                probability = None
        config = self.model_config[disease_key]
        positive_label = config.get("positive_label", 1)
        is_positive = int(prediction) == int(positive_label)
        return {
            "disease_key": disease_key,
            "prediction": int(prediction) if str(prediction).isdigit() else str(prediction),
            "is_positive": is_positive,
            "probability": round(float(probability), 4) if probability is not None else None,
            "message": config["positive_message"] if is_positive else config["negative_message"],
            "model_path": config["path"],
        }
