import numpy as np

def predict_data(df, feature_columns, model, scaler):

    X_scaled = scaler.transform(df[feature_columns]) #標準化
    predictions = model.predict(X_scaled) #判定
    scores = model.decision_function(X_scaled)  #判定スコアの計算
    df["prediction"] = predictions
    df["判定"] = np.where(
        predictions == 1,
        "正常",
        "異常"
    )
    df["decision_score"] = scores

    # 🟡 判定スコアの確認
    print(f"🟡 スコア最小値: {scores.min():.6f}")
    print(f"🟡 スコア最大値: {scores.max():.6f}")
    print(f"🟡 スコア平均値: {scores.mean():.6f}")

    return df