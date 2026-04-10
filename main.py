import sqlite3

database = 'database.sqlite'

conn = sqlite3.connect(database)
print('opened data successfully')

import pandas as pd
tables = pd.read_sql(""" SELECT * FROM sqlite_master WHERE type='table';""", conn)

print(tables)

teams = pd.read_sql(""" SELECT * FROM TEAM;""", conn)

print(teams)

matches = pd.read_sql(""" SELECT * FROM match;""", conn)
print(matches)
MI_wins = pd.read_sql(""" SELECT * FROM match WHERE match_Winner == 7 and season_Id IN(8,9);""", conn)
print(MI_wins)

new_teams= pd.read_sql(""" SELECT * FROM Team WHERE Team_name LIKE 'De%';""", conn)

print(new_teams)

min_max_margin = pd.read_sql(""" SELECT MIN(win_Margin) , MAX(Win_Margin) FROM Match;""", conn)

print(min_max_margin)