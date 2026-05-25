"""
Environment requirements: matplotlib, numpy, scipy
"""

"""Part I: Sequence Control"""

control = [
    "plot_zgp_phase_matching"
]

"""Part II: Parameter Setting"""

setting = {
    "pump wavelength um": 2.063,
    "theta range deg": [50, 58],
    "theta points": 1000,
    "guess signal wavelength um": 2.779,

    "figure size": [8, 6],
    "x label": "Phase Matching Angle (degrees)",
    "y label": "Wavelength (μm)",
    "y scale": [0, None],

    "show reference lines": True,
    "reference lines": [
        {
            "theta": 51.63,
            "text": ["θ = 51.63°", "λ = 2.78 μm", "λ = 8 μm"],
            "x offset": 0.10,
            "y offsets from top": [10, 8, 2.2]
        }
    ],
}

"""Part III: Main Function"""

import numpy as np
import matplotlib.pyplot as plt

from util.phase_matching import scan_phase_matching

def plot_zgp_phase_matching(setting):

    """
    Calculate and plot ZGP phase matching tuning curve.
    """
    lambda_pump = setting["pump wavelength um"]
    theta_min, theta_max = setting["theta range deg"]
    theta_points = setting["theta points"]
    guess_signal = setting["guess signal wavelength um"]

    theta_deg_range = np.linspace(theta_min, theta_max, theta_points)

    lambda_s_arr, lambda_i_arr = scan_phase_matching(
        lambda_pump=lambda_pump,
        theta_deg_range=theta_deg_range,
        guess_signal=guess_signal
    )

    plt.figure(figsize=setting["figure size"])
    plt.plot(theta_deg_range, lambda_s_arr, "b-", linewidth=2, label="Signal (e)")
    plt.plot(theta_deg_range, lambda_i_arr, "r-", linewidth=2, label="Idler (e)")

    plt.xlabel(setting["x label"], fontsize=12)
    plt.ylabel(setting["y label"], fontsize=12)
    plt.legend(fontsize=11)
    plt.grid(True, linestyle="--", alpha=0.7)

    y_min, y_max = setting["y scale"]
    plt.ylim(bottom=y_min, top=y_max)

    if setting["show reference lines"]:
        for ref in setting["reference lines"]:
            theta_ref = ref["theta"]
            plt.axvline(
                x=theta_ref,
                color="gray",
                linestyle="--",
                linewidth=1.5,
                alpha=0.7
            )

            y_top = plt.ylim()[1]
            for text, y_offset in zip(ref["text"], ref["y offsets from top"]):
                plt.text(
                    theta_ref + ref.get("x offset", 0.1),
                    y_top - y_offset,
                    text,
                    fontsize=12,
                    color="gray",
                    alpha=1
                )

    plt.tight_layout()
    plt.show()

def main():

    if "plot_zgp_phase_matching" in control:
        plot_zgp_phase_matching(setting)

if __name__ == "__main__":
    main()