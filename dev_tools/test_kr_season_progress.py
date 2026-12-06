import unittest
from unittest.mock import Mock
from types import SimpleNamespace
from dev_tools.test_kr_island_preflight import method


class SeasonProgressTest(unittest.TestCase):
    def run_pages(self, pages, server='kr', position=1.0):
        scroll = Mock()
        scroll.cal_position.return_value = position
        scroll.name = 'ISLAND_SEASON_TASK_SCROLL'
        if server == 'kr':
            # KR confirms the bottom with one more page that reveals nothing new
            pages = pages + [pages[-1]]
        bottom = len(pages) - (2 if server == 'kr' else 1)
        scroll.at_bottom.side_effect = lambda **kw: scroll.at_bottom.call_count > bottom
        ui = SimpleNamespace(config=SimpleNamespace(SERVER=server), device=Mock(),
                             image_crop=Mock(), task_names=pages[0],
                             season_task_grid=SimpleNamespace(buttons=[SimpleNamespace(area=())]))
        pending = iter(pages[1:])
        scroll.next_page.side_effect = lambda **kw: setattr(ui, 'task_names', next(pending))
        run = method('module/island/season_task.py', 'scan_all',
                     ISLAND_SEASON_TASK_SCROLL=scroll, del_cached_property=Mock(),
                     TEMPLATE_ISLAND_SEASON_TASK_OBTAINED=Mock(match=Mock(return_value=False)))
        run(ui)
        ui.device.test_scroll = scroll
        return ui.device

    def test_only_new_identified_page_removes_scroll_history(self):
        device = self.run_pages([[1], [1], [2]])
        self.assertEqual(device.click_record_remove.call_count, 2)
        device.click_record_remove.assert_called_with('ISLAND_SEASON_TASK_SCROLL')
        device.click_record_clear.assert_not_called()

    def test_other_servers_unchanged(self):
        self.run_pages([[1], [2]], 'jp').click_record_remove.assert_not_called()

    def test_korean_scroll_uses_overlapping_half_page(self):
        for server, expected in [('kr', 0.4), ('jp', 0.8)]:
            scroll = self.run_pages([[1], [2]], server).test_scroll
            self.assertEqual(scroll.next_page.call_args[1]['page'], expected)

    def test_korean_bottom_page_with_new_tasks_scrolls_once_more(self):
        scroll = self.run_pages([[1], [2]]).test_scroll
        self.assertEqual(scroll.next_page.call_count, 2)

    def test_korean_bottom_short_of_end_lands_on_true_end_once(self):
        scroll = self.run_pages([[1], [2]], position=0.95).test_scroll
        self.assertEqual(scroll.set_bottom.call_count, 1)
