# Generalization

## The idea in my own words
Generalization is how well a model performs on new data it has never seen,
not just on the data it learned from. A good model learns the real pattern.
A bad one memorizes the training data, so it looks perfect on practice
questions but fails on the real test.

Story: a student who memorizes 10 practice answers scores 100% on practice
but fails the real test with new questions. A student who learns the method
does well on both.

## Key terms
- Training data: the data the model learns from (practice questions).
- Test data: new data held back to check the model (the real test).
- Noise: random messiness in real data that is not part of the true pattern.
- Underfitting: the model is too simple. High error on training AND test data.
- Good fit: the model learns the pattern and ignores noise. Low error on both.
- Overfitting: the model memorizes training data, including noise. Very low
  training error but high test error.

## Experiment
Fit polynomials of degree 1 to 9 to noisy wave-shaped data (12 training points,
100 test points) and compare the training error with the test error.

| Degree | Train error | Test error | What it means |
|---|---|---|---|
| 1 | 0.225 | 0.217 | Underfitting |
| 2 | 0.224 | 0.215 | Underfitting |
| 3 | 0.029 | 0.042 | Best fit (lowest test error) |
| 4 | 0.024 | 0.047 | Starting to memorize |
| 5 | 0.009 | 0.047 | Starting to memorize |
| 6 | 0.008 | 0.049 | Starting to memorize |
| 7 | 0.001 | 0.063 | Overfitting |
| 8 | 0.000 | 0.064 | Overfitting |
| 9 | 0.000 | 0.062 | Overfitting |

## What the experiment showed
- Training error only goes down as the model gets more complex.
- Test error goes down, then goes back up.
- Degree 9 has 0.000 training error but a worse test error (0.062) than
  degree 3 (0.042). A perfect training score does not mean the model learned.
- The best model is where the test error is lowest, not the training error.

## Ways to reduce overfitting (to learn next)
- Get more training data
- Use a simpler model
- Regularization
- Cross-validation
- Early stopping

## Questions I still have
-
