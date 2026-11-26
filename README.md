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

---

## 🧠 LLM Wiki & Obsidian 활용 가이드 (까먹었을 때 보는 곳)

자세한 위키 대문과 노트 목록은 [`wiki/index.md`](wiki/index.md)에 있습니다.

### 1. AI에게 위키 정리 시키는 명령어 예시
공부하거나 대화를 나눈 뒤 아래처럼 말씀만 하시면 AI가 `wiki/concepts/`와 `wiki/study_logs/`에 자동으로 노트를 작성하고 목차를 연결합니다:
- `"오늘 대화한 내용(질문과 깨달은 점)을 wiki에 정리해 줘"`
- `"자코비안과 특이점에 대해 설명해주고 wiki/concepts에 새 노트로 추가해 줘"`
- `"방금 만든 시뮬레이션 코드와 수식을 wiki에도 연결해서 기록해 줘"`

### 2. 옵시디언(Obsidian)에서 열기
- Obsidian 실행 $\to$ **`폴더를 보관함으로 열기 (Open folder as vault)`** $\to$ `robotics_study/wiki` 폴더 선택
- 왼쪽 메뉴의 **그래프 뷰(Graph view)**를 누르면 개념 간 `[[양방향 링크]]` 연결망을 볼 수 있습니다.

### 3. GitHub에 백업하기
```powershell
cd "c:\Users\gora8\Documents\Python Reference\python_proj\robotics_study"
git add .
git commit -m "Update study notes"
git push
```
