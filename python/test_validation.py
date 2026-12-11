import unittest
from validation import check_sequence,check_fault
from watchdog import Watchdog
from idle import IdleDomain
from multicore import ThermalNetwork
from budget import PowerWindow,allocate_budget
from events import event_energy
class Test(unittest.TestCase):
    def test_coverage(self):self.assertEqual(len(check_sequence()),16);self.assertTrue(check_fault(.7,4))
    def test_timeout(self):
        w=Watchdog(2);self.assertFalse(w.tick(True));self.assertTrue(w.tick(True));self.assertFalse(w.tick(True,True))
    def test_retention(self):
        d=IdleDomain();d.register=42;d.enter(True);self.assertTrue(d.valid());d.wake()
        for _ in range(3):d.tick();self.assertTrue(d.valid())
        self.assertEqual(d.register,42)
    def test_coupling(self):
        n=ThermalNetwork(2);n.step([50,0],1);self.assertGreater(n.step([50,0],1)[1],25)
    def test_budget(self):self.assertEqual(allocate_budget([40,60],50),[20,30]);self.assertEqual(PowerWindow().update(10),10)
    def test_events(self):self.assertAlmostEqual(event_energy({"alu":100})["alu"],300e-12)
if __name__=="__main__":unittest.main()
