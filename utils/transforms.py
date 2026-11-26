"""SO(3) / SE(3) coordinate transformation utilities."""

import numpy as np


def rot_x(theta: float) -> np.ndarray:
    """Return 3x3 rotation matrix around X axis."""
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]])


def rot_y(theta: float) -> np.ndarray:
    """Return 3x3 rotation matrix around Y axis."""
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, 0.0, s], [0.0, 1.0, 0.0], [-s, 0.0, c]])


def rot_z(theta: float) -> np.ndarray:
    """Return 3x3 rotation matrix around Z axis."""
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])


def make_se3(rot: np.ndarray, pos: np.ndarray) -> np.ndarray:
    """Construct a 4x4 homogeneous transformation matrix."""
    tf = np.eye(4)
    tf[:3, :3] = rot
    tf[:3, 3] = pos
    return tf
