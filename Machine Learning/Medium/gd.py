import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    m = len(y)
    if method == "batch":
        for i in range(n_epochs):
            y_pred = X @ weights
            errors = y - y_pred
            gradient = -(2/m) * (X.T @ errors)
            weights-=learning_rate*gradient
        return weights
    elif method == "stochastic":
        for i in range(n_epochs):
            for i in range(len(X)):
                y_pred_i=X[i] @ weights
                errors_i = y[i] - y_pred_i
                gradient = -2 * (X[i].T * errors_i)
                weights -= learning_rate*gradient 
        return weights
    elif method == "mini_batch":
        for i in range(n_epochs):
            for i in range(0,m,batch_size):
                X_batch=X[i:i+batch_size]
                y_batch=y[i:i+batch_size]
                k=len(y_batch)
                y_pred = X_batch @ weights
                errors = y_batch - y_pred
                gradient = -(2/k) * (X_batch.T @ errors)
                weights-=learning_rate*gradient
        return weights
    else:
        raise ValueError("Invalid gradient descent method")

# Sample data
X = np.array([[1, 1], [2, 1], [3, 1], [4, 1]])
y = np.array([2, 3, 4, 5])

# Parameters
learning_rate = 0.01
n_epochs = 1000
batch_size = 2

# Initialize weights
weights = np.zeros(X.shape[1])

# Test Batch Gradient Descent
final_weights = gradient_descent(X, y, weights, learning_rate, n_epochs, method='batch')
print(np.round(final_weights, 4).tolist())
# Test Stochastic Gradient Descent
final_weights = gradient_descent(X, y, weights, learning_rate, n_epochs, method='stochastic')
print(np.round(final_weights, 4).tolist())
# Test Mini-Batch Gradient Descent
final_weights = gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size, method='mini_batch')
print(np.round(final_weights, 4).tolist())