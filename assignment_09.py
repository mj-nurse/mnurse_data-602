# Marlon Nurse
# Assignment 9
# DATA 602 - Advanced Programming Techniques

# Core
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Machine Learning
from sklearn import datasets as ds
from sklearn import linear_model as lm
from sklearn.neighbors import KNeighborsClassifier as KNN
from sklearn.model_selection import train_test_split as tts


# Load datasets
iris = ds.load_iris()
boston = ds.fetch_openml(name="boston", version=1, as_frame=False)



# Q1 - Iris Dataset
# Return the first five rows as a DataFrame and a separate
# Python list containing the target names.


def q1():
    df = pd.DataFrame(iris.data, columns=iris.feature_names)
    target_names = iris.target_names.tolist()

    return df.head(5), target_names



# Q2 - KNN Classification
# Fit a KNN model with five neighbors and return the predicted
# target names for the new observations.


def q2(new_observations):
    X = iris.data
    y = iris.target

    knn = KNN(n_neighbors=5)
    knn.fit(X, y)

    predictions = knn.predict(np.atleast_2d(new_observations))

    return iris.target_names[predictions].tolist()



# Q3 - KNN Model Accuracy
# Split the dataset using the split parameter and train
# a KNN model using the specified number of neighbors.
# Return the accuracy score using the testing data.


def q3(split, neighbors):
    X = iris.data
    y = iris.target

    X_train, X_test, y_train, y_test = tts(
        X,
        y,
        test_size=split,
        random_state=42,
        stratify=y
    )

    knn = KNN(n_neighbors=neighbors)
    knn.fit(X_train, y_train)

    accuracy = knn.score(X_test, y_test)

    return accuracy


# Q4 - Overfitting and Underfitting Curves
# Calculate training and testing accuracy for KNN models
# with neighbor values ranging from 1 to 30.
# Plot both accuracy curves.


def q4():
    X = iris.data
    y = iris.target

    X_train, X_test, y_train, y_test = tts(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    neighbors = range(1, 31)
    train_accuracies = []
    test_accuracies = []

    # Calculate training and testing accuracy
    for k in neighbors:
        knn = KNN(n_neighbors=k)
        knn.fit(X_train, y_train)

        train_accuracies.append(knn.score(X_train, y_train))
        test_accuracies.append(knn.score(X_test, y_test))

    # Plot the accuracy curves
    plt.figure(figsize=(10, 6))

    plt.plot(
        neighbors,
        train_accuracies,
        label="Training Accuracy"
    )

    plt.plot(
        neighbors,
        test_accuracies,
        label="Testing Accuracy"
    )

    plt.title("KNN: Overfitting and Underfitting")
    plt.xlabel("Number of Neighbors (k)")
    plt.ylabel("Accuracy Score")
    plt.xticks(range(1, 31))
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()



# test 


if __name__ == "__main__":

    # Question 1
    print("\nQuestion 1")
    df, target_names = q1()

    print(df)
    print("\nTarget Names:", target_names)

    # Question 2
    print("\nQuestion 2")

    new_observations = [
        [5.1, 3.5, 1.4, 0.2],
        [6.0, 2.9, 4.5, 1.5],
        [6.5, 3.0, 5.8, 2.2]
    ]

    print("Predictions:", q2(new_observations))

    # Question 3
    print("\nQuestion 3")

    accuracy = q3(0.2, 5)
    print("Accuracy:", accuracy)
    print(f"Accuracy Percentage: {accuracy:.2%}")

    # Question 4
    print("\nQuestion 4")

    q4()
