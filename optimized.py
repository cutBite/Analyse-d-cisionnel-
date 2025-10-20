"""
Solution Optimisee - Programmation Dynamique
Probleme du sac a dos 0/1
Complexite: O(n x Budget) au lieu de O(2^n)
"""

import csv
import time

def lire_actions(fichier):
    """Lit le fichier CSV et retourne la liste des actions valides"""
    actions = []
    
    with open(fichier, newline="", encoding="latin-1") as f:
        reader = csv.reader(f, delimiter=";")
        next(reader)  # Sauter l'en-tete
        
        for ligne in reader:
            if len(ligne) < 3:
                continue
            
            try:
                # Gerer les deux formats de fichiers
                if "Action-" in ligne[0]:
                    # Format data_test.csv
                    nom = ligne[0].strip()
                    prix = float(ligne[1])
                    profit_pct = float(ligne[2].replace("%", "").strip())
                else:
                    # Format dataset1/2
                    nom = ligne[0].strip()
                    prix = float(ligne[1])
                    profit_pct = float(ligne[2].strip())
                
                # Ignorer les actions avec prix <= 0
                if prix <= 0:
                    continue
                
                action = {
                    "nom": nom,
                    "prix": int(prix),  # Convertir en entier pour optimiser
                    "profit_pct": profit_pct
                }
                action["profit"] = action["prix"] * (action["profit_pct"] / 100)
                actions.append(action)
            except:
                continue
    
    return actions


def programmation_dynamique(actions, budget_max):
    """
    Resout le probleme par programmation dynamique
    
    Principe:
    - DP[i][w] = profit maximal avec les i premieres actions et budget w
    - DP[i][w] = max(DP[i-1][w], DP[i-1][w-prix[i]] + profit[i])
    
    Complexite temporelle: O(n x Budget)
    Complexite spatiale: O(Budget) avec optimisation
    """
    n = len(actions)
    budget_max = int(budget_max)
    
    print(f"Calcul avec programmation dynamique...")
    print(f"Actions: {n}, Budget: {budget_max:,}")
    
    # Table DP: on utilise seulement 2 lignes au lieu de n+1 (optimisation memoire)
    # dp[0] = ligne precedente, dp[1] = ligne actuelle
    dp = [[0.0 for _ in range(budget_max + 1)] for _ in range(2)]
    
    # Remplir la table DP
    for i in range(1, n + 1):
        current = i % 2  # Ligne actuelle (0 ou 1)
        previous = 1 - current  # Ligne precedente
        
        prix = actions[i-1]["prix"]
        profit = actions[i-1]["profit"]
        
        for w in range(budget_max + 1):
            # Option 1: Ne pas prendre l'action i
            dp[current][w] = dp[previous][w]
            
            # Option 2: Prendre l'action i (si budget suffit)
            if w >= prix:
                dp[current][w] = max(dp[current][w], 
                                    dp[previous][w - prix] + profit)
    
    # Backtracking: retrouver les actions selectionnees
    actions_selectionnees = []
    w = budget_max
    profit_total = dp[n % 2][w]
    
    # Reconstruire la solution en parcourant a l'envers
    for i in range(n, 0, -1):
        current = i % 2
        previous = 1 - current
        
        prix = actions[i-1]["prix"]
        
        # Verifier si l'action i a ete prise
        if w >= prix and abs(dp[current][w] - (dp[previous][w - prix] + actions[i-1]["profit"])) < 0.01:
            actions_selectionnees.append(actions[i-1])
            w -= prix
    
    cout_total = sum(a["prix"] for a in actions_selectionnees)
    
    return actions_selectionnees, cout_total, profit_total


def algorithme_glouton(actions, budget_max):
    """
    Solution gloutonne (alternative rapide mais approximative)
    Trie par ratio profit/prix et selectionne dans l'ordre
    
    Complexite: O(n log n)
    """
    print(f"Calcul avec algorithme glouton...")
    
    # Trier par ratio profit/prix decroissant
    actions_triees = sorted(actions, key=lambda a: a["profit"]/a["prix"], reverse=True)
    
    selectionnees = []
    cout_total = 0
    profit_total = 0
    
    for action in actions_triees:
        if cout_total + action["prix"] <= budget_max:
            selectionnees.append(action)
            cout_total += action["prix"]
            profit_total += action["profit"]
    
    return selectionnees, cout_total, profit_total


def afficher_resultats(actions, cout, profit, temps, methode):
    """Affiche les resultats"""
    print("\n" + "="*70)
    print(f"RESULTATS - {methode.upper()}")
    print("="*70)
    print(f"\n{len(actions)} actions selectionnees")
    print(f"Cout total: {cout:,.2f} F CFA")
    print(f"Profit apres 2 ans: {profit:,.2f} F CFA")
    print(f"Rentabilite: {(profit/cout*100):.2f}%")
    print(f"Temps: {temps:.4f} secondes")
    
    print("\nPremiere 10 actions selectionnees:")
    for action in sorted(actions, key=lambda a: a["profit"], reverse=True)[:10]:
        print(f"  - {action['nom']}: {action['prix']:,.0f} F CFA -> +{action['profit']:,.2f} F CFA")
    
    if len(actions) > 10:
        print(f"  ... et {len(actions) - 10} autres actions")
    
    print("="*70)


