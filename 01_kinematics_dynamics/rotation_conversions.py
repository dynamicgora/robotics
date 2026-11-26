"""Comprehensive 3D Rotation Representations & SO(3) Conversions in Python.

Covers:
1. SO(3) properties check (orthonormal columns & determinant +1)
2. Euler Angles (Intrinsic vs Extrinsic, ZYX / XYZ)
3. Axis-Angle & Rodrigues' Rotation Formula
4. Unit Quaternions (q = [w, x, y, z])
5. Swing-Twist Decomposition (q = q_swing * q_twist)
"""

from __future__ import annotations
import numpy as np


def skew(v: np.ndarray) -> np.ndarray:
    """Return 3x3 skew-symmetric matrix [v]_x for cross product."""
    vx, vy, vz = v[0], v[1], v[2]
    return np.array([
        [0.0, -vz, vy],
        [vz, 0.0, -vx],
        [-vy, vx, 0.0],
    ])


def verify_so3(R: np.ndarray, tol: float = 1e-6) -> dict[str, float | bool]:
    """Check if a 3x3 matrix belongs to SO(3): R^T R = I and det(R) = +1."""
    ortho_err = float(np.linalg.norm(R.T @ R - np.eye(3)))
    det_val = float(np.linalg.det(R))
    return {
        "is_so3": ortho_err < tol and abs(det_val - 1.0) < tol,
        "orthogonality_error": ortho_err,
        "determinant": det_val,
        "col1_dot_col2": float(np.dot(R[:, 0], R[:, 1])),
        "col2_dot_col3": float(np.dot(R[:, 1], R[:, 2])),
    }


def rodrigues(axis: np.ndarray, theta: float) -> np.ndarray:
    """Compute R in SO(3) from Axis-Angle (omega_hat, theta) via Rodrigues' formula.

    R = I + sin(theta) [omega_hat]_x + (1 - cos(theta)) [omega_hat]_x^2
    """
    omega_hat = np.asarray(axis, dtype=float)
    norm = np.linalg.norm(omega_hat)
    if norm < 1e-12 or abs(theta) < 1e-12:
        return np.eye(3)
    omega_hat = omega_hat / norm
    K = skew(omega_hat)
    return np.eye(3) + np.sin(theta) * K + (1.0 - np.cos(theta)) * (K @ K)


def matrix_to_axis_angle(R: np.ndarray) -> tuple[np.ndarray, float]:
    """Extract unit axis omega_hat and angle theta (rad) from R in SO(3)."""
    cos_theta = np.clip((np.trace(R) - 1.0) / 2.0, -1.0, 1.0)
    theta = float(np.arccos(cos_theta))
    if abs(theta) < 1e-8:
        return np.array([0.0, 0.0, 1.0]), 0.0
    omega = np.array([
        R[2, 1] - R[1, 2],
        R[0, 2] - R[2, 0],
        R[1, 0] - R[0, 1],
    ]) / (2.0 * np.sin(theta))
    return omega / np.linalg.norm(omega), theta


def euler_to_matrix(
    angles: tuple[float, float, float],
    order: str = "ZYX",
    intrinsic: bool = True,
) -> np.ndarray:
    """Convert 3 Euler angles (rad) to R in SO(3).

    - intrinsic=True (rotated body frame): post-multiply R = R_1 * R_2 * R_3
    - intrinsic=False (fixed world frame): pre-multiply  R = R_3 * R_2 * R_1
    """
    axis_map = {
        "X": np.array([1.0, 0.0, 0.0]),
        "Y": np.array([0.0, 1.0, 0.0]),
        "Z": np.array([0.0, 0.0, 1.0]),
    }
    R = np.eye(3)
    for axis_char, ang in zip(order.upper(), angles):
        R_i = rodrigues(axis_map[axis_char], ang)
        R = (R @ R_i) if intrinsic else (R_i @ R)
    return R


def axis_angle_to_quat(axis: np.ndarray, theta: float) -> np.ndarray:
    """Convert Axis-Angle to unit quaternion q = [w, x, y, z]."""
    axis = np.asarray(axis, dtype=float)
    norm = np.linalg.norm(axis)
    if norm < 1e-12:
        return np.array([1.0, 0.0, 0.0, 0.0])
    u = axis / norm
    half = 0.5 * theta
    return np.array([np.cos(half), *(u * np.sin(half))])


def quat_multiply(q1: np.ndarray, q2: np.ndarray) -> np.ndarray:
    """Hamilton product of two quaternions [w, x, y, z]."""
    w1, x1, y1, z1 = q1
    w2, x2, y2, z2 = q2
    return np.array([
        w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
        w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
        w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
        w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
    ])


def swing_twist_decomposition(
    q: np.ndarray, twist_axis: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Decompose unit quaternion q into (q_swing, q_twist) such that q = q_swing * q_twist."""
    q = q / np.linalg.norm(q)
    u = np.asarray(twist_axis, dtype=float)
    u = u / np.linalg.norm(u)

    w = q[0]
    v = q[1:]
    proj = np.dot(v, u) * u
    q_twist = np.array([w, proj[0], proj[1], proj[2]])
    twist_norm = np.linalg.norm(q_twist)
    if twist_norm < 1e-12:
        q_twist = np.array([1.0, 0.0, 0.0, 0.0])
    else:
        q_twist = q_twist / twist_norm

    q_twist_conj = np.array([q_twist[0], -q_twist[1], -q_twist[2], -q_twist[3]])
    q_swing = quat_multiply(q, q_twist_conj)
    return q_swing / np.linalg.norm(q_swing), q_twist


if __name__ == "__main__":
    angles_rad = tuple(np.deg2rad([30.0, 20.0, 40.0]))
    R_intrinsic_zyx = euler_to_matrix(angles_rad, order="ZYX", intrinsic=True)
    R_extrinsic_xyz = euler_to_matrix(angles_rad[::-1], order="XYZ", intrinsic=False)

    print("1. Intrinsic ZYX == Extrinsic XYZ check:", np.allclose(R_intrinsic_zyx, R_extrinsic_xyz))
    print("2. SO(3) check:", verify_so3(R_intrinsic_zyx))

    axis, theta = matrix_to_axis_angle(R_intrinsic_zyx)
    print(f"3. Axis-Angle: axis={axis.round(3)}, theta={np.rad2deg(theta):.2f} deg")

    q = axis_angle_to_quat(axis, theta)
    q_swing, q_twist = swing_twist_decomposition(q, np.array([0.0, 0.0, 1.0]))
    print(f"4. Quaternion: {q.round(4)}")
    print(f"5. Swing-Twist (Z): q_swing={q_swing.round(4)}, q_twist={q_twist.round(4)}")
