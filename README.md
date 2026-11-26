# Robotics Control & Simulation Study

로봇 제어 엔지니어를 위한 제어 이론 및 물리 시뮬레이션 스터디 환경입니다.

## 폴더 구조

```text
robotics_study/
├── README.md
├── requirements.txt
├── wiki/                     # LLM Wiki & Obsidian 호환 지식 베이스 (개념 노트 + 스터디 로그)
│   ├── index.md
│   ├── concepts/
│   └── study_logs/
├── docs/                     # GitHub Pages 3D 웹 가상 실험실 (PC/모바일 브라우저 지원)
│   └── index.html            # 3D 회전 & SO(3) 인터랙티브 시뮬레이터
├── 01_kinematics_dynamics/   # 기구학(FK/IK), 자코비안, 동역학(Euler-Lagrange)
│   ├── rotation_conversions.py
│   └── two_link_arm.py
├── 02_classical_control/     # PID, LQR, 상태공간 제어, 칼만 필터
│   └── cartpole_lqr.py
├── 03_optimal_and_mpc/       # MPC, Trajectory Optimization, iLQR
├── 04_simulators/            # 물리 엔진 기반 시뮬레이션 환경
│   ├── mujoco/
│   │   ├── simple_pendulum.xml
│   │   └── run_pendulum.py
│   └── pybullet/
│       └── run_pybullet_env.py
├── models/                   # URDF, MJCF(.xml), Mesh 등 로봇 모델 파일
└── utils/                    # 회전 행렬, 변환, 플로팅 등 공용 유틸리티
    └── transforms.py
```

## 환경 구성 (가상환경 권장)

```powershell
cd robotics_study
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

> **참고**: `01_kinematics_dynamics/two_link_arm.py`와 `02_classical_control/cartpole_lqr.py`는 `numpy`, `scipy`, `matplotlib`만으로 바로 실행 가능합니다.

## 추천 학습 로드맵

1. **기구학 & 동역학 (`01_kinematics_dynamics`)**: 2-DOF/6-DOF 매니퓰레이터 FK, 수치적 IK(Damped Least Squares), Manipulator Equation ($M(q)\ddot{q} + C(q,\dot{q})\dot{q} + g(q) = \tau$).
2. **제어 이론 (`02_classical_control`)**: PID 튜닝, 선형화 + LQR, Luenberger 관측기, EKF/UKF 상태 추정.
3. **최적 제어 (`03_optimal_and_mpc`)**: Quadratic Programming 기반 MPC, Whole-Body Control(WBC), iLQR/DDP.
4. **물리 시뮬레이터 (`04_simulators`)**: MuJoCo(고정밀 접촉/동역학, 제어 및 RL 표준) 및 PyBullet(URDF 기반 빠른 프로토타이핑).
