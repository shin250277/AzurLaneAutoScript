"""KR trims the header-covered first recipe row, so bottom starts at y~220 with 3 rows."""
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from module.island_handler.recipe import IslandRecipe


def grid(y, rows):
    return SimpleNamespace(origin=(181, y), grid_shape=(1, rows), buttons=[None] * rows)


class KrRecipeBottomTest(unittest.TestCase):
    def at_bottom(self, server, g):
        ui = SimpleNamespace(recipe_grid=g, _recipe_list_is_short=lambda _: False)
        with patch('module.island_handler.recipe.server.server', server):
            return IslandRecipe.recipe_at_bottom(ui)

    def test_kr_trimmed_bottom(self):
        self.assertTrue(self.at_bottom('kr', grid(220, 3)))
        self.assertTrue(self.at_bottom('kr', grid(219, 3)))

    def test_kr_middle_page_is_not_bottom(self):
        self.assertFalse(self.at_bottom('kr', grid(135, 3)))
        self.assertFalse(self.at_bottom('kr', grid(220, 2)))

    def test_single_recipe_on_light_panel_is_short(self):
        # KR's Korean OCR defaults to a white letter; the light panel must not count as a title
        import numpy as np
        from module.base.button import ButtonGrid
        from module.base.base import ModuleBase
        from module.island_handler.recipe import RECIPE_GRID_TOP_ORIGIN, RECIPE_SIZE
        image = np.full((720, 1280, 3), (237, 225, 232), dtype=np.uint8)
        ui = SimpleNamespace(device=SimpleNamespace(image=image))
        ui.image_color_count = lambda *a, **kw: ModuleBase.image_color_count(ui, *a, **kw)
        ui.image_crop = lambda *a, **kw: ModuleBase.image_crop(ui, *a, **kw)
        g = ButtonGrid(origin=RECIPE_GRID_TOP_ORIGIN, delta=(0, 149), button_shape=RECIPE_SIZE,
                       grid_shape=(1, 1), name='RECIPE_GRID')
        with patch('module.island_handler.recipe.server.server', 'kr'):
            self.assertTrue(IslandRecipe._recipe_list_is_short(ui, g))

    def test_other_servers_unchanged(self):
        self.assertFalse(self.at_bottom('cn', grid(220, 3)))
        self.assertTrue(self.at_bottom('cn', grid(71, 4)))


if __name__ == '__main__':
    unittest.main()
