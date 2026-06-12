import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Charger les données
df = pd.read_csv(r'C:\Users\dell\immobilier-maroc\immobilier_maroc.csv')

# Graphique 1 — Prix moyen par ville
plt.figure(figsize=(12,6))
prix_ville = df.groupby('City')['new_price'].mean().sort_values(ascending=False)
prix_ville.plot(kind='bar', color='steelblue')
plt.title('Prix moyen par ville au Maroc')
plt.xlabel('Ville')
plt.ylabel('Prix (MAD)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('prix_par_ville.png')
print("Graphique 1 créé !")

# Graphique 2 — Prix vs Surface
plt.figure(figsize=(10,6))
sns.scatterplot(data=df, x='surface', y='new_price', hue='City')
plt.title('Prix vs Surface par ville')
plt.xlabel('Surface (m²)')
plt.ylabel('Prix (MAD)')
plt.tight_layout()
plt.savefig('prix_surface.png')
print("Graphique 2 créé !")

# Graphique 3 — Distribution des prix
plt.figure(figsize=(10,6))
sns.histplot(df['new_price'], bins=50, color='coral')
plt.title('Distribution des prix immobiliers au Maroc')
plt.xlabel('Prix (MAD)')
plt.ylabel('Nombre de biens')
plt.tight_layout()
plt.savefig('distribution_prix.png')
print("Graphique 3 créé !")

print("\nTous les graphiques sont créés dans ton dossier !")