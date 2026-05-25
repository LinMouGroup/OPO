"""
ZGP crystal Sellmeier equations.
"""

import numpy as np

"""
Ordinary ray Sellmeier coefficients
"""
A_o = 8.0409
B1_o = 1.68625
C1_o = 0.40824
B2_o = 1.288
C2_o = 611.05

"""
Extraordinary ray Sellmeier coefficients
"""
A_e = 8.0929
B1_e = 1.8649
C1_e = 0.41468
B2_e = 0.84052
C2_e = 452.05

def n_o_sq(lambda_um):

    """
    Ordinary refractive index squared.
    """
    lam2 = np.asarray(lambda_um) ** 2
    term1 = B1_o * lam2 / (lam2 - C1_o)
    term2 = B2_o * lam2 / (lam2 - C2_o)
    return A_o + term1 + term2

def n_e_sq(lambda_um):

    """
    Principal extraordinary refractive index squared.
    """
    lam2 = np.asarray(lambda_um) ** 2
    term1 = B1_e * lam2 / (lam2 - C1_e)
    term2 = B2_e * lam2 / (lam2 - C2_e)
    return A_e + term1 + term2

def n_o(lambda_um):

    """
    Ordinary refractive index.
    """
    return np.sqrt(n_o_sq(lambda_um))

def n_e_main(lambda_um):

    """
    Principal extraordinary refractive index.
    """
    return np.sqrt(n_e_sq(lambda_um))

def n_e_theta(lambda_um, theta_deg):

    """
    Effective extraordinary refractive index at phase matching angle theta.
    1 / n_e(theta)^2 = cos(theta)^2 / n_o^2 + sin(theta)^2 / n_e^2
    """
    theta_rad = np.deg2rad(theta_deg)
    no = n_o(lambda_um)
    ne = n_e_main(lambda_um)

    inv_n2 = (np.cos(theta_rad) ** 2) / (no ** 2) + (np.sin(theta_rad) ** 2) / (ne ** 2)
    return 1.0 / np.sqrt(inv_n2)
