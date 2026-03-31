import pandas as pd


def analyze_data(price_history: list) -> dict:
    """
    Analyse une liste de prix Bitcoin et retourne une décision de trading.

    Paramètres :
        price_history (list) : Liste de prix Bitcoin (float ou int)

    Retourne :
        dict avec :
            - "current_price" : le dernier prix enregistré
            - "average"       : la moyenne calculée avec Pandas
            - "decision"      : "BUY", "SELL" ou "HOLD"
    """

    # --- Étape 1 : Transformer la liste en DataFrame Pandas ---
    if not price_history:
        return {
            "current_price": None,
            "average": None,
            "decision": "HOLD",
            "message": "Aucun prix disponible."
        }

    df = pd.DataFrame(price_history, columns=["price"])

    # --- Étape 2 : Calculer la moyenne ---
    average = df["price"].mean()

    # --- Étape 3 : Récupérer le prix actuel (dernier élément de la liste) ---
    current_price = df["price"].iloc[-1]

    # --- Étape 4 : Logique BUY / SELL / HOLD ---
    if len(price_history) <= 1:
        decision = "HOLD"
    elif current_price < average:
        decision = "BUY"
    elif current_price > average:
        decision = "SELL"
    else:
        decision = "HOLD"

    return {
        "current_price": round(float(current_price), 2),
        "average": round(float(average), 2),
        "decision": decision
    }


# --- Étape 5 : TEST --- À lancer directement : python processor.py ---
if __name__ == "__main__":
    # Fausse liste de prix pour tester
    test_prices = [50000, 51000, 49000, 48500]

    result = analyze_data(test_prices)

    print("=" * 40)
    print("   📊 ANALYSE BITCOIN - Groupe III")
    print("=" * 40)
    print(f"  Prix actuel  : ${result['current_price']:,.2f}")
    print(f"  Moyenne      : ${result['average']:,.2f}")
    print(f"  Décision     : {result['decision']}")
    print("=" * 40)