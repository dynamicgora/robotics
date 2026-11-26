"""MuJoCo pendulum PD control simulation starter."""

from pathlib import Path
import time
import mujoco
import mujoco.viewer


def main() -> None:
    xml_path = Path(__file__).parent / "simple_pendulum.xml"
    model = mujoco.MjModel.from_xml_path(str(xml_path))
    data = mujoco.MjData(model)

    # Initial angle (rad)
    data.qpos[0] = 0.5
    kp, kd = 20.0, 2.0
    q_target = 0.0

    with mujoco.viewer.launch_passive(model, data) as viewer:
        while viewer.is_running():
            step_start = time.time()
            data.ctrl[0] = kp * (q_target - data.qpos[0]) - kd * data.qvel[0]
            mujoco.mj_step(model, data)
            viewer.sync()

            dt = model.opt.timestep - (time.time() - step_start)
            if dt > 0:
                time.sleep(dt)


if __name__ == "__main__":
    main()
