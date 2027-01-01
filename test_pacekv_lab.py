import unittest
from fractions import Fraction as F

import pacekv_lab as p


class TestPaceKV(unittest.TestCase):
    def test_lpips_remaining(self):
        self.assertEqual(p.remaining(p.LPIPS_CUT_LO), F(109, 250))   # 43.6%
        self.assertEqual(p.remaining(p.LPIPS_CUT_HI), F(93, 250))    # 37.2%

    def test_undo_markup(self):
        # XQuant-2 cao hon PaceKV-D 129.36% / 168.82% tuong doi
        self.assertEqual(p.undo_markup(p.LPIPS_CUT_LO), F(141, 109))
        self.assertEqual(p.undo_markup(p.LPIPS_CUT_HI), F(157, 93))

    def test_absolute_illustrative(self):
        self.assertEqual(p.absolute_after(F(1, 10), p.LPIPS_CUT_LO), F(109, 2500))
        self.assertEqual(p.absolute_after(F(2, 5), p.LPIPS_CUT_HI), F(93, 625))

    def test_stronger_baseline(self):
        # baseline manh hon (LPIPS 0.8x XQuant-2): muc giam con 45.5/53.5%
        self.assertEqual(p.cut_vs_stronger_baseline(p.LPIPS_CUT_LO, F(4, 5)), F(91, 200))
        self.assertEqual(p.cut_vs_stronger_baseline(p.LPIPS_CUT_HI, F(4, 5)), F(107, 200))
        # hoa von khi baseline = phan con lai cua PaceKV-D
        self.assertEqual(p.cut_vs_stronger_baseline(p.LPIPS_CUT_LO, F(109, 250)), 0)

    def test_cache_remaining_and_ratio(self):
        self.assertEqual(p.remaining(p.CACHE_CUT_LO), F(163, 500))  # 32.6%
        self.assertEqual(p.remaining(p.CACHE_CUT_HI), F(169, 1000))  # 16.9%
        self.assertEqual(p.cache_ratio(p.CACHE_CUT_LO), F(500, 163))
        self.assertEqual(p.cache_ratio(p.CACHE_CUT_HI), F(1000, 169))

    def test_effective_bits(self):
        # minh hoa: 6 bit/phan tu -> 1.956 / 1.014 bit tuong duong
        self.assertEqual(p.effective_bits(6, p.CACHE_CUT_LO), F(489, 250))
        self.assertEqual(p.effective_bits(6, p.CACHE_CUT_HI), F(507, 500))

    def test_mse_ratio(self):
        self.assertAlmostEqual(p.mse_ratio_from_db(p.PSNR_GAIN_LO), 0.3917, places=3)
        self.assertAlmostEqual(p.mse_ratio_from_db(p.PSNR_GAIN_HI), 0.3034, places=3)

    def test_delay_window(self):
        self.assertEqual(p.remaining(p.DELAY_CUT), F(281, 500))  # 56.2%
        self.assertEqual(p.window_weighted_cut(84), p.DELAY_CUT)
        self.assertEqual(p.window_weighted_cut(168), F(219, 1000))  # 21.9%
        self.assertEqual(p.window_weighted_cut(336), F(219, 2000))  # 10.95%
        with self.assertRaises(ValueError):
            p.window_weighted_cut(50)

    def test_range_mean_bounds(self):
        lo, hi = p.range_mean_bounds(p.LPIPS_CUT_LO, p.LPIPS_CUT_HI)
        self.assertEqual(lo, F(439, 750))   # 58.53%
        self.assertEqual(hi, F(455, 750))   # 60.67%
        lo, hi = p.range_mean_bounds(p.CACHE_CUT_LO, p.CACHE_CUT_HI)
        self.assertEqual(lo, F(2179, 3000))  # 72.63%
        self.assertEqual(hi, F(2336, 3000))  # 77.87%

    def test_paired_n(self):
        # chenh LPIPS tuyet doi 0.0564 (nen 0.1, dau thap), sd chenh 0.1
        n = p.paired_n_for_diff(F(564, 10000), F(1, 10))
        self.assertGreater(n, 12)
        self.assertLess(n, 13)
        # sd gap doi -> n gap bon
        n2 = p.paired_n_for_diff(F(564, 10000), F(1, 5))
        self.assertEqual(n2, 4 * n)


if __name__ == "__main__":
    unittest.main()
