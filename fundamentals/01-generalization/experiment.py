import numpy as np

rng = np.random.default_rng(0)
x_train = np.linspace(-1, 1, 12)
y_train = np.sin(3 * x_train) + rng.normal(0, 0.2, 12)
x_test = np.linspace(-1, 1, 100)
y_test = np.sin(3 * x_test) + rng.normal(0, 0.2, 100)

for degree in range(1, 10):
    coeffs = np.polyfit(x_train, y_train, degree)
    train_err = np.mean((np.polyval(coeffs, x_train) - y_train) ** 2)
    test_err = np.mean((np.polyval(coeffs, x_test) - y_test) ** 2)
    print(f"degree {degree}: train error {train_err:.3f}, test error {test_err:.3f}")
    
