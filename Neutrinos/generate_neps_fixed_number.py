"""Finite triangular quadrature for fixed-number NEPS heating and cooling."""

import struct
import numpy as np
from scipy.optimize import brentq

import generate_reference as ref


class FiniteTriangle(ref.Triangular):
    """Integrate 0 < E < E' < 54 T with open Gauss-Legendre nodes."""

    def __init__(self, order):
        x, w = np.polynomial.legendre.leggauss(order)
        x, w = (x + 1) / 2, w / 2
        self.hi = np.repeat(54 * x, order)
        self.lo = self.hi * np.tile(x, order)
        self.d = self.hi - self.lo
        jacobian = 54 * self.hi
        self.w0 = np.outer(w, w).ravel() * jacobian * self.lo**2 * self.hi**2
        self.w = self.w0 * self.d
        self.eta_e = None


def energy_ratio(theta):
    eta = ref.eta_current(0., theta)
    return theta**4 * ref.fdi(3, eta) / ref.fdi(3, 0.)


def generate():
    rules = [FiniteTriangle(order) for order in (48, 80, 112)]
    rows = []
    for species, flavor in enumerate(("nue", "anue", "nux")):
        ref.flavor, ref.species = flavor, species
        for ratio in (0.9, 1., 1.1):
            theta = 1. if ratio == 1. else brentq(
                lambda t: energy_ratio(t) - ratio, 0.8, 1.3, xtol=1.e-14)
            rates = np.array([rule.value(2., 0., theta)[:2] for rule in rules])
            print(flavor, ratio, "lambda/s", rates[:, 0] * ref.A * ref.K * 5**5)
            np.testing.assert_allclose(rates[:2], [rates[2], rates[2]], rtol=1.e-6)
            for temp in (5., 5. * 65 / 64):
                scale = (4 if species == 2 else 1) * ref.A * (temp * ref.LENGTH_NM)**3
                n = scale * ref.fdi(2, 0.)
                target = scale * temp * ref.fdi(3, 0.) * ref.MEV_ERG / ref.E0_ERG
                lam, drag = rates[2] * ref.A * ref.K * temp**5 * ref.CGS_T
                rows.append((species, temp, 2., n, ratio * target, lam, drag, target))
    with (ref.BUILD / "neps_fixed_number_reference.bin").open("xb") as out:
        out.write(struct.pack("<8sQ", b"GHLNFN02", len(rows) // 2))
        for row in rows:
            out.write(struct.pack("<Q7d", *row))


if __name__ == "__main__":
    generate()
