import unittest
from rent_system import find_rent_places
print("Zamiin marshrut daguu house:",find_rent_places("Ulaanbaatar", "Zavkhan"))

class TestRouteSearch(unittest.TestCase):

    def test_ub_to_zavkhan(self):
        result = find_rent_places("Ulaanbaatar", "Zavkhan")
        self.assertIsInstance(result, list)
        self.assertGreater(len(result), 0)
        self.assertIn("Kharkhorin Guest House", result)

    def test_invalid_city(self):
        with self.assertRaises(ValueError):
            find_rent_places("Mars", "Zavkhan")

if __name__ == "__main__":
    unittest.main()
