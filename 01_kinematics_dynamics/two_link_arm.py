"""2-Link planar manipulator Forward Kinematics & Jacobian example."""

import numpy as np


def forward_kinematics(q: np.ndarray, l1: float = 1.0, l2: float = 1.0) -> np.ndarray:
    """Compute end-effector (x, y) position for a 2-link planar arm."""
    q1, q2 = q[0], q[1]
    x = l1 * np.cos(q1) + l2 * np.cos(q1 + q2)
    y = l1 * np.sin(q1) + l2 * np.sin(q1 + q2)
    return np.array([x, y])


def jacobian(q: np.ndarray, l1: float = 1.0, l2: float = 1.0) -> np.ndarray:
    """Compute 2x2 analytical Jacobian J(q)."""
    q1, q2 = q[0], q[1]
    s1, c1 = np.sin(q1), np.cos(q1)
    s12, c12 = np.sin(q1 + q2), np.cos(q1 + q2)
    return np.array([
        [-l1 * s1 - l2 * s12, -l2 * s12],
        [l1 * c1 + l2 * c12, l2 * c12],
    ])


if __name__ == "__main__":
    q_init = np.array([np.deg2rad(30.0), np.deg2rad(45.0)])
    ee_pos = forward_kinematics(q_init)
    jac = jacobian(q_init)
    print(f"Joint angles (rad): {q_init}")
    print(f"End-effector (x, y): {ee_pos}")
    print(f"Jacobian:\n{jac}")
