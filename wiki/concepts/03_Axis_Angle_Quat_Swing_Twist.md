---
title: Axis-Angle, 로드리게스 공식, 쿼터니언, Swing-Twist 분해
created: 2026-11-26
tags: [robotics, kinematics, rodrigues, quaternion, swing-twist]
---

# 03. Axis-Angle, 로드리게스 공식, 쿼터니언, Swing-Twist 분해

← [[02_Euler_Angles_and_Gimbal_Lock]] | [[index|위키 홈으로]]

---

## 1. Axis-Angle 표현과 로드리게스 공식 (Rodrigues' Rotation Formula)

### 오일러 회전 정리 (Euler's Rotation Theorem)
원점을 공유하는 임의의 3차원 회전은 아무리 여러 번 복잡하게 돌렸더라도 결국 **"공간상의 단위 회전축 벡터 $\hat{\omega} = [\omega_x, \omega_y, \omega_z]^T$ 하나를 중심으로 각도 $\theta$만큼 한 번 회전"**한 것으로 표현할 수 있습니다.

### 외적 행렬(Skew-Symmetric Matrix)과 로드리게스 공식
단위 회전축 $\hat{\omega}$와의 외적($\hat{\omega} \times \mathbf{v}$)을 행렬 곱으로 나타내는 반대칭 행렬 $[\hat{\omega}]_\times$를 다음과 같이 정의합니다:

$$[\hat{\omega}]_\times = \begin{bmatrix} 0 & -\omega_z & \omega_y \\ \omega_z & 0 & -\omega_x \\ -\omega_y & \omega_x & 0 \end{bmatrix}$$

이때 $(\hat{\omega}, \theta)$로부터 회전행렬 $R \in SO(3)$를 계산하는 공식이 **로드리게스 회전 공식**입니다:

$$R(\hat{\omega}, \theta) = \exp\left([\hat{\omega}]_\times \theta\right) = I + \sin\theta\,[\hat{\omega}]_\times + (1 - \cos\theta)\,[\hat{\omega}]_\times^2$$

반대로 주어진 회전행렬 $R$에서 회전각 $\theta$와 회전축 $\hat{\omega}$를 역산할 때는 대각합($\text{tr}(R)$)을 이용합니다:

$$\theta = \arccos\left(\frac{\text{tr}(R) - 1}{2}\right), \quad \hat{\omega} = \frac{1}{2\sin\theta}\begin{bmatrix} r_{32} - r_{23} \\ r_{13} - r_{31} \\ r_{21} - r_{12} \end{bmatrix}$$

---

## 2. 단위 쿼터니언 (Unit Quaternion)

오일러 각의 짐벌락(특이점)을 피하고 두 자세 사이의 부드러운 최단 경로 보간(SLERP)을 수행하기 위해 로봇 제어에서는 **단위 쿼터니언**을 표준으로 사용합니다.

$$q = [w,\ x,\ y,\ z] = \left[\cos\frac{\theta}{2},\ \hat{\omega}_x\sin\frac{\theta}{2},\ \hat{\omega}_y\sin\frac{\theta}{2},\ \hat{\omega}_z\sin\frac{\theta}{2}\right]$$

- **단위 길이 제약**: $w^2 + x^2 + y^2 + z^2 = 1$ (4차원 단위 초구 $S^3$ 위의 점)
- **이중 피복(Double Cover)**: $q$와 $-q$는 완벽히 동일한 3차원 회전($R$)을 나타냅니다. ($\theta$를 $2\pi$ 돌리면 $q$는 $-q$가 되고, $4\pi$ 돌려야 원래 $q$로 돌아옵니다.)
- **역회전(켤레 쿼터니언)**: $q^{-1} = q^* = [w,\ -x,\ -y,\ -z]$

---

## 3. Swing-Twist 분해 (Swing-Twist Decomposition)

임의의 회전 $q$(또는 $R$)를 특정 기준 축 $\hat{\mathbf{u}}$(예: 그리퍼의 접근 축인 바디 $Z$축)에 대하여 **두 개의 직관적인 회전 성분으로 분해**하는 기법입니다:

$$q = q_{\text{swing}} \otimes q_{\text{twist}} \quad \left(\text{행렬로는 } R = R_{\text{swing}}\,R_{\text{twist}}\right)$$

1. **Twist ($q_{\text{twist}}$ — 제자리 비틀림)**:
   - 기준 축 $\hat{\mathbf{u}}$ 방향 자체는 바꾸지 않고, **$\hat{\mathbf{u}}$ 축을 중심으로 제자리에서 비트는 회전**입니다.
   - 쿼터니언 벡터부 $\mathbf{v} = [x, y, z]^T$를 $\hat{\mathbf{u}}$ 축에 정사영(Projection)한 뒤 정규화하여 바로 구합니다:
     $$q_{\text{twist}} = \frac{\left[\, w,\ (\mathbf{v} \cdot \hat{\mathbf{u}})\hat{\mathbf{u}} \,\right]}{\left\|\left[\, w,\ (\mathbf{v} \cdot \hat{\mathbf{u}})\hat{\mathbf{u}} \,\right]\right\|}$$
2. **Swing ($q_{\text{swing}}$ — 축 기울임/꺾임)**:
   - 기준 축 $\hat{\mathbf{u}}$에 **수직인 회전축**을 중심으로 회전하여, 비틀림 없이 기준 축을 목표 방향으로 기울여 주는 회전입니다:
     $$q_{\text{swing}} = q \otimes q_{\text{twist}}^*$$

### 로봇 제어에서의 활용처
- 휴머노이드의 어깨·골반 같은 **구면 관절(Ball-and-Socket Joint)**에서 팔/다리가 꺾이는 각도 한계(**Swing Limit**)와 축 자체가 비틀리는 한계(**Twist Limit**)를 분리하여 안전하게 제한할 때 필수적으로 사용됩니다.
