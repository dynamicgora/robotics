---
title: 오일러 각, Intrinsic vs Extrinsic, 그리고 짐벌락의 수학적 본질
created: 2026-11-26
tags: [robotics, kinematics, euler-angles, gimbal-lock]
---

# 02. 오일러 각, Intrinsic vs Extrinsic, 그리고 짐벌락의 수학적 본질

← [[01_SO3_Rotation_Matrix]] | [[index|위키 홈으로]] | 다음: [[03_Axis_Angle_Quat_Swing_Twist]]

---

## 1. 회전 기준: Intrinsic(바디 기준) vs Extrinsic(고정 월드 기준)

오일러 각으로 3번 연속 회전할 때, **"무엇을 기준 축으로 삼아 돌리는가?"**에 따라 행렬을 곱하는 방향이 정반대가 됩니다.

| 구분 | 기준 좌표계 | 행렬 곱셈 위치 | `ZYX` 순서($\alpha \to \beta \to \gamma$)로 회전 시 수식 |
| :--- | :--- | :--- | :--- |
| **Intrinsic (내재적 회전)** | 회전할 때마다 **함께 따라 도는 바디 좌표계** 기준 ($Z \to Y' \to X''$) | **오른쪽(우측)에 곱함** (Post-multiply) | $R = R_z(\alpha)\,R_y(\beta)\,R_x(\gamma)$ |
| **Extrinsic (외재적 회전)** | 처음 자리에 가만히 있는 **고정 월드 좌표계 $\{W\}$** 기준 ($Z_W \to Y_W \to X_W$) | **왼쪽(좌측)에 곱함** (Pre-multiply) | $R = R_x(\gamma)\,R_y(\beta)\,R_z(\alpha)$ |

> **💡 핵심 동치 관계 (Roll-Pitch-Yaw)**
> - **Intrinsic `Z → Y' → X''`** 회전의 결과 행렬: $R_z(\alpha)\,R_y(\beta)\,R_x(\gamma)$
> - **Extrinsic `X → Y → Z`** 회전의 결과 행렬: $R_z(\alpha)\,R_y(\beta)\,R_x(\gamma)$
> - 즉, **바디 축 기준으로 $Z(\text{Yaw}) \to Y'(\text{Pitch}) \to X''(\text{Roll})$ 순서로 돌린 것**과 **고정 월드 축 기준으로 $X(\text{Roll}) \to Y(\text{Pitch}) \to Z(\text{Yaw})$ 순서로 돌린 것**은 최종 회전행렬이 **완전히 똑같습니다.**

---

## 2. 왜 한 점에서의 회전인데 직렬 로봇팔(어깨-팔꿈치-손목) 같은 계층이 생길까?

Intrinsic `ZYX` 회전식 $R = R_z(\alpha)\,R_y(\beta)\,R_x(\gamma)$에서 1차, 2차, 3차 회전이 끝난 각 단계의 자세 행렬을 적어보면 **행렬 곱의 종속 구조**가 그대로 드러납니다.

1. **1차 회전($\alpha$) 직후**:
   $$R_1 = R_z(\alpha)$$
2. **2차 회전($\beta$) 직후** (1차 회전된 축 기준이므로 오른쪽에 곱함):
   $$R_2 = R_1 R_y(\beta) = R_z(\alpha)\,R_y(\beta)$$
3. **3차 회전($\gamma$) 직후** (2차 회전된 축 기준이므로 다시 오른쪽에 곱함):
   $$R_3 = R_2 R_x(\gamma) = \underbrace{R_z(\alpha)\,R_y(\beta)}_{R_2} R_x(\gamma)$$

### 행렬 성분의 영향 범위
- **$\alpha$ ($R_z$)를 변경할 때**: $R_1, R_2, R_3$ 세 식 모두의 맨 왼쪽에 $R_z(\alpha)$가 곱해져 있으므로, 뒤따라오는 $R_y, R_x$가 회전하는 기준 축 전체가 통째로 돌아갑니다. *(직렬 로봇팔의 **어깨 관절**과 동일)*
- **$\beta$ ($R_y$)를 변경할 때**: 1단계 $R_1 = R_z(\alpha)$에는 전혀 영향을 주지 못하고, 그 오른쪽에 있는 $R_2, R_3$만 바꿉니다. *(**팔꿈치 관절**과 동일)*
- **$\gamma$ ($R_x$)를 변경할 때**: 맨 오른쪽 끝에 곱해지므로 앞 단계인 $R_1, R_2 = R_z(\alpha)R_y(\beta)$에는 전혀 영향을 주지 못합니다. *(**손목 끝 관절**과 동일)*

특히 $R_2 = [\,\mathbf{c}_1 \mid \mathbf{c}_2 \mid \mathbf{c}_3\,]$ 에 오른쪽에서 $R_x(\gamma)$를 곱해보면:

$$R_3 = [\,\mathbf{c}_1 \mid \mathbf{c}_2 \mid \mathbf{c}_3\,] \begin{bmatrix} \mathbf{1} & 0 & 0 \\ \mathbf{0} & \cos\gamma & -\sin\gamma \\ \mathbf{0} & \sin\gamma & \cos\gamma \end{bmatrix} = \left[\, \mathbf{c}_1 \;\middle|\; \mathbf{c}_2\cos\gamma + \mathbf{c}_3\sin\gamma \;\middle|\; -\mathbf{c}_2\sin\gamma + \mathbf{c}_3\cos\gamma \,\right]$$

$R_x(\gamma)$의 1열이 $[1, 0, 0]^T$이므로 **3차 회전 $\gamma$를 아무리 돌려도 최종 행렬의 1열($\mathbf{c}_1$, 바디 $X_B$축)은 전혀 변하지 않고, 오직 2열($Y_B$)과 3열($Z_B$)만 $\mathbf{c}_1$ 주위로 회전**합니다.

---

## 3. 짐벌락(Gimbal Lock)의 기하학적·수학적 증명

### ① 기하학적 이유 ("왜 $X_B$축과 $Z_B$축은 직각인데 $X$회전과 $Z$회전이 같아지는가?")
- **흔한 착각**: 1차 회전 슬라이더($\alpha$)가 "최종 바디의 파란 화살표($Z_B$)"를 돌린다고 생각하기 쉽습니다.
- **실제 사실**:
  - **1차 회전($\alpha$)의 회전축**은 최종 바디의 $Z_B$가 아니라, **맨 처음 1단계의 $Z$축(하늘 방향 $+Z_W$)**입니다.
  - 여기서 **2차 회전($\beta = +90^\circ$, $Y'$축)**을 적용하면, 최종 바디의 $Z_B$축은 옆으로 누워버리고, **3차 회전축인 빨간 화살표($X'' = X_B$)가 정확히 바닥 방향($-Z_W$)**을 향하게 됩니다.
  - 따라서 **1차 회전축($+Z_W$, 하늘 방향)**과 **3차 회전축($-Z_W$, 바닥 방향)**이 공간상에서 **완전히 동일한 하나의 수직선**으로 겹쳐버립니다!

### ② 행렬 대입을 통한 수학적 증명
$R = R_z(\alpha)\,R_y(90^\circ)\,R_x(\gamma)$에 $\cos 90^\circ = 0,\ \sin 90^\circ = 1$을 대입해 직접 곱해보면:

$$R = \begin{bmatrix} \cos\alpha & -\sin\alpha & 0 \\ \sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix} \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\gamma & -\sin\gamma \\ 0 & \sin\gamma & \cos\gamma \end{bmatrix}$$

$$= \begin{bmatrix} 0 & -\sin\alpha & \cos\alpha \\ 0 & \cos\alpha & \sin\alpha \\ -1 & 0 & 0 \end{bmatrix} \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\gamma & -\sin\gamma \\ 0 & \sin\gamma & \cos\gamma \end{bmatrix} = \begin{bmatrix} 0 & -\sin(\alpha - \gamma) & \cos(\alpha - \gamma) \\ 0 & \cos(\alpha - \gamma) & \sin(\alpha - \gamma) \\ -1 & 0 & 0 \end{bmatrix}$$

1. **1열($X_B$축)**이 $[0, 0, -1]^T$ (바닥 방향)으로 완전히 고정됩니다.
2. **2열($Y_B$축)과 3열($Z_B$축)**에서 삼각함수 덧셈정리에 의해 독립 변수였던 $\alpha$와 $\gamma$가 **오직 $(\alpha - \gamma)$라는 하나의 변수**로 합쳐져 버립니다.
3. 입력 파라미터는 $\alpha, \gamma$ 2개인데 실제 행렬이 표현할 수 있는 회전 자유도는 $(\alpha - \gamma)$ **1개로 줄어드는 현상**, 이것이 바로 **짐벌락(Gimbal Lock)**입니다.
