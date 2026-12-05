"""KR recipe amount stops at the game's cap instead of clicking for 30 seconds."""
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from module.island_handler.recipe import IslandRecipe


class KrRecipeAmountCapTest(unittest.TestCase):
    def run_set(self, reads, target):
        reads = iter(reads)
        ui = SimpleNamespace(config=SimpleNamespace(SERVER='kr'), device=SimpleNamespace(image=None),
                             is_in_recipe_menu=lambda: True, appear_then_click=Mock(),
                             loop=lambda **kw: iter(range(50)))
        with patch('module.island_handler.recipe.ISLAND_RECIPE_AMOUNT_OCR',
                   SimpleNamespace(ocr=lambda image: next(reads))):
            return IslandRecipe.set_recipe_batch_count(ui, target), ui

    def test_cap_is_reported(self):
        ok, ui = self.run_set([1, 2, 2, 2, 2], 8)
        self.assertFalse(ok)
        self.assertEqual(ui.kr_recipe_amount_cap, 2)

    def test_reaching_target_has_no_cap(self):
        ok, ui = self.run_set([1, 2, 3], 3)
        self.assertTrue(ok)
        self.assertIsNone(ui.kr_recipe_amount_cap)

    def test_slow_ocr_does_not_report_cap_early(self):
        ok, ui = self.run_set([1, 1, 2, 3, 4], 4)
        self.assertTrue(ok)


if __name__ == '__main__':
    unittest.main()
