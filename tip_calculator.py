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
