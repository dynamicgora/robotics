---
title: Robotics Control & Simulation LLM Wiki
updated: 2026-11-26
tags: [robotics, wiki, moc, index]
---

# 🤖 Robotics Control & Simulation LLM Wiki

로봇 제어 엔지니어링을 공부하며 쌓는 **LLM Wiki 지식 베이스**입니다.
이 폴더(`robotics_study/wiki`)를 **Obsidian 보관함(Vault)**으로 열면 문서 간 연결(`[[WikiLink]]`)을 그래프 뷰로 볼 수 있으며, GitHub에서도 수식($\LaTeX$)과 함께 언제든 열람할 수 있습니다.

- 🌐 **3D 가상 실험실 웹앱**: [https://dynamicgora.github.io/robotics/](https://dynamicgora.github.io/robotics/) (`docs/index.html`)
- 💻 **Python 참조 코드**: `../01_kinematics_dynamics/rotation_conversions.py`

---

## 📘 1. 핵심 개념 노트 (Concepts)

### 기구학 & 3차원 회전 (Kinematics & 3D Rotations)
1. [[01_SO3_Rotation_Matrix]] — **[SO(3) 회전행렬의 정의와 기하학적 의미](concepts/01_SO3_Rotation_Matrix.md)**
   - 왜 회전행렬의 각 열(Column)이 바디 좌표계의 $X_B, Y_B, Z_B$ 축 단위벡터인가?
   - 직교성($R^T R = I$)과 오른손 법칙($\det(R) = +1$)
2. [[02_Euler_Angles_and_Gimbal_Lock]] — **[오일러 각, Intrinsic vs Extrinsic, 그리고 짐벌락의 수학적 본질](concepts/02_Euler_Angles_and_Gimbal_Lock.md)**
   - 고정 좌표계(Extrinsic · 좌측 곱) vs 회전된 바디 좌표계(Intrinsic · 우측 곱)
   - 행렬 곱 $R = R_z(\alpha)R_y(\beta)R_x(\gamma)$의 종속 구조와 직렬 로봇팔(어깨-팔꿈치-손목) 비유
   - 짐벌락($\beta = \pm 90^\circ$)에서 $\alpha$와 $\gamma$가 $(\alpha - \gamma)$로 합쳐져 자유도를 잃는 수식 증명
3. [[03_Axis_Angle_Quat_Swing_Twist]] — **[Axis-Angle, 로드리게스 공식, 쿼터니언, Swing-Twist 분해](concepts/03_Axis_Angle_Quat_Swing_Twist.md)**
   - 오일러 회전 정리와 로드리게스 공식(Rodrigues' Rotation Formula)
   - 단위 쿼터니언($q = [w, x, y, z]$)과 구면 선형 보간(SLERP)
   - 특정 관절 축 기준 비틀림과 꺾임을 분리하는 Swing-Twist 분해

---

## 💡 2. 스터디 & 질문 로그 (Study Logs / Aha-Moments)

- [[2026-11-26_Rotation_and_Gimbal_Lock]] — **[2026-11-26: 3차원 회전 표기법 총정리 & 행렬 곱으로 이해하는 짐벌락](study_logs/2026-11-26_Rotation_and_Gimbal_Lock.md)**
  - Q1: 왜 1차 회전을 돌리면 2·3차 링이 다 같이 도는데, 3차 회전을 돌리면 1·2차 링은 가만히 있는가?
  - Q2: 짐벌락($Y'$축 $90^\circ$)일 때 바디 $X_B$축과 $Z_B$축은 여전히 $90^\circ$ 직각인데 왜 $X$축 회전과 $Z$축 회전이 같아지는가?
  - Q3: 한 점에서의 회전인데 왜 직렬 로봇팔처럼 계층이 생기는가? ($R_z R_y R_x$ 행렬 곱 성분의 영향 범위 분석)

---

## 🚀 3. 위키 활용 방법 3가지 & AI 명령어 치트시트 (까먹었을 때 보는 곳)

### ① LLM Wiki 공부법 — AI에게 이렇게 말하세요! (복사해서 사용)
새로운 내용을 공부하거나 대화를 나눈 뒤, 아래 문장 중 하나를 그대로 입력하시면 AI가 알아서 위키를 정리합니다:

- **대화 내용을 위키에 기록할 때**:
  > `"오늘 대화한 내용(질문과 깨달은 점)을 wiki에 정리해 줘"`
- **특정 로봇 제어 개념을 새로 추가할 때**:
  > `"자코비안(Jacobian)과 특이점(Singularity)에 대해 설명해주고 wiki/concepts에 새 노트로 추가해 줘"`
- **시뮬레이션/코드 실습 결과를 위키와 연결할 때**:
  > `"방금 만든 시뮬레이션 코드와 수식을 wiki에도 연결해서 기록해 줘"`
- **과거에 공부한 내용을 복습하거나 찾을 때**:
  > `"내가 예전에 wiki에 정리해 둔 짐벌락/회전행렬 내용 읽고 요약해 줘"`

### ② 옵시디언(Obsidian)에서 열기 & 다른 기기에서 보기
1. **이 PC에서 열기**:
   - Obsidian 실행 $\to$ **`폴더를 보관함으로 열기 (Open folder as vault)`** $\to$ `robotics_study/wiki` 폴더 선택
   - 왼쪽 사이드바의 **그래프 뷰(Graph view)** 아이콘을 누르면 문서 간 `[[링크]]` 연결망을 한눈에 볼 수 있습니다.
2. **다른 PC & 휴대폰에서 나만 보기 (동기화 방법)**:
   - **Git / GitHub 연동 (무료)**: 다른 PC에서 저장소를 `git clone` 받아 `wiki` 폴더를 옵시디언으로 열거나, 옵시디언의 **Obsidian Git** 커뮤니티 플러그인을 설치하면 자동 `push / pull`이 가능합니다. *(※ 노트를 나만 보려면 저장소를 **Private**으로 설정하세요. 단, GitHub 무료 계정에서는 Private 전환 시 GitHub Pages 웹 호스팅이 꺼지므로, 3D 웹앱은 Public으로 두고 싶다면 `wiki` 폴더만 별도 Private 저장소로 분리할 수 있습니다.)*
   - **클라우드 드라이브 (무료 · 비공개)**: 아이폰은 **iCloud Drive**, 안드로이드/윈도우는 **Google Drive / OneDrive**(FolderSync 앱 연동)에 보관함을 두면 본인 계정 기기끼리만 비공개 동기화됩니다.
   - **Obsidian Sync (공식 유료)**: 옵시디언 공식 동기화를 쓰면 설정 없이 모든 PC·휴대폰에서 암호화되어 동기화됩니다.

### ③ GitHub에 백업하기 (터미널 명령어)
```powershell
cd "c:\Users\gora8\Documents\Python Reference\python_proj\robotics_study"
git add .
git commit -m "Update wiki notes"
git push
```

---

## 🛠️ 4. LLM Wiki 업데이트 규칙 (For AI Agent)

새로운 주제를 공부하거나 대화를 나눈 뒤 사용자가 위키 정리를 요청하면 다음 규칙으로 문서를 추가·갱신합니다:
1. **원자적 개념 노트(`concepts/`)**: 이론과 공식, 코드 연결을 주제별로 정리하고 다른 개념과 `[[파일명]]`으로 상호 링크합니다.
2. **학습 일지(`study_logs/YYYY-MM-DD_주제.md`)**: 공부하면서 막혔던 질문(Why?)과 스스로 도출한 직관/수식 해답(Aha!)을 대화 맥락 그대로 보존합니다.
3. **목차 갱신(`index.md`)**: 새 문서가 추가될 때마다 항상 이 `index.md`에 링크를 추가합니다.
