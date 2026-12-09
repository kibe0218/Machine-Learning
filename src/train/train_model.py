import pandas as pd
import numpy as np

from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.svm import OneClassSVM

LOAD_FILE = "feature_data.csv"
MODEL_FILE = "ocsvm_model.joblib"
SCALER_FILE = "scaler.joblib"


def train_model(kernel, gamma, nu):

    print("🟡 データを標準化中...")
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    print("🟢 標準化完了")

    print("🟡 One-Class SVMを学習中...")
    model = OneClassSVM(
        kernel=kernel,
        gamma=gamma,
        nu=nu
    )
    model.fit(X_scaled)

    print("🟢 学習完了")

    return model, scaler


