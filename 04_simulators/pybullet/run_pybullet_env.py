"""PyBullet basic environment starter."""

import time
import pybullet as p
import pybullet_data


def main() -> None:
    p.connect(p.GUI)
    p.setAdditionalSearchPath(pybullet_data.getDataPath())
    p.setGravity(0, 0, -9.81)

    p.loadURDF("plane.urdf")
    robot_id = p.loadURDF("r2d2.urdf", basePosition=[0, 0, 1.0])

    for _ in range(1000):
        p.stepSimulation()
        time.sleep(1.0 / 240.0)

    pos, orn = p.getBasePositionAndOrientation(robot_id)
    print(f"Final base pos: {pos}, orn: {orn}")
    p.disconnect()


if __name__ == "__main__":
    main()
