import unittest,math
from power import PowerModel
from thermal import Thermal
from dvfs import DVFS
from controller import Controller
class Test(unittest.TestCase):
    def test_power(self):
        p=PowerModel();self.assertEqual(p.evaluate(1,3,.5,40),(30,5));self.assertEqual(p.evaluate(1,3,.5,40,False),(0,5));self.assertEqual(p.evaluate(1,3,.5,40,power_on=False),(0,0))
    def test_thermal(self):self.assertAlmostEqual(Thermal().step(50,16),65-40/math.e)
    def test_sequence(self):
        d=DVFS();d.request(3);self.assertEqual((d.v,d.f),(1.15,1));d.tick();d.tick();self.assertTrue(d.valid());d.request(0);self.assertEqual((d.v,d.f),(1.15,1));d.tick();d.tick();self.assertEqual(d.v,.7)
    def test_hysteresis(self):
        c=Controller();self.assertEqual(c.choose(91,10,1,3),2);self.assertEqual(c.choose(85,10,1,2),1);self.assertEqual(c.choose(79,10,1,1),2)
if __name__=="__main__":unittest.main()
