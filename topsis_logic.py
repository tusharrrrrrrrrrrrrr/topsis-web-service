import pandas as pd
import numpy as np


def run_topsis(df, weights, impacts):
    if df.shape[1] < 3:
        raise ValueError("Input file must contain at least three columns")

    criteria_df = df.iloc[:, 1:]

    if not np.all(criteria_df.apply(lambda x: pd.to_numeric(x, errors="coerce")).notnull()):
        raise ValueError("Criteria columns must contain numeric values only")

    matrix = criteria_df.values.astype(float)

    if len(weights) != matrix.shape[1]:
        raise ValueError("Number of weights must match number of criteria")

    if len(impacts) != matrix.shape[1]:
        raise ValueError("Number of impacts must match number of criteria")

    for i in impacts:
        if i not in ["+", "-"]:
            raise ValueError("Impacts must be + or -")

    norm = matrix / np.sqrt((matrix ** 2).sum(axis=0))
    weights = np.array(weights) / sum(weights)
    weighted = norm * weights

    ideal_best, ideal_worst = [], []

    for j in range(weighted.shape[1]):
        if impacts[j] == "+":
            ideal_best.append(weighted[:, j].max())
            ideal_worst.append(weighted[:, j].min())
        else:
            ideal_best.append(weighted[:, j].min())
            ideal_worst.append(weighted[:, j].max())

    ideal_best = np.array(ideal_best)
    ideal_worst = np.array(ideal_worst)

    dist_best = np.sqrt(((weighted - ideal_best) ** 2).sum(axis=1))
    dist_worst = np.sqrt(((weighted - ideal_worst) ** 2).sum(axis=1))

    scores = dist_worst / (dist_best + dist_worst)

    df["Topsis Score"] = scores
    df["Rank"] = df["Topsis Score"].rank(ascending=False, method="dense").astype(int)

    return df
