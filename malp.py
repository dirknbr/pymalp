
# https://github.com/pchausse/malp/blob/main/R/malp.R

import numpy as np
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt
from scipy.stats import t

def malp(formula, data):
  yvar = formula.split('~')[0].strip()
  Y = data[yvar]
  muY = np.mean(Y)
  fit = smf.ols(formula, data).fit()
  gamma = np.corrcoef(Y, fit.predict())[0, 1]
  alpha1 = (1 - 1 / gamma) * muY + fit.params.iloc[0] / gamma
  alpha2 = fit.params.iloc[1] / gamma
  return dict(coef=[alpha1, alpha2], gamma=gamma, lm=fit, varY=np.var(Y), muY=muY, data=data, formula=formula, yvar=yvar)

def ccc(x, y):
  sx, sy = np.std(x, ddof=1), np.std(y, ddof=1)
  return 2 * np.corrcoef(x, y)[0, 1] * sx * sy / (sx ** 2 + sy ** 2 + (np.mean(x) - np.mean(y)) ** 2)

def predict(object, newdata=None):
  xvar = object['formula'].split('~')[1].strip()
  if newdata is None:
    pr2 = object['coef'][0] + object['coef'][1] * object['data'][xvar]
  else:
    pr2 = object['coef'][0] + object['coef'][1] * newdata[xvar]
  return pr2

def plot(object):
  yhat = predict(object)
  y = object['data'][object['yvar']]
  plt.scatter(y, yhat, color='r')
  # add dashed 45 degree line
  line_range = [y.min(), y.max()]
  plt.plot(line_range, line_range, linestyle='--')
  plt.xlabel('y')
  plt.ylabel('yhat')

def boot(object, bse=100):
  # bootstrap with resampling with replacement
  coef_matrix = np.zeros((bse, 2))
  i = 0
  while i < bse:
    data_new = object['data'].sample(frac=1, replace=True)
    fit = malp(object['formula'], data_new)
    if sum(np.isnan(fit['coef'])) == 0:
      coef_matrix[i, :] = fit['coef']
      i += 1
  return coef_matrix.std(axis=0, ddof=1)

def summary(object, bse=100):
  xvar = object['formula'].split('~')[1]
  coef = np.round(object['coef'], 4)
  se = np.round(boot(object, bse), 4)
  tvalue = np.round(object['coef'] / se, 4)
  df = len(object['data']) - 2
  pvalue = np.round(t.sf(abs(tvalue), df), 4) # 2 tailed
  object['se'] = se
  object['CCC'] = ccc(object['data'][object['yvar']], predict(object))
  print('Estimate  Std. Error  t value  Pr(>|t|)') 
  print('(Intercept)', coef[0], se[0], tvalue[0], pvalue[0])
  print(xvar, '    ', coef[1], se[1], tvalue[1], pvalue[1])
  print('CCC', object['CCC'])





