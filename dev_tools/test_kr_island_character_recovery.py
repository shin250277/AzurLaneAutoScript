"""Task changes may leave island selection without confirming a character."""
from types import SimpleNamespace
from unittest.mock import Mock
import unittest


class IslandCharacterRecoveryTest(unittest.TestCase):
    def test_recipe_back_is_handled_during_page_transition(self):
        from unittest.mock import patch
        from module.ui.ui import UI
        from module.ui.page import page_research
        ui = Mock()
        ui.config.SERVER = 'kr'
        ui.ui_page_appear.side_effect = [False, True]
        ui._handle_kr_registered_ship.return_value = False
        ui._handle_kr_island_character_back.return_value = True
        with patch('module.ui.ui.Page.iter_pages', return_value=[]), \
                patch('module.ui.ui.Page.init_connection', return_value=True):
            UI.ui_goto(ui, page_research)
        ui._handle_kr_island_character_back.assert_called_once_with()
        ui.ui_additional.assert_not_called()

    def test_restaurant_back_requires_title_and_arrow(self):
        from module.ui.ui import UI
        from module.island_handler.assets import ISLAND_RESTAURANT_CHECK
        from module.ui_white.assets import BACK_ARROW_WHITE
        for title, arrow in ((False, True), (True, False), (True, True)):
            ui = SimpleNamespace(config=SimpleNamespace(SERVER='kr'), device=Mock(),
                appear=lambda b, **kw: title if b is ISLAND_RESTAURANT_CHECK else (
                    arrow if b is BACK_ARROW_WHITE else False))
            self.assertEqual(UI._handle_kr_island_restaurant_back(ui), title and arrow)
            if title and arrow:
                ui.device.click.assert_called_once_with(BACK_ARROW_WHITE)
            else:
                ui.device.click.assert_not_called()

    def test_settlement_recovery_only_dismisses_result(self):
        from module.ui.ui import UI
        from module.island_handler.assets import ISLAND_RESTAURANT_RESULT
        from module.island.assets import ISLAND_CLICK_SAFE_AREA
        ui = SimpleNamespace(config=SimpleNamespace(SERVER='kr'), device=Mock(),
            appear=lambda b, **kw: b is ISLAND_RESTAURANT_RESULT)
        self.assertTrue(UI._handle_kr_island_restaurant_back(ui))
        ui.device.click.assert_called_once_with(ISLAND_CLICK_SAFE_AREA)

    def test_back_requires_both_title_and_arrow(self):
        from module.ui.ui import UI
        from module.island_handler.assets import ISLAND_DOCK_CHECK
        from module.ui_white.assets import BACK_ARROW_WHITE
        for title, arrow in ((False, True), (True, False), (True, True)):
            with self.subTest(title=title, arrow=arrow):
                ui = SimpleNamespace(config=SimpleNamespace(SERVER='kr'), device=Mock(),
                    appear=lambda b, **kw: title if b is ISLAND_DOCK_CHECK else (
                        arrow if b is BACK_ARROW_WHITE else False))
                self.assertEqual(UI._handle_kr_island_character_back(ui), title and arrow)
                if title and arrow:
                    ui.device.click.assert_called_once_with(BACK_ARROW_WHITE)
                else:
                    ui.device.click.assert_not_called()

    def test_other_servers_do_not_change_navigation(self):
        from module.ui.ui import UI
        self.assertFalse(UI._handle_kr_island_character_back(
            SimpleNamespace(config=SimpleNamespace(SERVER='jp'))))

    def test_recipe_recovery_never_starts_production(self):
        from module.ui.ui import UI
        from module.island_handler.assets import ISLAND_RECIPE_CHECK
        from module.ui_white.assets import BACK_ARROW_WHITE
        for title, arrow in ((False, True), (True, False), (True, True)):
            ui = SimpleNamespace(config=SimpleNamespace(SERVER='kr'), device=Mock(),
                appear=lambda b, **kw: title if b is ISLAND_RECIPE_CHECK else (
                    arrow if b is BACK_ARROW_WHITE else False))
            self.assertEqual(UI._handle_kr_island_character_back(ui), title and arrow)
            if title and arrow:
                ui.device.click.assert_called_once_with(BACK_ARROW_WHITE)
            else:
                ui.device.click.assert_not_called()


if __name__ == '__main__':
    unittest.main()
