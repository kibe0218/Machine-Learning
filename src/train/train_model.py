from sklearn.preprocessing import StandardScaler
from sklearn.svm import OneClassSVM

def train_model(columns, kernel, gamma, nu):

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(columns)

    model = OneClassSVM(
        kernel=kernel,
        gamma=gamma,
        nu=nu
    )
    model.fit(X_scaled)

    return model, scaler


