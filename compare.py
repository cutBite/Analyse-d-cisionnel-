"""
Script de comparaison entre les differentes methodes
Compare Force Brute, Programmation Dynamique et Algorithme Glouton
"""

import csv
import time
from itertools import combinations

def lire_actions(fichier):
    """Lit le fichier CSV et retourne la liste des actions"""
    actions = []
    
    with open(fichier, newline="", encoding="latin-1") as f:
        reader = csv.reader(f, delimiter=";")
        next(reader)
        
        for ligne in reader:
            if len(ligne) < 3:
                continue
            
            try:
                if "Action-" in ligne[0]:
                    nom = ligne[0].strip()
                    prix = float(ligne[1])
                    profit_pct = float(ligne[2].replace("%", "").strip())
                else:
                    nom = ligne[0].strip()
                    prix = float(ligne[1])
                    profit_pct = float(ligne[2].strip())
                
                if prix <= 0:
                    continue
                
                action = {
                    "nom": nom,
                    "prix": int(prix),
                    "profit_pct": profit_pct,
                    "profit": prix * (profit_pct / 100)
                }
                actions.append(action)
            except:
                continue
    
    return actions


def force_brute(actions, budget_max):
    """Solution par force brute"""
    meilleure_combo = []
    meilleur_profit = 0
    meilleur_cout = 0
    
    for taille in range(1, len(actions) + 1):
        for combo in combinations(actions, taille):
            cout_total = sum(a["prix"] for a in combo)
            profit_total = sum(a["profit"] for a in combo)
            
            if cout_total <= budget_max and profit_total > meilleur_profit:
                meilleure_combo = combo
                meilleur_profit = profit_total
                meilleur_cout = cout_total
    
    return list(meilleure_combo), meilleur_cout, meilleur_profit


def programmation_dynamique(actions, budget_max):
    """Solution par programmation dynamique"""
    n = len(actions)
    budget_max = int(budget_max)
    
    dp = [[0.0 for _ in range(budget_max + 1)] for _ in range(2)]
    
    for i in range(1, n + 1):
        current = i % 2
        previous = 1 - current
        prix = actions[i-1]["prix"]
        profit = actions[i-1]["profit"]
        
        for w in range(budget_max + 1):
            dp[current][w] = dp[previous][w]
            if w >= prix:
                dp[current][w] = max(dp[current][w], dp[previous][w - prix] + profit)
    
    actions_selectionnees = []
    w = budget_max
    profit_total = dp[n % 2][w]
    
    for i in range(n, 0, -1):
        current = i % 2
        previous = 1 - current
        prix = actions[i-1]["prix"]
        
        if w >= prix and abs(dp[current][w] - (dp[previous][w - prix] + actions[i-1]["profit"])) < 0.01:
            actions_selectionnees.append(actions[i-1])
            w -= prix
    
    cout_total = sum(a["prix"] for a in actions_selectionnees)
    return actions_selectionnees, cout_total, profit_total


def algorithme_glouton(actions, budget_max):
    """Solution gloutonne"""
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


