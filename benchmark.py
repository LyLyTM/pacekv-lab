"""In cac bang census cho pacekv-lab (so minh hoa ghi ro)."""
from fractions import Fraction as F

import pacekv_lab as p


def pct(x, digits=2):
    return f"{float(x) * 100:.{digits}f}%"


print("== 1. LPIPS PaceKV-D vs XQuant-2 (cung peak cache, 3 backbone) ==")
for cut in (p.LPIPS_CUT_LO, p.LPIPS_CUT_HI):
    print(f"giam {pct(cut,1)}: con lai {pct(p.remaining(cut),1)}, "
          f"XQuant-2 cao hon tuong doi {pct(p.undo_markup(cut))}")
for base in (F(5, 100), F(1, 10), F(1, 5), F(2, 5)):
    print(f"  LPIPS XQuant-2 minh hoa {float(base):.2f} -> PaceKV-D "
          f"{float(p.absolute_after(base, p.LPIPS_CUT_HI)):.4f}-"
          f"{float(p.absolute_after(base, p.LPIPS_CUT_LO)):.4f} "
          f"(tiet kiem tuyet doi {float(base*p.LPIPS_CUT_LO):.4f}-"
          f"{float(base*p.LPIPS_CUT_HI):.4f})")
lo, hi = p.range_mean_bounds(p.LPIPS_CUT_LO, p.LPIPS_CUT_HI)
print(f"  trung binh 3 backbone bi chan [{pct(lo)}; {pct(hi)}], "
      "dau mut khong gan backbone nao")

print("== 2. Baseline manh hon XQuant-2 ==")
for ratio in (F(9, 10), F(4, 5), F(3, 5), F(1, 2)):
    print(f"  baseline LPIPS = {float(ratio):.2f}x XQuant-2: muc giam con "
          f"{pct(p.cut_vs_stronger_baseline(p.LPIPS_CUT_LO, ratio))}-"
          f"{pct(p.cut_vs_stronger_baseline(p.LPIPS_CUT_HI, ratio))}")

print("== 3. Peak cache PaceKV-C vs VAR-Q-6 ==")
for cut in (p.CACHE_CUT_LO, p.CACHE_CUT_HI):
    print(f"it hon {pct(cut,1)}: con lai {pct(p.remaining(cut),1)}, "
          f"cache baseline gap {float(p.cache_ratio(cut)):.2f}x, "
          f"bit/phan tu tuong duong minh hoa (nen 6 bit) "
          f"{float(p.effective_bits(6, cut)):.3f}")
lo, hi = p.range_mean_bounds(p.CACHE_CUT_LO, p.CACHE_CUT_HI)
print(f"  trung binh 3 backbone bi chan [{pct(lo)}; {pct(hi)}]")

print("== 4. PSNR +4.07-5.18 dB = MSE con bao nhieu ==")
for db in (p.PSNR_GAIN_LO, p.PSNR_GAIN_HI):
    r = p.mse_ratio_from_db(db)
    print(f"  +{float(db):.2f} dB -> MSE con {r*100:.2f}% (giam {(1-r)*100:.2f}%)")
for base in (20, 25, 30):
    print(f"  PSNR VAR-Q-6 minh hoa {base} dB -> PaceKV-C "
          f"{base+float(p.PSNR_GAIN_LO):.2f}-{base+float(p.PSNR_GAIN_HI):.2f} dB")

print("== 5. Tri hoan 4-bit: -43.8% LPIPS tren cua so 84 frame ==")
print(f"con lai {pct(p.remaining(p.DELAY_CUT),1)} trong cua so")
for total in (84, 126, 168, 252, 336):
    print(f"  tong {total} frame, ngoai cua so gain 0 (minh hoa): "
          f"toan video {pct(p.window_weighted_cut(total))}")

print("== 6. n ghep cap de tach chenh LPIPS (z=1.96) ==")
for base in (F(1, 10), F(1, 5)):
    diff = base * p.LPIPS_CUT_LO
    for sd in (F(5, 100), F(1, 10), F(1, 5)):
        print(f"  nen {float(base):.2f}, chenh {float(diff):.4f}, "
              f"sd chenh {float(sd):.2f}: n ~ {float(p.paired_n_for_diff(diff, sd)):.1f}")
