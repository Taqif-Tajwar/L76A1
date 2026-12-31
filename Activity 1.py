import pandas as pd

# ---- PART 1 - Create a Pandas Series of top player scores
print('--- PART 1: Pandas Series ---')
scores = [98500, 87200, 76400, 65100, 54800]
players = pd.Series(scores, index=['NightWolf', 'StarBlaze', 'PixelKing', 'CyberFox', 'IronStorm'])
print(players)

# PART 2 - Create a DataFrame of gaming stats
print()
print('--- PART 2: Pandas Dataframe ---')
data = {
    'Player':   ['NightWolf', 'StarBlaze', 'PixelKing', 'CyberFox', 'IronStorm'], 
    'Level':    [42, 38, 35, 30, 27], 
    'Score':    [98500, 87200, 76400, 65100, 54800], 
    'Wins':     [210, 185, 162, 140, 118]
}
df = pd.DataFrame(data)
print(df)
