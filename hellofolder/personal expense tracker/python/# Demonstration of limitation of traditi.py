# Demonstration of limitation of traditional ML with noisy data

import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# Load the Iris dataset
data = load_iris()
X = data.data
y = data.target

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Train a traditional ML model (KNN)
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)

# Evaluate the model on clean test data
y_pred = model.predict(X_test)
clean_accuracy = accuracy_score(y_test, y_pred)
print("Accuracy on clean data:", clean_accuracy)

# Add Gaussian noise to the test data
noise = np.random.normal(0, 0.8, X_test.shape)
X_test_noisy = X_test + noise

# Evaluate the model on noisy data
y_pred_noisy = model.predict(X_test_noisy)
noisy_accuracy = accuracy_score(y_test, y_pred_noisy)
print("Accuracy on noisy data:", noisy_accuracy)

# Show performance drop
print("Performance drop due to noise:", clean_accuracy - noisy_accuracy)