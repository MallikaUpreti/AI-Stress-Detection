import joblib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "..", "saved_model", "stress_model.pkl")

model = joblib.load(MODEL_PATH)

stress_map = {
    0: "Low",
    1: "Medium",
    2: "High"
}


def predict(values):

    prediction = model.predict([values])[0]

    return stress_map[prediction]


def get_recommendation(level):
    """Return personalized tips based on stress level (used by GUI)."""
    if level == "High":
        return (
            "HIGH STRESS ⚠️\n\n"
            "• Take rest\n"
            "• Reduce screen time\n"
            "• Try meditation"
        )
    elif level == "Medium":
        return (
            "MEDIUM STRESS 😐\n\n"
            "• Take breaks\n"
            "• Exercise regularly"
        )
    else:
        return (
            "LOW STRESS 😊\n\n"
            "• Maintain healthy routine"
        )
