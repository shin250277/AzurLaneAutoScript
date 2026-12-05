"""KR shop must not treat the light shop background as GET_SHIP."""
import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from module.shop.base import ShopBase


class KrShopObstructTest(unittest.TestCase):
    def make(self, card):
        shop = SimpleNamespace(config=SimpleNamespace(SERVER='kr'), device=Mock(),
                               appear=Mock(return_value=False),
                               handle_popup_confirm=Mock(return_value=False),
                               ui_handle_kr_ship_card=Mock(return_value=card))
        return shop

    def test_kr_ignores_get_ship_patch(self):
        shop = self.make(card=False)
        shop.appear.side_effect = lambda b, **kw: b.name == 'GET_SHIP'
        self.assertFalse(ShopBase.shop_obstruct_handle(shop))
        shop.device.click.assert_not_called()

    def test_kr_ship_card_is_dismissed(self):
        self.assertTrue(ShopBase.shop_obstruct_handle(self.make(card=True)))


if __name__ == '__main__':
    unittest.main()
