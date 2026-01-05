import pandas as pd

# Read original CSV (comma separated)
df = pd.read_csv('dane.csv')

# Save as semi-colon separated, without quotes if possible (or minimal quotes)
# LaTeX csvsimple works well with semicolons and no active character conflicts
df.to_csv('dane_latex.csv', sep=';', index=False, quoting=3) # quoting=3 is QUOTE_NONE
print("Converted dane.csv to dane_latex.csv with semicolon separator")
