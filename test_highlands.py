import unittest
import pos_logic as pos

class TestHighlandsPOS(unittest.TestCase):

    def test_calculate_total(self):
        mock_order = [
            {"code": "P1", "quantity": 2},  
            {"code": "F1", "quantity": 1},  
        ]
        result = pos.calculate_total(mock_order)
        self.assertEqual(result, 125000)

    def test_invalid_quantity(self):
        pos.current_order.clear()
        with self.assertRaises(pos.InvalidQuantityError):
            pos.add_to_order("P1", "-1")

if __name__ == "__main__":
    unittest.main()