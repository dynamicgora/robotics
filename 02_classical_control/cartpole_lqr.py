"""Linearized Cart-Pole LQR simulation using SciPy."""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import solve_continuous_are


def compute_lqr_gain(
    A: np.ndarray, B: np.ndarray, Q: np.ndarray, R: np.ndarray
) -> np.ndarray:
    """Solve continuous-time Algebraic Riccati Equation for LQR gain K."""
    P = solve_continuous_are(A, B, Q, R)
    return np.linalg.solve(R, B.T @ P)


def main() -> None:
    # Physical parameters
    m_cart, m_pole, length, g = 1.0, 0.2, 0.5, 9.81

    # Linearized state-space around upright equilibrium x = [p, p_dot, theta, theta_dot]
    A = np.array([
        [0.0, 1.0, 0.0, 0.0],
        [0.0, 0.0, -m_pole * g / m_cart, 0.0],
        [0.0, 0.0, 0.0, 1.0],
        [0.0, 0.0, (m_cart + m_pole) * g / (m_cart * length), 0.0],
    ])
    B = np.array([[0.0], [1.0 / m_cart], [0.0], [-1.0 / (m_cart * length)]])

    Q = np.diag([1.0, 1.0, 10.0, 1.0])
    R = np.array([[0.1]])
    K = compute_lqr_gain(A, B, Q, R)

    def closed_loop(_t: float, x: np.ndarray) -> np.ndarray:
        u = -K @ x
        return A @ x + (B @ u).ravel()

    x0 = np.array([0.0, 0.0, np.deg2rad(10.0), 0.0])
    sol = solve_ivp(closed_loop, (0.0, 5.0), x0, max_step=0.02)
    print(f"LQR Gain K: {K}")
    print(f"Final state at t=5s: {sol.y[:, -1]}")


if __name__ == "__main__":
    main()
