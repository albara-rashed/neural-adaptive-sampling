import unittest
from analyze import read, compare, gain

class Results(unittest.TestCase):
    def test_cases(self):
        data = read()
        self.assertEqual(set(data),{2,*range(7,17)})
        for r in data.values():
            for method in ("uniform","network"):
                self.assertGreaterEqual(r[method+"_rmse"],r[method+"_mae"])
    def test_report(self):
        data = read()
        for name,wins in [("mae",2),("rmse",4)]:
            self.assertEqual(compare(data,name)[3],wins)
        self.assertAlmostEqual(gain(data[2]["uniform_rmse"],data[2]["network_rmse"]),17.38,places=2)
