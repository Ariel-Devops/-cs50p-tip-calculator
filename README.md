# 🧾 Calculateur de pourboire — CS50P, Semaine 0

Petit programme Python qui calcule le montant d'un pourboire et le total à payer, à partir du montant d'un repas et d'un pourcentage choisi par l'utilisateur.

Écrit dans le cadre de **CS50P (Introduction to Programming with Python)** — Harvard/edX — comme exercice de synthèse après la Semaine 0.

## Fonctionnement

```bash
python tip_calculator.py
```

Le programme demande :
1. Le montant du repas (nombre décimal)
2. Le pourcentage de pourboire souhaité (ex. `15` pour 15%)

Puis il affiche le pourboire et le total, arrondis à 2 décimales et formatés avec un séparateur de milliers.

## Exemple

```
Quel est le montant du repas ? 42.75
Quel pourcentage de pourboire souhaitez-vous attribuer ? (En pourcentage) 20
addition :
Le montant du repas est      42.75
Le montant du pourboire est       8.55
Le montant total du repas est      51.30
```

## Concepts mobilisés (Semaine 0)

- **Conversion de types** : `input()` renvoie toujours une chaîne de caractères — `float()` et `int()` sont utilisés pour convertir la saisie avant tout calcul.
- **Fonction séparée avec `return`** : le calcul du pourboire est isolé dans `calculer_pourboire()`, qui **retourne** une valeur au lieu de l'afficher directement. Ça sépare le calcul (logique) de l'affichage (présentation), et rend la fonction réutilisable ailleurs si besoin.
- **Structure `main()`** : le programme s'organise autour d'une fonction `main()`, appelée explicitement tout en bas du fichier — une convention standard en Python.
- **F-strings avec formatage avancé** : `{valeur:10,.2f}` combine une largeur minimale, un séparateur de milliers, et un arrondi à 2 décimales, en un seul spécificateur de format.

## Code

```python
def main():
    montant = float(input("Quel est le montant du repas ? "))
    pourcentage = int(input("Quel pourcentage de pourboire souhaitez-vous attribuer ? (En pourcentage) "))
    pourboire = calculer_pourboire(montant, pourcentage)
    total = montant + pourboire
    print("addition :")
    print(f"Le montant du repas est {montant:10,.2f}")
    print(f"Le montant du pourboire est {pourboire:10,.2f}")
    print(f"Le montant total du repas est {total:10,.2f}")


def calculer_pourboire(montant, pourcentage):
    return montant * (pourcentage / 100)


main()
```

---

*Projet réalisé dans le cadre de mon apprentissage en public de CS50P — [Ariel-Devops](https://github.com/Ariel-Devops)*
