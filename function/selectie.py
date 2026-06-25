import xml.etree.ElementTree as ET
import pandas as pd
import numpy as np

tree = ET.parse('standard_may21frl_xml.xml')
root = tree.getroot()
players_data = []

for player in root.findall('player'):
    data = {
        'name': player.findtext('name'),
        'fideid': player.findtext('fideid'),
        'country': player.findtext('country'),
        'sex': player.findtext('sex'),
        'rating_2021': int(player.findtext('rating') or 0),
        'birthday': player.findtext('birthday'), 
        'k_factor': int(player.findtext('k') or 0),
        'games': int(player.findtext('games') or 0)
    }
    players_data.append(data)

df = pd.DataFrame(players_data)

df['birthday'] = pd.to_numeric(df['birthday'], errors='coerce')
df = df.dropna(subset=['birthday'])
df = df[(df['rating_2021'] > 0)]
df['age'] = 2026 - df['birthday']
df['rating_2026'] = np.nan
df['total_games_5y'] = np.nan
df['rating_gap'] = np.nan
df['progres_per_meci'] = np.nan
df['is_recalculated'] = np.nan
coloane_finale = [
    'name', 'fideid', 'country', 'sex', 'rating_2021', 'rating_2026', 
    'k_factor', 'games', 'age', 'total_games_5y', 'rating_gap', 
    'progres_per_meci', 'is_recalculated'
]
df = df[coloane_finale]
if len(df) >= 2000:
    df = df.sample(n=2000, random_state=36).reset_index(drop=True)

df.to_csv('players_cleanedverific.csv', index=False)
