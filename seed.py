import sqlite3
from pathlib import Path
import random
random.seed(27)
DB = Path(__file__).parent / 'audienceiq.db'
markets = [
 ('Chicago', 85000, 26, 8.1, 37, 6.8, 2.3),
 ('New York', 145000, 13, 6.9, 18, 5.0, 1.8),
 ('Los Angeles', 130000, 11, 6.4, 14, 4.8, 1.7),
 ('Atlanta', 62000, 41, 9.0, 52, 8.4, 2.7),
 ('Houston', 57000, 19, 7.2, 24, 5.7, 2.0),
 ('Miami', 47000, 29, 7.8, 34, 6.1, 2.2),
 ('Dallas', 49000, 17, 6.8, 21, 5.2, 1.9),
 ('Seattle', 33000, 24, 7.7, 28, 6.0, 2.1),
 ('Philadelphia', 38000, 21, 7.3, 26, 5.8, 2.0),
 ('Boston', 41000, 15, 7.0, 20, 5.4, 1.9),
]
comments = [
 ('Atlanta', 'The live version of this hook is everywhere on my feed.', 'positive'),
 ('Atlanta', 'Need a show in Atlanta ASAP!', 'positive'),
 ('Chicago', 'I keep replaying this track after seeing the live clip.', 'positive'),
 ('Chicago', 'Love the chorus but the ads are getting repetitive.', 'mixed'),
 ('Los Angeles', 'Nice production, but I have not seen much about the new single.', 'neutral'),
 ('New York', 'Would love to see a small venue show here.', 'positive'),
 ('Miami', 'This track fits my summer playlist perfectly.', 'positive'),
 ('Houston', 'Just discovered this artist yesterday.', 'positive'),
]
with sqlite3.connect(DB) as con:
    con.executescript('DROP TABLE IF EXISTS markets; DROP TABLE IF EXISTS comments; CREATE TABLE markets (city TEXT PRIMARY KEY, monthly_listeners INTEGER, stream_growth_pct REAL, save_rate_pct REAL, social_growth_pct REAL, engagement_rate_pct REAL, historical_roas REAL); CREATE TABLE comments (id INTEGER PRIMARY KEY, city TEXT, comment TEXT, sentiment_label TEXT);')
    con.executemany('INSERT INTO markets VALUES (?,?,?,?,?,?,?)', markets)
    con.executemany('INSERT INTO comments(city,comment,sentiment_label) VALUES (?,?,?)', comments)
print('Created synthetic demo data:', DB)
