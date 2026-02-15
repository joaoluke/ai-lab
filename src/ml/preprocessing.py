from sklearn.preprocessing import StandardScaler

def scale_data(X):
    """
    Padroniza os dados usando StandardScaler.
    """
    scaler = StandardScaler()
    return scaler.fit_transform(X)
