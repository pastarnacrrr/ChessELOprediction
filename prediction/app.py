import gradio as gr
import pandas as pd
import joblib

model = joblib.load('model_fide.joblib')
features = ['rating_2021', 'k_factor', 'games', 'age', 'total_games_5y', 'is_recalculated']

def prezice_rating(rating_2021, k_factor, games, age, total_games, is_recalculated):
    input_data = pd.DataFrame([[rating_2021, k_factor, games, age, total_games, is_recalculated]], columns=features)
    pred = model.predict(input_data)[0]
    return f"Rating-ul prezis pentru 2026 este: {pred:.2f} puncte Elo"

interfata = gr.Interface(
    fn=prezice_rating,
    inputs=[
        gr.Number(label="Rating (in 2021)", value=1800),
        gr.Number(label="K-Factor", value=40),
        gr.Number(label="Meciuri luna curenta", value=150),
        gr.Number(label="Age", value=22),
        gr.Number(label="Total meciuri (ultimii 5 ani)", value=50),
        gr.Dropdown(choices=[0, 1], label="Recalculat administrativ (0 = Nu, 1 = Da)", value=0)
    ],
    outputs=gr.Textbox(label="Rezultat Predictie"),
    title="Predictor Rating FIDE 2026 ♟️",
    description="Introdu parametrii jucatorului pentru a estima rating-ul curent",
    theme="default"
)

if __name__ == "__main__":
    interfata.launch()