def comparer_methodes(fichier, budget_max):
    """Compare toutes les methodes sur un fichier"""
    print("="*80)
    print(f"COMPARAISON DES METHODES - {fichier}")
    print("="*80)
    
    # Lecture des donnees
    print(f"\nLecture de {fichier}...")
    actions = lire_actions(fichier)
    print(f"OK - {len(actions)} actions chargees\n")
    
    resultats = {}
    
    # Force Brute (seulement si moins de 25 actions)
    if len(actions) <= 25:
        print("1. Force Brute...")
        debut = time.time()
        fb_actions, fb_cout, fb_profit = force_brute(actions, budget_max)
        fb_temps = time.time() - debut
        
        resultats["Force Brute"] = {
            "nb_actions": len(fb_actions),
            "cout": fb_cout,
            "profit": fb_profit,
            "temps": fb_temps,
            "rentabilite": (fb_profit / fb_cout * 100) if fb_cout > 0 else 0
        }
        print(f"   Termine en {fb_temps:.4f}s - Profit: {fb_profit:,.2f} F CFA")
    else:
        print("1. Force Brute: IGNORE (trop d'actions, prendrait des heures)")
        resultats["Force Brute"] = None
    
    # Programmation Dynamique
    print("\n2. Programmation Dynamique...")
    debut = time.time()
    dp_actions, dp_cout, dp_profit = programmation_dynamique(actions, budget_max)
    dp_temps = time.time() - debut
    
    resultats["Programmation Dynamique"] = {
        "nb_actions": len(dp_actions),
        "cout": dp_cout,
        "profit": dp_profit,
        "temps": dp_temps,
        "rentabilite": (dp_profit / dp_cout * 100) if dp_cout > 0 else 0
    }
    print(f"   Termine en {dp_temps:.4f}s - Profit: {dp_profit:,.2f} F CFA")
    
    # Algorithme Glouton
    print("\n3. Algorithme Glouton...")
    debut = time.time()
    gl_actions, gl_cout, gl_profit = algorithme_glouton(actions, budget_max)
    gl_temps = time.time() - debut
    
    resultats["Algorithme Glouton"] = {
        "nb_actions": len(gl_actions),
        "cout": gl_cout,
        "profit": gl_profit,
        "temps": gl_temps,
        "rentabilite": (gl_profit / gl_cout * 100) if gl_cout > 0 else 0
    }
    print(f"   Termine en {gl_temps:.4f}s - Profit: {gl_profit:,.2f} F CFA")
    
    return resultats


def afficher_tableau_comparatif(resultats, fichier):
    """Affiche un tableau comparatif des resultats"""
    print("\n" + "="*80)
    print("TABLEAU COMPARATIF")
    print("="*80)
    
    # En-tete
    print(f"\n{'Methode':<25} {'Actions':<10} {'Cout (F CFA)':<18} {'Profit (F CFA)':<18} {'Temps (s)':<12}")
    print("-"*80)
    
    # Lignes
    for methode, data in resultats.items():
        if data is None:
            print(f"{methode:<25} {'N/A':<10} {'N/A':<18} {'N/A':<18} {'N/A':<12}")
        else:
            print(f"{methode:<25} {data['nb_actions']:<10} {data['cout']:>15,.2f}   "
                  f"{data['profit']:>15,.2f}   {data['temps']:>10.6f}")
    
    print("-"*80)
    
    # Analyse comparative
    print("\n" + "="*80)
    print("ANALYSE COMPARATIVE")
    print("="*80)
    
    dp_data = resultats["Programmation Dynamique"]
    gl_data = resultats["Algorithme Glouton"]
    fb_data = resultats.get("Force Brute")
    
    # Precision du glouton
    precision = (gl_data["profit"] / dp_data["profit"] * 100) if dp_data["profit"] > 0 else 0
    print(f"\nPrecision Glouton vs Prog. Dynamique: {precision:.2f}%")
    print(f"Difference de profit: {abs(dp_data['profit'] - gl_data['profit']):,.2f} F CFA")
    
    # Vitesse
    if dp_data["temps"] > 0:
        acceleration = gl_data["temps"] / dp_data["temps"]
        if acceleration < 1:
            print(f"Vitesse Glouton: {1/acceleration:.2f}x plus rapide que Prog. Dynamique")
        else:
            print(f"Vitesse Glouton: {acceleration:.2f}x plus lent que Prog. Dynamique")
    
    # Comparaison avec force brute
    if fb_data:
        print(f"\nForce Brute vs Prog. Dynamique:")
        print(f"  - Meme resultat optimal: {abs(fb_data['profit'] - dp_data['profit']) < 1}")
        print(f"  - Gain de temps: {fb_data['temps']/dp_data['temps']:.2f}x plus rapide")
    
    print("\n" + "="*80)


