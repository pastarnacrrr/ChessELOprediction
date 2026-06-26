import pandas as pd
import xml.etree.ElementTree as ET

df = pd.read_csv('players_cleanedverific.csv')

df['fideid'] = df['fideid'].astype(str)
tree = ET.parse('standard_may26frl_xml.xml')
root = tree.getroot()

rating_map_2026 = {}
for player in root.findall('player'):
    fideid = player.findtext('fideid')
    rating_text = player.findtext('rating')
    if fideid and rating_text:
        rating_map_2026[fideid] = int(rating_text)

df['rating_2026'] = df['fideid'].map(rating_map_2026)
df['rating_gap'] = df['rating_2026'] - df['rating_2021']

df.to_csv('players_step2.csv', index=False)
