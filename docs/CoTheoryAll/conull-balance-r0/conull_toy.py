"""CoNull balance R0: two-level toy model of a metastable vacuum.

States: |F> false (metastable) vacuum, |T> true (lower) vacuum.
|T> leaks irreversibly at rate gamma (a nucleated bubble never comes back).
Tunnelling amplitude Delta couples them. The bias eps(t) between them is either
  legacy:  eps(t) = eps0                      (a fixed, one-way tilt)
  CoNull:  eps(t) = A cos(omega t)            (tilt and its inversion, mean zero)

    H(t) = [[ eps(t)/2,  Delta/2           ],
            [ Delta/2,  -eps(t)/2 - i g/2  ]]

Decay rate Gamma of the false vacuum is read off the one-period Floquet propagator.
Prediction (high frequency, Delta_eff << gamma << omega):
    Gamma_CoNull ~ (Delta * J0(A/omega))**2 / gamma
which vanishes at zeros of the Bessel function J0 (A/omega = 2.405, 5.520, ...):
coherent destruction of tunnelling (Grossmann, Dittrich, Jung, Hanggi 1991).

Usage: python conull_toy.py [OUTDIR]   (numpy, scipy, matplotlib)
"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from scipy.special import j0

DELTA, GAMMA, OMEGA = 0.05, 1.0, 20.0
STEPS = 400  # per drive period


def floquet_rate(eps_fn, period):
    dt = period / STEPS
    U = np.eye(2, dtype=complex)
    for k in range(STEPS):
        e = eps_fn((k + 0.5) * dt)
        H = np.array([[e / 2, DELTA / 2], [DELTA / 2, -e / 2 - 0.5j * GAMMA]], dtype=complex)
        U = expm(-1j * H * dt) @ U
    lam = np.linalg.eigvals(U)
    lam_slow = lam[np.argmax(np.abs(lam))]          # longest-lived mode ~ |F>
    return -2 * np.log(np.abs(lam_slow)) / period   # population decay rate


def main(out):
    out = Path(out)
    T = 2 * np.pi / OMEGA
    static0 = floquet_rate(lambda t: 0.0, T)
    eps0 = 2.0
    static_tilt = floquet_rate(lambda t: eps0, T)
    xs = np.linspace(0.0, 8.0, 161)
    driven = np.array([floquet_rate(lambda t, a=x * OMEGA: a * np.cos(OMEGA * t), T) for x in xs])
    theory = (DELTA * j0(xs)) ** 2 / GAMMA
    zero1 = 2.404825557695773
    at_zero = floquet_rate(lambda t: zero1 * OMEGA * np.cos(OMEGA * t), T)
    res = {
        "params": {"Delta": DELTA, "gamma": GAMMA, "omega": OMEGA, "steps_per_period": STEPS},
        "legacy_static_untilted_rate": static0,
        "legacy_static_tilted_rate": {"eps0": eps0, "rate": static_tilt},
        "conull_rate_at_first_J0_zero": {"A_over_omega": zero1, "rate": at_zero},
        "suppression_vs_untilted": static0 / at_zero,
        "max_rel_error_vs_J0_formula_away_from_zeros": float(np.max(np.abs(driven - theory)[np.abs(j0(xs)) > 0.2] / theory[np.abs(j0(xs)) > 0.2])),
        "mean_rate_over_A_over_omega_0_to_8": float(driven.mean()),
    }
    (out / "conull_toy_results.json").write_text(json.dumps(res, indent=2) + "\n")
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7, 4.2), dpi=150)
    ax.semilogy(xs, driven, color="#2b6cb0", lw=2, label="CoNull: oscillating tilt, mean zero (simulated)")
    ax.semilogy(xs, np.maximum(theory, 1e-12), color="#2b2118", lw=1, ls="--", label=r"theory  $\Delta^2 J_0(A/\omega)^2/\gamma$")
    ax.axhline(static0, color="#c05621", lw=1.5, label="legacy: fixed vacuum, no drive")
    ax.set_xlabel(r"drive strength $A/\omega$")
    ax.set_ylabel(r"false-vacuum decay rate $\Gamma$")
    ax.set_ylim(1e-9, 1e-2)
    ax.legend(frameon=False, fontsize=8, loc="lower left")
    ax.set_title("Toy model: decay is suppressed where the inversion balances exactly", fontsize=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(out / "conull_toy_decay.png")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