def sauvegarder_resultats(fichier_source, actions, cout, profit, temps, methode):
    """Sauvegarde les resultats dans un fichier"""
    nom_fichier = f"resultats_{methode.lower().replace(' ', '')}{fichier_source.replace('.csv', '')}.txt"
    
    with open(nom_fichier, "w", encoding="utf-8") as f:
        f.write(f"RESULTATS - {methode.upper()}\n")
        f.write("="*70 + "\n\n")
        f.write(f"Fichier analyse: {fichier_source}\n")
        f.write(f"Methode: {methode}\n")
        f.write(f"Budget maximum: 500,000 F CFA\n\n")
        f.write(f"Actions selectionnees: {len(actions)}\n")
        f.write(f"Cout total: {cout:,.2f} F CFA\n")
        f.write(f"Profit total: {profit:,.2f} F CFA\n")
        f.write(f"Rentabilite: {(profit/cout*100):.2f}%\n")
        f.write(f"Temps d'execution: {temps:.4f} secondes\n\n")
        f.write("Liste complete des actions:\n")
        f.write("-"*70 + "\n")
        for action in sorted(actions, key=lambda a: a["nom"]):
            f.write(f"{action['nom']}\n")
    
    print(f"\nResultats sauvegardes dans: {nom_fichier}")


# PROGRAMME PRINCIPAL
if __name__ == "__main__":
    BUDGET_MAX = 500000
    
    print("="*70)
    print("ANALYSE DECISIONNELLE - SOLUTION OPTIMISEE")
    print("="*70)
    
    # Menu de selection du fichier
    print("\nFichiers disponibles:")
    print("1. data_test.csv (20 actions - rapide)")
    print("2. dataset1_Python+P3.csv (1000 actions)")
    print("3. dataset2_Python+P3.csv (1000 actions)")
    
    choix = input("\nChoisissez le fichier (1/2/3): ").strip()
    
    fichiers = {
        '1': 'data_test.csv',
        '2': 'dataset1_Python+P3.csv',
        '3': 'dataset2_Python+P3.csv'
    }
    
    fichier = fichiers.get(choix, 'data_test.csv')
    
    # Menu de selection de la methode
    print("\nMethodes disponibles:")
    print("1. Programmation Dynamique (optimal)")
    print("2. Algorithme Glouton (rapide, approximatif)")
    print("3. Les deux")
    
    methode_choix = input("\nChoisissez la methode (1/2/3): ").strip()
    
    # Lecture du fichier
    print(f"\nLecture de {fichier}...")
    try:
        actions = lire_actions(fichier)
        print(f"OK - {len(actions)} actions valides chargees")
    except Exception as e:
        print(f"ERREUR: {e}")
        exit()
    
    # Programmation Dynamique
    if methode_choix in ['1', '3']:
        print("\n" + "-"*70)
        print("METHODE 1: PROGRAMMATION DYNAMIQUE")
        print("-"*70)
        
        debut = time.time()
        actions_dp, cout_dp, profit_dp = programmation_dynamique(actions, BUDGET_MAX)
        temps_dp = time.time() - debut
        
        afficher_resultats(actions_dp, cout_dp, profit_dp, temps_dp, "Programmation Dynamique")
        sauvegarder_resultats(fichier, actions_dp, cout_dp, profit_dp, temps_dp, "Programmation Dynamique")
    
    # Algorithme Glouton
    if methode_choix in ['2', '3']:
        print("\n" + "-"*70)
        print("METHODE 2: ALGORITHME GLOUTON")
        print("-"*70)
        
        debut = time.time()
        actions_gl, cout_gl, profit_gl = algorithme_glouton(actions, BUDGET_MAX)
        temps_gl = time.time() - debut
        
        afficher_resultats(actions_gl, cout_gl, profit_gl, temps_gl, "Algorithme Glouton")
        sauvegarder_resultats(fichier, actions_gl, cout_gl, profit_gl, temps_gl, "Algorithme Glouton")
    
    # Comparaison si les deux methodes ont ete executees
    if methode_choix == '3':
        print("\n" + "="*70)
        print("COMPARAISON DES METHODES")
        print("="*70)
        print(f"Programmation Dynamique: {profit_dp:,.2f} F CFA en {temps_dp:.4f}s")
        print(f"Algorithme Glouton:      {profit_gl:,.2f} F CFA en {temps_gl:.4f}s")
        print(f"\nDifference de profit: {abs(profit_dp - profit_gl):,.2f} F CFA")
        print(f"Precision du glouton: {(profit_gl/profit_dp*100):.2f}% de l'optimal")
        print(f"Gain de temps: {(temps_dp/temps_gl):.2f}x plus rapide")
    
    print("\n" + "="*70)
    print("PROGRAMME TERMINE")
    print("="*70)