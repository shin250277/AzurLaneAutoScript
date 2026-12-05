"""KR restaurant start label shifts when the auto-select button is hidden."""
import unittest
from types import SimpleNamespace

from module.island_handler.restaurant import IslandRestaurant


class KrRestaurantStartOffsetTest(unittest.TestCase):
    def offset(self, server, dx):
        ui = SimpleNamespace(config=SimpleNamespace(SERVER=server), _restaurant_offset_x=dx)
        ui._restaurant_offset = IslandRestaurant._restaurant_offset.fget(ui)
        return IslandRestaurant._restaurant_start_offset.fget(ui)

    def test_kr_covers_hidden_auto_select(self):
        left, _, right, _ = self.offset('kr', 150)
        self.assertTrue(left <= 150 + 28 <= right)   # event layout, observed 12/05
        left, _, right, _ = self.offset('kr', 0)
        self.assertTrue(left <= -121 <= right and left <= 0 <= right)

    def test_other_servers_unchanged(self):
        self.assertEqual(self.offset('cn', 150), (130, -20, 170, 20))


if __name__ == '__main__':
    unittest.main()
