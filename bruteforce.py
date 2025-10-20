import csv
from itertools import combinations
import time

def lire_actions(fichier):
    actions = []
    with open(fichier, newline="", encoding="latin-1") as f:
        reader = csv.reader(f, delimiter=";")
        next(reader)
        
        for ligne in reader:
            if len(ligne) < 3:
                continue
            
            try:
                action = {
                    "nom": ligne[0].strip(),
                    "prix": float(ligne[1]),
                    "profit_pct": float(ligne[2].replace("%", "").strip())
                }
                action["profit"] = action["prix"] * (action["profit_pct"] / 100)
                actions.append(action)
            except:
                continue
    
    return actions

def force_brute(actions, budget_max):
    meilleure_combo = []
    meilleur_profit = 0
    meilleur_cout = 0
    
    print(f"Test de {2**len(actions) - 1} combinaisons...")
    
    for taille in range(1, len(actions) + 1):
        for combo in combinations(actions, taille):
            cout_total = sum(a["prix"] for a in combo)
            profit_total = sum(a["profit"] for a in combo)
            
            if cout_total <= budget_max and profit_total > meilleur_profit:
                meilleure_combo = combo
                meilleur_profit = profit_total
                meilleur_cout = cout_total
    
    return meilleure_combo, meilleur_cout, meilleur_profit

def afficher_resultats(combo, cout, profit, temps):
    print("\n" + "="*70)
    print("RESULTATS - FORCE BRUTE")
    print("="*70)
    print(f"\n{len(combo)} actions selectionnees")
    print(f"Cout total: {cout:,.2f} F CFA")
    print(f"Profit apres 2 ans: {profit:,.2f} F CFA")
    print(f"Rentabilite: {(profit/cout*100):.2f}%")
    print(f"Temps: {temps:.4f} secondes")
    
    print("\nActions selectionnees:")
    for action in combo:
        print(f"  - {action['nom']}: {action['prix']:.0f} F CFA -> +{action['profit']:.2f} F CFA")
    print("="*70)

if __name__ == "__main__":
    print("="*70)
    print("DEMARRAGE DU PROGRAMME")
    print("="*70)
    
    BUDGET_MAX = 500000
    print(f"Budget maximum defini: {BUDGET_MAX}")
    
    fichier = "data_test.csv"
    print(f"Fichier a lire: {fichier}")
    
    print("\nEtape 1: Lecture du fichier...")
    try:
        actions = lire_actions(fichier)
        print(f"OK - {len(actions)} actions chargees")
        print(f"Premiere action: {actions[0]}")
    except Exception as e:
        print(f"ERREUR lors de la lecture: {e}")
        exit()
    
    print("\nEtape 2: Calcul de la force brute...")
    try:
        debut = time.time()
        meilleure_combo, cout_total, profit_total = force_brute(actions, BUDGET_MAX)
        temps_execution = time.time() - debut
        print(f"OK - Calcul termine en {temps_execution:.2f}s")
    except Exception as e:
        print(f"ERREUR lors du calcul: {e}")
        exit()
    
    print("\nEtape 3: Affichage des resultats...")
    afficher_resultats(meilleure_combo, cout_total, profit_total, temps_execution)
    
    print("\nPROGRAMME TERMINE")