def generer_rapport(resultats_par_fichier):
    """Genere un rapport complet dans un fichier texte"""
    with open("rapport_comparaison.txt", "w", encoding="utf-8") as f:
        f.write("="*80 + "\n")
        f.write("RAPPORT DE COMPARAISON DES METHODES D'OPTIMISATION\n")
        f.write("="*80 + "\n\n")
        f.write("Budget maximum: 500,000 F CFA\n")
        f.write("Date: " + time.strftime("%d/%m/%Y %H:%M:%S") + "\n\n")
        
        for fichier, resultats in resultats_par_fichier.items():
            f.write("\n" + "-"*80 + "\n")
            f.write(f"FICHIER: {fichier}\n")
            f.write("-"*80 + "\n\n")
            
            for methode, data in resultats.items():
                if data:
                    f.write(f"{methode}:\n")
                    f.write(f"  - Actions selectionnees: {data['nb_actions']}\n")
                    f.write(f"  - Cout total: {data['cout']:,.2f} F CFA\n")
                    f.write(f"  - Profit total: {data['profit']:,.2f} F CFA\n")
                    f.write(f"  - Rentabilite: {data['rentabilite']:.2f}%\n")
                    f.write(f"  - Temps d'execution: {data['temps']:.6f} secondes\n\n")
        
        f.write("\n" + "="*80 + "\n")
        f.write("ANALYSE DE COMPLEXITE\n")
        f.write("="*80 + "\n\n")
        
        f.write("1. Force Brute:\n")
        f.write("   Complexite temporelle: O(2^n)\n")
        f.write("   Complexite spatiale: O(n)\n")
        f.write("   Avantages: Solution optimale garantie\n")
        f.write("   Inconvenients: Impossible pour n > 25\n\n")
        
        f.write("2. Programmation Dynamique:\n")
        f.write("   Complexite temporelle: O(n x Budget)\n")
        f.write("   Complexite spatiale: O(Budget)\n")
        f.write("   Avantages: Solution optimale, temps polynomial\n")
        f.write("   Inconvenients: Memoire proportionnelle au budget\n\n")
        
        f.write("3. Algorithme Glouton:\n")
        f.write("   Complexite temporelle: O(n log n)\n")
        f.write("   Complexite spatiale: O(n)\n")
        f.write("   Avantages: Tres rapide\n")
        f.write("   Inconvenients: Solution approximative (non optimale)\n")
    
    print("\nRapport sauvegarde dans: rapport_comparaison.txt")


# PROGRAMME PRINCIPAL
if __name__ == "__main__":
    BUDGET_MAX = 500000
    
    print("="*80)
    print("SCRIPT DE COMPARAISON DES METHODES")
    print("="*80)
    
    # Fichiers a tester
    fichiers = ["data_test.csv"]
    
    print("\nVoulez-vous aussi tester les grands datasets? (oui/non)")
    print("ATTENTION: Les datasets de 1000 actions prendront plusieurs secondes")
    choix = input("Choix: ").strip().lower()
    
    if choix == "oui":
        fichiers.extend(["dataset1_Python+P3.csv", "dataset2_Python+P3.csv"])
    
    resultats_par_fichier = {}
    
    # Tester chaque fichier
    for fichier in fichiers:
        try:
            resultats = comparer_methodes(fichier, BUDGET_MAX)
            afficher_tableau_comparatif(resultats, fichier)
            resultats_par_fichier[fichier] = resultats
        except FileNotFoundError:
            print(f"\nERREUR: Fichier {fichier} non trouve")
        except Exception as e:
            print(f"\nERREUR lors du traitement de {fichier}: {e}")
    
    # Generer le rapport
    if resultats_par_fichier:
        generer_rapport(resultats_par_fichier)
    
    print("\n" + "="*80)
    print("COMPARAISON TERMINEE")
    print("="*80)
    print("\nFichiers generes:")
    print("  - rapport_comparaison.txt")