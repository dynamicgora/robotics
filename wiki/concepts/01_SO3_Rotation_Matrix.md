---
title: SO(3) 회전행렬의 정의와 기하학적 의미
created: 2026-11-26
tags: [robotics, kinematics, SO3, rotation-matrix]
---

# 01. SO(3) 회전행렬의 정의와 기하학적 의미

← [[index|위키 홈으로]] | 다음: [[02_Euler_Angles_and_Gimbal_Lock]]

---

## 1. 회전행렬의 각 열(Column)은 무엇을 의미하는가?

고정된 월드 좌표계 $\{W\}$에 대해 회전된 바디 좌표계 $\{B\}$의 자세를 나타내는 $3 \times 3$ 회전행렬 $R$은 사실 **바디 좌표계 $\{B\}$의 세 단위축 $\hat{x}_B, \hat{y}_B, \hat{z}_B$를 월드 좌표계 $\{W\}$에서 바라본 벡터를 나란히 세워놓은 것**입니다.

$$R = \left[\, \hat{x}_B \;\middle|\; \hat{y}_B \;\middle|\; \hat{z}_B \,\right] = \begin{bmatrix} r_{11} & r_{12} & r_{13} \\ r_{21} & r_{22} & r_{23} \\ r_{31} & r_{32} & r_{33} \end{bmatrix}$$

- **1열 ($\mathbf{c}_1 = \hat{x}_B$)**: 회전된 바디의 **$X_B$축(빨간색 화살표)** 방향 단위벡터
- **2열 ($\mathbf{c}_2 = \hat{y}_B$)**: 회전된 바디의 **$Y_B$축(초록색 화살표)** 방향 단위벡터
- **3열 ($\mathbf{c}_3 = \hat{z}_B$)**: 회전된 바디의 **$Z_B$축(파란색 화살표)** 방향 단위벡터

---

## 2. 왜 각 열이 서로 직각이고 $SO(3)$ 조건이 나오는가?

직교 좌표계의 세 축 $\hat{x}_B, \hat{y}_B, \hat{z}_B$는 아무리 회전해도 **길이가 1**이고 **서로 $90^\circ$ 수직(직교)**이며 **오른손 좌표계**를 유지해야 합니다.

1. **단위 길이 조건 (Unit Norm)**:
   $$\|\mathbf{c}_1\| = \|\mathbf{c}_2\| = \|\mathbf{c}_3\| = 1 \implies \mathbf{c}_i^T \mathbf{c}_i = 1$$
2. **상호 직교 조건 (Orthogonality)**:
   서로 $90^\circ$이므로 다른 열끼리 내적(Dot Product)하면 $0$이 됩니다.
   $$\mathbf{c}_1 \cdot \mathbf{c}_2 = 0, \quad \mathbf{c}_2 \cdot \mathbf{c}_3 = 0, \quad \mathbf{c}_3 \cdot \mathbf{c}_1 = 0$$
   위 1번과 2번을 행렬 곱 하나로 묶은 식이 바로 **직교행렬 조건**입니다:
   $$R^T R = I \iff R^{-1} = R^T$$
   *(회전행렬의 역행렬을 구할 때 복잡한 역행렬 계산 없이 전치 $R^T$만 취하면 되는 이유가 바로 이것입니다!)*
3. **오른손 법칙 유지 (Proper Rotation)**:
   거울 반사(Reflection, $\det(R) = -1$)를 제외하고 순수 회전만 허용하려면 $\hat{x}_B \times \hat{y}_B = \hat{z}_B$를 만족해야 하므로 행렬식이 $+1$이어야 합니다:
   $$\det(R) = +1$$

이 두 조건을 만족하는 $3 \times 3$ 실수 행렬의 집합을 **3차원 특수직교군 $SO(3)$ (Special Orthogonal Group)**라고 정의합니다:

$$SO(3) = \left\{ R \in \mathbb{R}^{3\times 3} \;\middle|\; R^T R = I,\ \det(R) = +1 \right\}$$

---

## 3. 자유도(DOF) 관점에서의 의미

- $3 \times 3$ 행렬의 원소는 총 **9개**입니다.
- 하지만 $R^T R = I$에서 나오는 제약조건이 **6개**(열벡터 길이 1 조건 3개 + 서로 다른 열끼리의 내적 0 조건 3개)이므로:
  $$\text{자유도(DOF)} = 9 - 6 = 3$$
- 따라서 3차원 공간의 회전은 본질적으로 **3개의 독립 변수**만 있으면 표현할 수 있으며, 이 3개의 변수를 어떻게 잡느냐에 따라 [[02_Euler_Angles_and_Gimbal_Lock|오일러 각]]이나 [[03_Axis_Angle_Quat_Swing_Twist|Axis-Angle / 쿼터니언]]으로 나뉩니다.
