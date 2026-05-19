"""
Plot the default TBE spline from Controller_Spline_TBE (same parameters as __init__).
Run: python Spline_check.py          # saves default_spline.png
      python Spline_check.py --show  # also opens interactive window
"""

import argparse
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicHermiteSpline


def spline_generator(
    peak_time,
    rise_time,
    mid_time,
    mid_dur,
    peak_time_2,
    fall_time,
    gp_offset,
    peak_extension_torque,
    peak_flexion_torque,
    scale_factor=0.5,
    control_Hz=100,
):
    """Same logic as Spline_TBE.spline_generator in Controller_Spline_TBE.py."""
    spline_x = np.array(
        [
            peak_time - rise_time - gp_offset,
            peak_time - gp_offset,
            mid_time - mid_dur / 2 - gp_offset,
            mid_time + mid_dur / 2 - gp_offset,
            peak_time_2 - gp_offset,
            peak_time_2 + fall_time - gp_offset,
            100 + peak_time - rise_time - gp_offset,
        ]
    )
    spline_y = (
        np.array(
            [0.0, peak_extension_torque, 0.0, 0.0, peak_flexion_torque, 0.0, 0.0]
        )
        * scale_factor
    )
    spline_dydx = np.array([0, 0.0, 0.0, 0, 0.0, 0.0, 0])
    spline_profile = CubicHermiteSpline(
        spline_x, spline_y, spline_dydx, extrapolate="periodic"
    )
    gait_pct = np.linspace(0, 99, control_Hz)
    return gait_pct, spline_profile(gait_pct)


# Default params from Controller_Spline_TBE.__init__
DEFAULT_PARAMS = dict(
    peak_time=34,
    rise_time=18.8,
    mid_time=47.1,
    mid_dur=1.3,
    peak_time_2=82.2,
    fall_time=21.4,
    gp_offset=16,
    peak_extension_torque=-0.370,
    peak_flexion_torque=0.221,
)

BODY_MASS_KG = 74  # same as Main.py


def main():
    gait_pct, profile_norm = spline_generator(**DEFAULT_PARAMS)

    # Overground mode applies a circular shift (gc_offset = 50)
    gc_offset = 50
    profile_overground = np.r_[profile_norm[-(100 - gc_offset) :], profile_norm[:gc_offset]]

    profile_nm = profile_norm * BODY_MASS_KG

    fig, axes = plt.subplots(2, 1, figsize=(10, 7), sharex=True)

    axes[0].plot(gait_pct, profile_norm, "b-", lw=2, label="mocap (default)")
    axes[0].plot(gait_pct, profile_overground, "r--", lw=1.5, alpha=0.8, label="overground (shifted)")
    axes[0].axhline(0, color="k", lw=0.5, alpha=0.3)
    axes[0].set_ylabel("Torque (Nm / kg)")
    axes[0].set_title("Default spline — normalized (before × body mass)")
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(gait_pct, profile_nm, "b-", lw=2)
    axes[1].axhline(0, color="k", lw=0.5, alpha=0.3)
    axes[1].set_xlabel("Gait cycle (%)")
    axes[1].set_ylabel("Torque (Nm)")
    axes[1].set_title(f"Default spline × {BODY_MASS_KG} kg (as in control loop)")
    axes[1].grid(True, alpha=0.3)

    ext_peak = DEFAULT_PARAMS["peak_extension_torque"] * 0.5 * BODY_MASS_KG
    flex_peak = DEFAULT_PARAMS["peak_flexion_torque"] * 0.5 * BODY_MASS_KG
    axes[1].annotate(
        f"ext ≈ {ext_peak:.2f} Nm\nflex ≈ {flex_peak:.2f} Nm",
        xy=(0.02, 0.95),
        xycoords="axes fraction",
        va="top",
        fontsize=9,
        bbox=dict(boxstyle="round", facecolor="wheat", alpha=0.5),
    )

    plt.tight_layout()
    out_path = "default_spline.png"
    plt.savefig(out_path, dpi=150)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Plot default TBE spline profile")
    parser.add_argument("--show", action="store_true", help="Open interactive plot window")
    args = parser.parse_args()
    main()
    if args.show:
        plt.show()
