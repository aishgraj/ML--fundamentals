# Linear regression: notes (2026-12-21)

## Concepts
- Regression predicts a continuous number (e.g. salary). Classification predicts a category.
- Linear regression fits a line: y_hat = b0 + b1*x. Slope = change in y per unit of x. Intercept = prediction at x = 0.
- Least squares picks the line with the smallest sum of squared residuals (residual = actual - predicted).
- Correlation is not causation. Corr = 0.9987 shows association only.

## Metrics
- MSE: average squared error (dollars squared).
- RMSE: sqrt(MSE), in dollars, a typical miss. Result: about $1,790.
- R2: error compared with always predicting the mean. Result: 0.997. It is NOT accuracy.
- Always evaluate on the test set, real values first: mean_squared_error(y_test, y_pred).

## Workflow
1. Build the DataFrame and explore it: head, shape, info, describe, isnull, duplicated, corr, scatterplot.
2. X = df[["experience"]] (2D, shape (20, 1)); y = df["salary"] (1D, shape (20,)).
3. train_test_split(X, y, test_size=0.25, random_state=42): 15 train, 5 test, no stratify for regression.
4. model.fit(X_train, y_train) on training data only. Learned: salary = 30,350 + 5,053 * experience.
5. model.predict(X_test); compare with y_test using .values to avoid index misalignment.
6. Residual plot: random scatter around zero is healthy.

## Pitfalls
- Single brackets give a Series; double brackets give a DataFrame.
- Never fit on test data.
- Only 5 test rows makes the metrics unstable, and perfectly linear synthetic data flatters them.

## Setup lessons (Mac)
- pip refuses installs outside a virtual environment: source ~/Desktop/myenv/bin/activate first.
- Keep the Jupyter terminal open; use a second tab for other commands.
- Git: git add, git commit -m "...", git push.

## Self-check
1. Why is X 2D but y 1D?
2. Why fit on training data only?
3. Why is R2 = 0.997 not "99.7% accuracy"?
