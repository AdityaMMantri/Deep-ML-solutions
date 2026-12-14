import numpy as np

def pca(data: np.ndarray, k: int) -> np.ndarray:
    """
    Perform PCA and return the top k principal components.
    
    Args:
        data: Input array of shape (n_samples, n_features)
        k: Number of principal components to return
    
    Returns:
        Principal components of shape (n_features, k), rounded to 4 decimals.
        Each eigenvector's sign is fixed so its first non-zero element is positive.
    """
    data=np.asarray(data,dtype=float)
    mean=np.mean(data,axis=0)
    std=np.std(data,axis=0,ddof=1)
    std[std==0] = 1
    X = (data-mean)/std

    cov_matrix=np.cov(X,rowvar=False)
    eigenvalues, eigenvectors=np.linalg.eigh(cov_matrix)
    sorted_indices=np.argsort(eigenvalues)[::-1]
    components = eigenvectors[:, sorted_indices[:k]]
    for j in range(k):
        for i in range(components.shape[0]):
            if abs(components[i, j]) > 1e-10:
                if components[i, j] < 0:
                    components[:, j] *= -1
                break

    # Step 7: Round to 4 decimal places
    return np.round(components, 4)

