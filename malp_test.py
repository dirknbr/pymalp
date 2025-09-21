import unittest
import pandas as pd
from malp import *

class TestModel(unittest.TestCase):
  def test_ccc(self):
    x = np.arange(1, 6)
    y = np.array(([2, 3.1, 4.1, 5.1, 6.1]))
    corr = ccc(x, y)
    self.assertAlmostEqual(corr, 0.813791795714557, 2)

  def test_malp(self):
    x = np.arange(1, 6)
    y = np.array(([2, 3.1, 4.1, 5.1, 6.1]))
    data = pd.DataFrame({'y': y, 'x': x})
    model = malp('y ~ x', data)
    pred = np.array(predict(model, data))
    plot(model)
    plt.savefig('temp.png')    
    self.assertAlmostEqual(model['gamma'], 0.999807821656724, 2)
    self.assertAlmostEqual(model['coef'][0], 1.0194, 3)
    self.assertAlmostEqual(model['coef'][1], 1.0202, 3)
    self.assertAlmostEqual(pred[0], 2.03960788082291)
    self.assertAlmostEqual(pred[-1], 6.1203921191771)
    # 0.SE 0.053686, 0.016716
    summary(model)
    se = model['se']
    self.assertAlmostEqual(se[0], .053686, 2)
    self.assertAlmostEqual(se[1], .016716, 2)



if __name__ == '__main__':
  unittest.main()