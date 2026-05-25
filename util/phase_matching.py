"""
Phase matching solver for ZGP OPO.
Default model:
    Type-I phase matching: pump(o) -> signal(e) + idler(e)
    Energy conservation:
        1/lambda_p = 1/lambda_s + 1/lambda_i
    Momentum conservation:
        n_p(o)/lambda_p = n_s(e, theta)/lambda_s + n_i(e, theta)/lambda_i
"""

import numpy as np
from scipy.optimize import fsolve

from util.zgp_sellmeier import n_o, n_e_theta


def phase_match_eq(wavelengths, lambda_pump, theta_deg):

    """
    Nonlinear phase matching equations.
    """
    lambda_s, lambda_i = wavelengths

    f1 = 1.0 / lambda_pump - 1.0 / lambda_s - 1.0 / lambda_i

    n_pump = n_o(lambda_pump)
    n_s = n_e_theta(lambda_s, theta_deg)
    n_i = n_e_theta(lambda_i, theta_deg)

    f2 = n_pump / lambda_pump - n_s / lambda_s - n_i / lambda_i

    return [f1, f2]


def solve_wavelengths(lambda_pump, theta_deg, guess=(2.779, 8.0), energy_tol=1e-6):
    
    """
    Solve signal and idler wavelengths for a given pump wavelength and angle.
    """
    try:
        sol = fsolve(phase_match_eq, guess, args=(lambda_pump, theta_deg),maxfev = 5000)
    except Exception:
        return np.nan, np.nan

    lambda_s, lambda_i = sol

    if lambda_s <= 0 or lambda_i <= 0:
        return np.nan, np.nan

    if lambda_s > lambda_i:
        lambda_s, lambda_i = lambda_i, lambda_s

    energy_error = abs(1.0 / lambda_pump - 1.0 / lambda_s - 1.0 / lambda_i)
    if energy_error > energy_tol:
        return np.nan, np.nan

    return lambda_s, lambda_i


def scan_phase_matching(lambda_pump, theta_deg_range, guess_signal):

    """
    Scan phase matching wavelengths over angle range.
    """
    lambda_s_list = []
    lambda_i_list = []

    for theta in theta_deg_range:
        guess_idler = 1.0 / (1.0 / lambda_pump - 1.0 / guess_signal)
        lambda_s, lambda_i = solve_wavelengths(
            lambda_pump,
            theta,
            guess=(guess_signal, guess_idler)
        )
        lambda_s_list.append(lambda_s)
        lambda_i_list.append(lambda_i)

    return np.array(lambda_s_list), np.array(lambda_i_list)
