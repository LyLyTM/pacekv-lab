"""Census chinh xac bang Fraction cho headline cua PaceKV (arXiv:2612.44317).

Abstract (Ouyang, Chen, Ding, Fu, Zhu, Liang; nop 28/12/2026) bao:
- PaceKV-D giam LPIPS 56.4-62.8% so voi XQuant-2 o cung peak cache,
  tren ba backbone (khong ten, khong LPIPS tuyet doi, khong n).
- PaceKV-C dung it hon 67.4-83.1% peak cache so voi VAR-Q-6, dong thoi
  PSNR cao hon 4.07-5.18 dB (khong PSNR/cache tuyet doi, khong n).
- Tren Self Forcing, tri hoan luong tu 4-bit o cung peak cache giam
  LPIPS toi tham chieu BF16 43.8% tren 84 frame ca hai lich cung doc
  lich su 4-bit (khong tong so frame, khong so video/prompt).
Module nay chi lam so hoc tren cac headline do; khong chay he goc.
"""
from fractions import Fraction

F = Fraction

LPIPS_CUT_LO = F(564, 1000)   # 56.4%
LPIPS_CUT_HI = F(628, 1000)   # 62.8%
CACHE_CUT_LO = F(674, 1000)   # 67.4%
CACHE_CUT_HI = F(831, 1000)   # 83.1%
PSNR_GAIN_LO = F(407, 100)    # 4.07 dB
PSNR_GAIN_HI = F(518, 100)    # 5.18 dB
DELAY_CUT = F(438, 1000)      # 43.8% tren 84 frame
DELAY_FRAMES = 84
N_BACKBONES = 3


def remaining(cut):
    """Phan con lai sau khi giam `cut` (ti le)."""
    return 1 - cut


def undo_markup(cut):
    """Baseline cao hon phuong phap bao nhieu % tuong doi (dao nguoc)."""
    return 1 / remaining(cut) - 1


def absolute_after(base, cut):
    """Gia tri tuyet doi sau khi giam, cho base minh hoa."""
    return base * remaining(cut)


def cut_vs_stronger_baseline(cut, baseline_ratio):
    """Muc giam con lai neu baseline manh hon: LPIPS baseline moi =
    baseline_ratio x LPIPS baseline goc. Am nghia la thua."""
    return 1 - remaining(cut) / baseline_ratio


def cache_ratio(cut):
    """Peak cache baseline / peak cache phuong phap (lan)."""
    return 1 / remaining(cut)


def effective_bits(base_bits, cut):
    """Bit/phan tu tuong duong minh hoa neu so phan tu khong doi."""
    return base_bits * remaining(cut)


def mse_ratio_from_db(db_gain):
    """Ti le MSE suy ra tu gain PSNR (dB): 10^(-dB/10). Float vi luy thua."""
    return 10 ** (-float(db_gain) / 10)


def window_weighted_cut(total_frames, cut=DELAY_CUT, window=DELAY_FRAMES):
    """Muc giam trung binh toan video neu ngoai cua so 84 frame gain = 0
    va LPIPS nen moi frame bang nhau (minh hoa trong so frame)."""
    if total_frames < window:
        raise ValueError("total_frames phai >= cua so 84 frame")
    return cut * window / total_frames


def range_mean_bounds(lo, hi, n=N_BACKBONES):
    """Trung binh cua n gia tri trong [lo, hi] khi hai dau mut dat duoc:
    chan duoi (lo*(n-1)+hi)/n, chan tren (lo+hi*(n-1))/n."""
    return (lo * (n - 1) + hi) / n, (lo + hi * (n - 1)) / n


def paired_n_for_diff(diff, sd_diff, z=F(196, 100)):
    """n ghep cap toi thieu de tach chenh lech tuyet doi `diff` voi do
    lech chuan chenh lech `sd_diff` o z cho truoc: (z*sd/diff)^2."""
    return (z * sd_diff / diff) ** 2
