# Maximum Agreement Linear Predictor

This is a Python implementation of

https://github.com/pchausse/malp/blob/main/R/malp.R

I have simplified this quite a bit and a few bits are missing.

`model = malp('y ~ x', data)`

will estimate the model, you can then make predictions

`predict(model)`

or use summary(), or plot()

It only allows one independent variable and the SE is calculated via bootstrap.

The unit tests compare against R output.

## References

Kim, Taeho, George Luta, Matteo Bottai, Pierre Chausse, Gheorghe Doros, and Edsel A. Pena. 2023. “Maximum Agreement Linear Prediction via the Concordance Correlation Coefficient.” https://arxiv.org/abs/2304.04221.

