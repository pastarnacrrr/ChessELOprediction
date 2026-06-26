import xml.etree.ElementTree as ET
import pandas as pd
import numpy as np
import os

df = pd.read_csv('players_step2.csv')
df['fideid'] = df['fideid'].astype(str)
lista_fideid_interes = set(df['fideid'])
folder_arhiva = 'arhiva_fide'
total_jocuri_per_jucator = {fid: 0 for fid in lista_fideid_interes}

if os.path.exists(folder_arhiva):
    for filename in sorted(os.listdir(folder_arhiva)):
        if filename.endswith(".xml"):
            print(f"  -> Procesez: {filename}")
            tree = ET.parse(os.path.join(folder_arhiva, filename))
            root = tree.getroot()
            for player in root.findall('player'):
                fid = str(player.findtext('fideid'))
                if fid in lista_fideid_interes:
                    games = int(player.findtext('games') or 0)
                    total_jocuri_per_jucator[fid] += games
else:
    print(f"EROARE: Folderul '{folder_arhiva}' nu a fost gasit!")

df['total_games_5y'] = df['fideid'].map(total_jocuri_per_jucator)


df['progres_per_meci'] = np.where(
    (df['total_games_5y'] > 0) & (df['rating_gap'].notna()), 
    df['rating_gap'] / df['total_games_5y'], 
    np.nan
)

df['is_recalculated'] = np.where(
    df['rating_gap'].isna(),
    np.nan,
    np.where(df['total_games_5y'] == 0, 1, 0)
)

coloane_finale = [
    'name', 'fideid', 'country', 'sex', 'rating_2021', 'rating_2026', 
    'k_factor', 'games', 'age', 'total_games_5y', 'rating_gap', 
    'progres_per_meci', 'is_recalculated'
]
df = df[coloane_finale]
df.to_csv('players_step3.csv', index=False)
