import unittest
from energy_market.models import PowerPlant, MeritOrderDispatcher


class TestMeritOrderDispatcher(unittest.TestCase):

    def setUp(self):
        """Create reusable test plants"""
        self.plant_a = PowerPlant("A", 100, 30)
        self.plant_b = PowerPlant("B", 100, 40)
        self.plant_c = PowerPlant("C", 100, 50)

        self.plants = [self.plant_a, self.plant_b, self.plant_c]

    def test_partial_dispatch(self):
        """Demand requires partial use of most expensive plant"""
        dispatcher = MeritOrderDispatcher(self.plants, 250)
        dispatch_plan, clearing_price = dispatcher.dispatch()

        self.assertEqual(dispatch_plan["A"], 100)
        self.assertEqual(dispatch_plan["B"], 100)
        self.assertEqual(dispatch_plan["C"], 50)
        self.assertEqual(clearing_price, 50)

    def test_low_demand(self):
        """Only cheapest plant should run"""
        dispatcher = MeritOrderDispatcher(self.plants, 50)
        dispatch_plan, clearing_price = dispatcher.dispatch()

        self.assertEqual(dispatch_plan["A"], 50)
        self.assertEqual(clearing_price, 30)
        self.assertNotIn("B", dispatch_plan or {})
        self.assertNotIn("C", dispatch_plan or {})

    def test_full_capacity_dispatch(self):
        """All plants run at full capacity"""
        dispatcher = MeritOrderDispatcher(self.plants, 300)
        dispatch_plan, clearing_price = dispatcher.dispatch()

        self.assertEqual(dispatch_plan["A"], 100)
        self.assertEqual(dispatch_plan["B"], 100)
        self.assertEqual(dispatch_plan["C"], 100)
        self.assertEqual(clearing_price, 50)

    def test_insufficient_capacity(self):
        """Demand exceeding total capacity should raise error"""
        dispatcher = MeritOrderDispatcher(self.plants, 350)

        with self.assertRaises(ValueError):
            dispatcher.dispatch()


if __name__ == "__main__":
    unittest.main()
