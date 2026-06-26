# FIDE Chess ELO Prediction 2026
Fiind un jucator experimentat din lumea sahului, am decis sa creez un set de date
tabelar cu informatii din lumea sahului. Obiectivul proiectului a fost sa reusesc o predictie a
ELO-ului( coeficientul care spune cat de bun este un sahist) din anul curent, 2026.
## Aplicatie live
Aici exista o interfata web interactiva:
**[Deschide Predictorul ELO pe Hugging Face](https://huggingface.co/spaces/tamaie/chess-elo-prediction)**
Pentru construirea setului de date am ales combinarea mai multor dataseturi existente,
cele oferite de FIDE(Federatia Internationala de sah), in format XML, luand din fiecare luna
date(Mai 2021 – Mai 2026) : https://ratings.fide.com/download_lists.phtml
Datasetul meu contine coloanele: name ,fideid,country ,sex ,rating_2021 ,rating_2026
,k_factor, games, age, total_games_5y, rating_gap, progres_per_meci, is_recalculated, unde:
name = nume (dataset Mai 2021)
fideid = ID unic Fide (dataset Mai 2021)
sex = M sau F (dataset Mai 2021)
rating_2021 = Elo curent din Mai 2021 (dataset Mai 2021)
rating_2026 = Elo curent din Mai 2026 (dataset Mai 2026)
k_factor = coeficient k pentru calculare ELo, deobicei cu valorile 10, 20, respectiv 40
games = jocurile din luna Mai 2021 (dataset Mai 2021)
age = varsta, calculata cu formula 2026 – year of birth jucator (contributie propie)
total_games_5y = numarul total de jocuri din mai 2021 pana in mai 2026
rating_gap = Elo mai 2026 – Elo mai 2021 (contributie propie)
progres_per_meci = rating_gap / total_games_5y sau 0 daca total_games_5y = 0
is_recalculated = 0 daca are jocuri > 0 si 1 daca are 0 jocuri in ultimii 5 ani

## Structura Proiectului
Proiectul este structurat in doua parti

### 1. Procesarea Datelor (/function)
Sunt scripturile Python folosite pentru extragerea, curatarea si combinarea fisierelor XML gasite pe site-ul fide:
* selectie.py, adaug2026.py, modificareafinala.py - pregatirea setului de date
*  separatortrain.py - impartirea datelor in train si test pentru antrenare

### 2. Machine Learning & Interfata (/prediction)
Codurile necesare pentru proiect:
* train.csv,  test.csv - seturile de date finale
* generaremodel.ipynb - Notebook-ul Jupyter unde a fost antrenat modelul de Regresie Liniara
* model_fide.joblib - modelul final, pregatit de treaba
* app.py - codul sursa pentru interfata grafica, folosind Gradio
* requirements.txt - Dependintele necesare pentru rularea proiectului

### 3.Imagini interesante (/images)
Imagini(grafice):
liniar.png - Mean Absolute Error (MAE): 35.53 puncte Elo

## Cum sa rulezi interfata local
1. Cloneaza acest repository
git clone [https://github.com/pastarnacrrr/ChessELOprediction.git](https://github.com/pastarnacrrr/ChessELOprediction.git)
2. Instaleaza pachetele necesare: pip install -r prediction/requirements.txt
3. Ruleaza aplicatia din folderul /prediction:
cd prediction
python3 app.py