import numpy as np

def basic_broadcast():
    a = np.array([1, 2, 3])
    b = 5

    result = a + b
    print("Broadcast scalar to array:")
    print(result)


def row_broadcast():
    a = np.array([[1, 2, 3],
                  [4, 5, 6]])

    b = np.array([10, 20, 30])

    result = a + b
    print("\nRow broadcasting:")
    print(result)


def column_broadcast():
    a = np.array([[1, 2, 3],
                  [4, 5, 6]])

    b = np.array([[10],
                  [20]])

    result = a + b
    print("\nColumn broadcasting:")
    print(result)


def different_dimension():
    a = np.array([1, 2, 3])
    b = np.array([[10],
                  [20],
                  [30]])

    result = a + b
    print("\nDifferent dimension broadcasting:")
    print(result)


if __name__ == "__main__":
    basic_broadcast()
    row_broadcast()
    column_broadcast()
    different_dimension()