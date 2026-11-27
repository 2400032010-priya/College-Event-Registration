
import unittest
from event import register


class TestEvent(unittest.TestCase):

    def test_registration(self):
        self.assertEqual(register(5), "Registration Successful")

    def test_full_seats(self):
        self.assertEqual(register(0), "Seats Full")


if __name__ == "__main__":
    unittest.main()
