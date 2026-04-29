"""
Shipco Transport Canada -- Shipment Volume & On-Time Delivery Analytics
Chart Type: A -- Shipment Volume & OTD
Seed: 1194 | Run: 33 | Application #: 338
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1194)
months = np.arange(1, 25)
base_vol = 530; slope = 2.8
volume = base_vol + slope * months + rng.normal(0, 17, 24)
volume = np.clip(volume.astype(int), 500, 630)
base_otd = 91.8
otd = base_otd + rng.normal(0, 0.52, 24)
otd = np.clip(otd, 89.0, 94.5)
otd[7] -= 1.15; otd[19] -= 1.0
peak_v_idx = int(np.argmax(volume))
peak_o_idx = int(np.argmax(otd))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
for ax in (ax1, ax2): ax.set_facecolor("white")
xlabels = [f"M{i}" for i in range(1, 25)]

ax1.bar(months, volume, color=TEAL, alpha=0.85, width=0.7)
ax1.set_title("Monthly Shipment Volume -- Shipco Transport Canada", fontsize=9.8, color=NAVY, fontweight="bold")
ax1.set_xlabel("Month", fontsize=8); ax1.set_ylabel("Shipment Units", fontsize=8)
ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7)
ax1.annotate(f"Peak: M{peak_v_idx+1}\n{volume[peak_v_idx]} units",
    xy=(peak_v_idx+1, volume[peak_v_idx]), xytext=(peak_v_idx+1-3, volume[peak_v_idx]+12),
    fontsize=7, color=AMBER, arrowprops=dict(arrowstyle="-", color=AMBER))

ax2.plot(months, otd, color=NAVY, linewidth=2, marker='o', markersize=3)
ax2.axhline(base_otd, color=SLATE, linestyle='--', linewidth=1, label=f"Base OTD {base_otd}%")
ax2.set_title("On-Time Delivery Rate -- 24 Month Trend", fontsize=10, color=NAVY, fontweight="bold")
ax2.set_xlabel("Month", fontsize=8); ax2.set_ylabel("OTD Rate (%)", fontsize=8)
ax2.set_xticks(months[::2]); ax2.set_xticklabels(xlabels[::2], fontsize=7)
ax2.legend(fontsize=7)
ax2.annotate(f"M{peak_o_idx+1}: {otd[peak_o_idx]:.2f}%",
    xy=(peak_o_idx+1, otd[peak_o_idx]), xytext=(peak_o_idx+1+1.5, otd[peak_o_idx]+0.25),
    fontsize=7, color=TEAL)

fig.tight_layout(pad=1.5)
fig.savefig("chart_p1.png", dpi=150, bbox_inches='tight')
plt.close(fig)
print(f"chart_p1.png saved | Volume range {volume.min()}..{volume.max()} | Peak M{peak_v_idx+1}={volume[peak_v_idx]}")
print(f"OTD base={base_otd}% | Peak M{peak_o_idx+1}={otd[peak_o_idx]:.2f}% | Dip M8={otd[7]:.2f}% M20={otd[19]:.2f}%")
