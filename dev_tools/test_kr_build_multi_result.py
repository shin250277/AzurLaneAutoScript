"""KR six-ship build results show the same title ~110px higher."""
import unittest

import numpy as np

from module.base.utils import load_image
from module.gacha.gacha_reward import KR_BUILD_GET_SHIP


class KrBuildMultiResultTest(unittest.TestCase):
    def test_raised_title_matches_and_click_follows(self):
        image = load_image(KR_BUILD_GET_SHIP.file)
        raised = np.zeros_like(image)
        raised[:-110] = image[110:]
        self.assertTrue(KR_BUILD_GET_SHIP.match(raised, offset=(3, 120), similarity=0.72))
        self.assertEqual(KR_BUILD_GET_SHIP.button[1], 500 - 110)
        self.assertFalse(KR_BUILD_GET_SHIP.match(np.zeros_like(image), offset=(3, 120), similarity=0.72))


if __name__ == '__main__':
    unittest.main()
