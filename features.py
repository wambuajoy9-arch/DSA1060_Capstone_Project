TYPES = ["CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"]

def make_features(d):
    X = d[["amount", "oldbalanceOrg", "oldbalanceDest"]].copy()
    X["amount_to_balance"] = d["amount"] / (d["oldbalanceOrg"] + 1)
    X["drains_account"]    = ((d["amount"] >= d["oldbalanceOrg"]) & (d["oldbalanceOrg"] > 0)).astype(int)
    X["orig_balance_zero"] = (d["oldbalanceOrg"] == 0).astype(int)
    X["dest_balance_zero"] = (d["oldbalanceDest"] == 0).astype(int)
    for t in TYPES:
        X[f"type_{t}"] = (d["type"] == t).astype(int)
    return X
