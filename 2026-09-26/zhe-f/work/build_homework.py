from pathlib import Path
import json, io, contextlib, traceback

OUT = Path(__file__).resolve().parents[1] / 'outputs'
OUT.mkdir(exist_ok=True)
cells = []
def md(s):
    cells.append({'cell_type':'markdown','metadata':{},'source':s.strip()+'\n'})
def code(s):
    cells.append({'cell_type':'code','metadata':{},'source':s.strip()+'\n','execution_count':None,'outputs':[]})

md(r'''
# HW1 — Euler Angles, Rotating Frames and Derivatives
## Python / Google Colab 完整解答

覆盖 1.1–1.6、2.1–2.3、3.1(a–d)、3.2(a–b)、3.3(a–c)。每部分先给推导，再给可运行代码。

**使用方法：**将本文件上传到 Google Colab，选择“运行时 → 全部运行”。所有角度均以弧度计算；数值使用双精度。代码只需要 NumPy、SymPy 和 IPython，第一格会检查依赖。

**与 MATLAB 的对应：**`syms` → `sympy.symbols`；符号矩阵乘法 → `A * B`；NumPy 数值矩阵乘法 → `A @ B`；代入 → `.subs(...)`；数值化 → `.evalf()` / `np.array(..., dtype=float)`。MATLAB 的下标从 1 开始，Python 从 0 开始。

**核对范围：**本文件已在本地 Python 中逐格执行，并通过符号恒等式、姿态往返、距离保持、向量叉积和无滑动条件检查。未实际运行 MATLAB 或 Google Colab。因此保证的是本解答所列约定下的数学等价性，并非 MATLAB 与 Python 的显示格式或浮点末位完全相同。题目没有提供课堂旋转矩阵或 MATLAB 标准答案；这里明确采用右手系、被动坐标变换 $v_b=T_{b/I}v_I$，便于核对。

**第三题的原题歧义：**顶视图把 $\gamma$ 画在 $\hat E_x$ 与径向之间，但 3.1(a) 明确要求 $\gamma=0$ 时两坐标系相同。这两个零点相差 $\pi/2$。主解遵从明确的初始对齐条件；文末给出按图中径向角定义时的换算。3.2 的“aligns”理解为对应轴重合：yaw 轴对应 $e_3$，pitch 轴对应 $e_2$，roll 轴对应 $e_1$，而非将列出的三个标签逐项当作 x、y、z。
''')
code('''
import importlib.util
import subprocess
import sys

for package, module in [('numpy', 'numpy'), ('sympy', 'sympy'), ('ipython', 'IPython')]:
    if importlib.util.find_spec(module) is None:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', package])

import numpy as np
import sympy as sp
from IPython.display import display

sp.init_printing()
np.set_printoptions(precision=10, suppress=True)

def show(label, expr):
    print(label)
    display(expr)

def simp(expr):
    return sp.simplify(sp.trigsimp(expr))

def assert_zero(expr):
    result = simp(expr)
    expected = sp.zeros(*result.shape) if isinstance(result, sp.MatrixBase) else 0
    assert result == expected, result

print('Ready: NumPy', np.__version__, '| SymPy', sp.__version__)
''')
md(r'''
## Problem 1 — North-West-Up, 3-2-1 Euler angles

取 $X=$ North、$Y=$ West、$Z=$ Up；这是右手坐标系。令 $\psi=\mathrm{yaw}$、$\vartheta=\mathrm{pitch}$、$\phi=\mathrm{roll}$。$T_{i/j}$ 将在 $j$ 系表示的向量坐标转换为在 $i$ 系表示的坐标；逆变换为转置。

### 1.1 Vehicle heading

车头沿车体 $+x_b$ 方向，在惯性系中的方向为
$$\hat x_b^I=T_{b/I}^{\mathsf T}\begin{bmatrix}1\\0\\0\end{bmatrix}
=\begin{bmatrix}\cos\vartheta\cos\psi\\\cos\vartheta\sin\psi\\-\sin\vartheta\end{bmatrix}.$$
所以当 $\psi=\pi/2$：

- (a) $\vartheta=\pi/3$：方向为 $[0,1/2,-\sqrt3/2]^\mathsf T$，水平投影指向 **West（西）**。
- (b) $\vartheta=2\pi/3$：方向为 $[0,-1/2,-\sqrt3/2]^\mathsf T$，水平投影指向 **East（东）**。

不能只看 yaw 判断第二种姿态的实际车头水平朝向，因为 $\cos\vartheta$ 已变号。roll 不改变车体第一轴方向。在本右手 NWU 约定中，正 pitch 将第一轴转向下方。

### 1.2 三个子变换与总矩阵

$$T_{1/I}=\begin{bmatrix}c_\psi&s_\psi&0\\-s_\psi&c_\psi&0\\0&0&1\end{bmatrix},\quad
T_{2/1}=\begin{bmatrix}c_\vartheta&0&-s_\vartheta\\0&1&0\\s_\vartheta&0&c_\vartheta\end{bmatrix},\quad
T_{b/2}=\begin{bmatrix}1&0&0\\0&c_\phi&s_\phi\\0&-s_\phi&c_\phi\end{bmatrix}.$$
其中 $c_a=\cos a$、$s_a=\sin a$。

按 $I\to1\to2\to b$ 顺序，最先作用的矩阵放在最右边：
$$T_{b/I}=T_{b/2}T_{2/1}T_{1/I}
=\begin{bmatrix}
c_\vartheta c_\psi&c_\vartheta s_\psi&-s_\vartheta\\
s_\phi s_\vartheta c_\psi-c_\phi s_\psi&s_\phi s_\vartheta s_\psi+c_\phi c_\psi&s_\phi c_\vartheta\\
c_\phi s_\vartheta c_\psi+s_\phi s_\psi&c_\phi s_\vartheta s_\psi-s_\phi c_\psi&c_\phi c_\vartheta
\end{bmatrix}.$$

### 1.3(a) 符号推导与 1.2 的核对
''')
code('''
yaw, pitch, roll = sp.symbols('yaw pitch roll', real=True)

def passive_z(a):
    return sp.Matrix([[sp.cos(a), sp.sin(a), 0],
                      [-sp.sin(a), sp.cos(a), 0], [0, 0, 1]])

def passive_y(a):
    return sp.Matrix([[sp.cos(a), 0, -sp.sin(a)], [0, 1, 0],
                      [sp.sin(a), 0, sp.cos(a)]])

def passive_x(a):
    return sp.Matrix([[1, 0, 0], [0, sp.cos(a), sp.sin(a)],
                      [0, -sp.sin(a), sp.cos(a)]])

T_yaw = passive_z(yaw)
T_pitch = passive_y(pitch)
T_roll = passive_x(roll)
T_symbolic = simp(T_roll * T_pitch * T_yaw)
cy, sy = sp.cos(yaw), sp.sin(yaw)
cp, st = sp.cos(pitch), sp.sin(pitch)
cr, sr = sp.cos(roll), sp.sin(roll)
T_hand = sp.Matrix([
    [cp*cy, cp*sy, -st],
    [sr*st*cy-cr*sy, sr*st*sy+cr*cy, sr*cp],
    [cr*st*cy+sr*sy, cr*st*sy-sr*cy, cr*cp]])
show('T_1/I =', T_yaw)
show('T_2/1 =', T_pitch)
show('T_b/2 =', T_roll)
show('T_b/I =', T_symbolic)
assert_zero(T_symbolic - T_hand)
assert_zero(T_symbolic * T_symbolic.T - sp.eye(3))
assert_zero(T_symbolic.det() - 1)
print('PASS: hand derivation, orthogonality, determinant +1.')
''')
md(r'''
### 1.3(b) 数值矩阵

代入 $[\psi,\vartheta,\phi]=[\pi/2,\pi/3,\pi/4]$：
$$T=\begin{bmatrix}
0&1/2&-\sqrt3/2\\
-\sqrt2/2&\sqrt6/4&\sqrt2/4\\
\sqrt2/2&\sqrt6/4&\sqrt2/4
\end{bmatrix}.$$
符号代入使用 `sp.pi`，保留精确值；数值函数使用 `np.pi`。
''')
code('''
given = {yaw: sp.pi/2, pitch: sp.pi/3, roll: sp.pi/4}
T_exact = simp(T_symbolic.subs(given))
T_value = np.array(T_exact.evalf(), dtype=float)
show('Exact T =', T_exact)
print('Numerical T =\\n', T_value)
for angle in [sp.pi/3, 2*sp.pi/3]:
    front = simp(T_symbolic.T.subs({yaw: sp.pi/2, pitch: angle, roll: sp.pi/4})
                 * sp.Matrix([1, 0, 0]))
    show('1.1: forward direction for pitch = ' + str(angle), front)
''')
md(r'''
### 1.4 `yawpitchroll2rotmat`

接受题目指定的 $3\times1$ 列向量，也兼容一维长度为 3 的数组；输出 $3\times3$ 矩阵。没有调用容易混淆主动/被动约定的现成 Euler 转换函数。
''')
code('''
def yawpitchroll2rotmat(yawpitchroll):
    """Right-handed NWU, passive I-to-body 3-2-1 rotation; radians."""
    a = np.asarray(yawpitchroll, dtype=float)
    if a.shape not in ((3,), (3, 1)) or not np.all(np.isfinite(a)):
        raise ValueError('Input must be a finite (3,) or (3,1) angle vector.')
    y, p, r = a.reshape(3)
    cy, sy = np.cos(y), np.sin(y)
    cp, sp_ = np.cos(p), np.sin(p)
    cr, sr = np.cos(r), np.sin(r)
    return np.array([
        [cp*cy, cp*sy, -sp_],
        [sr*sp_*cy-cr*sy, sr*sp_*sy+cr*cy, sr*cp],
        [cr*sp_*cy+sr*sy, cr*sp_*sy-sr*cy, cr*cp]])

yawpitchroll = np.array([[np.pi/2], [np.pi/3], [np.pi/4]])
T = yawpitchroll2rotmat(yawpitchroll)
print('T =\\n', T)
np.testing.assert_allclose(T, T_value, atol=1e-14, rtol=0)
print('PASS: numerical function equals symbolic substitution.')
''')
md(r'''
### 1.5(a) 从矩阵反求角度：必须指定分支

**欧拉角没有全局唯一解。** 在非奇异区间
$$-\pi/2<\vartheta<\pi/2,\qquad -\pi\le\psi,\phi<\pi$$
内，可定义唯一的规范解。以下公式中的 $T_{ij}$ 使用数学的 **1-based** 下标：
$$\vartheta=\operatorname{atan2}\!\left(-T_{13},\sqrt{T_{11}^2+T_{12}^2}\right),\quad
\psi=\operatorname{atan2}(T_{12},T_{11}),\quad
\phi=\operatorname{atan2}(T_{23},T_{33}).$$
pitch 也可用 $\arcsin(-T_{13})$ 求出，但上面的 `atan2` 形式在接近奇异点时更方便。

当 $\vartheta=\pm\pi/2$ 时不能独立恢复 yaw、roll。本函数固定 $\phi=0$，选择
$$\psi=\operatorname{atan2}(-T_{21},T_{22})$$
作为一个代表解，并发出提示。这不是从矩阵恢复原始的唯一 yaw、roll。

### 1.5(b) 函数与题目测试
''')
code('''
import warnings

def wrap_pi(a):
    return (a + np.pi) % (2*np.pi) - np.pi

def rotmat2yawpitchroll(T, singular_tol=1e-12):
    """Return canonical [yaw; pitch; roll] as a (3,1) array in radians."""
    T = np.asarray(T, dtype=float)
    if T.shape != (3, 3) or not np.all(np.isfinite(T)):
        raise ValueError('T must be a finite 3-by-3 matrix.')
    if not (np.allclose(T @ T.T, np.eye(3), atol=1e-10, rtol=0)
            and np.isclose(np.linalg.det(T), 1.0, atol=1e-10, rtol=0)):
        raise ValueError('T must be a proper orthogonal rotation matrix.')
    cos_pitch = np.hypot(T[0, 0], T[0, 1])
    pitch_value = np.arctan2(-T[0, 2], cos_pitch)
    if cos_pitch > singular_tol:
        yaw_value = np.arctan2(T[0, 1], T[0, 0])
        roll_value = np.arctan2(T[1, 2], T[2, 2])
    else:
        warnings.warn('Gimbal lock: yaw and roll are not individually identifiable; roll=0.',
                      RuntimeWarning, stacklevel=2)
        yaw_value = np.arctan2(-T[1, 0], T[1, 1])
        roll_value = 0.0
    return np.array([[wrap_pi(yaw_value)], [pitch_value], [wrap_pi(roll_value)]])

recovered = rotmat2yawpitchroll(yawpitchroll2rotmat(yawpitchroll))
print('Recovered [yaw; pitch; roll] in radians =\\n', recovered)
print('In degrees =\\n', np.rad2deg(recovered))
np.testing.assert_allclose(recovered, yawpitchroll, atol=1e-14, rtol=0)

# For pitch outside the canonical branch, compare rotations, not raw angles.
outside = np.array([[np.pi/2], [2*np.pi/3], [np.pi/4]])
canonical = rotmat2yawpitchroll(yawpitchroll2rotmat(outside))
print('Canonical equivalent for [90,120,45] deg =\\n', np.rad2deg(canonical))
np.testing.assert_allclose(yawpitchroll2rotmat(canonical),
                           yawpitchroll2rotmat(outside), atol=1e-14, rtol=0)
''')
md(r'''
### 1.6 障碍物相对位置

先在惯性系中相减，再转换坐标：
$$\Delta r_I=\begin{bmatrix}305\\135.3\\0\end{bmatrix}-\begin{bmatrix}95.3\\52.7\\0\end{bmatrix}
=\begin{bmatrix}209.7\\82.6\\0\end{bmatrix},\qquad
\Delta r_b=T_{b/I}\Delta r_I.$$
这里使用题目最初给定的 $[\pi/2,\pi/3,\pi/4]$ 姿态，而非 1.1(b) 的假设姿态。
''')
code('''
obstacle_I = np.array([[305.0], [135.3], [0.0]])
vehicle_I = np.array([[95.3], [52.7], [0.0]])
relative_I = obstacle_I - vehicle_I
relative_b = yawpitchroll2rotmat(yawpitchroll) @ relative_I
print('Obstacle relative to vehicle, body coordinates (m) =\\n', relative_b)
np.testing.assert_allclose(np.linalg.norm(relative_b), np.linalg.norm(relative_I),
                           atol=1e-12, rtol=0)
''')
md(r'''
## Problem 2 — Alternative Euler angles

### 2.1 证明 $\vartheta=\pm\pi/2$ 是奇异点

当 $\vartheta=\pi/2$，令 $d=\phi-\psi$：
$$T_+=\begin{bmatrix}0&0&-1\\\sin d&\cos d&0\\\cos d&-\sin d&0\end{bmatrix}.$$
只剩下 $\phi-\psi$，因此 $(\psi,\phi)\mapsto(\psi+\alpha,\phi+\alpha)$ 对任意 $\alpha$ 均不改变姿态。

当 $\vartheta=-\pi/2$，令 $s=\phi+\psi$：
$$T_-=\begin{bmatrix}0&0&1\\-\sin s&\cos s&0\\-\cos s&-\sin s&0\end{bmatrix}.$$
只剩下 $\phi+\psi$，因此 $(\psi,\phi)\mapsto(\psi+\alpha,\phi-\alpha)$ 均不改变姿态。两个情形都有无穷多个角度组合，符合题目的奇异点定义。
''')
code('''
T_plus = simp(T_symbolic.subs(pitch, sp.pi/2))
T_minus = simp(T_symbolic.subs(pitch, -sp.pi/2))
show('pitch = +pi/2:', T_plus)
show('pitch = -pi/2:', T_minus)
alpha = sp.symbols('alpha', real=True)
assert_zero(T_plus.subs({yaw: yaw+alpha, roll: roll+alpha}, simultaneous=True) - T_plus)
assert_zero(T_minus.subs({yaw: yaw+alpha, roll: roll-alpha}, simultaneous=True) - T_minus)
print('PASS: infinite yaw/roll pairs give the same matrix at each singularity.')
''')
md(r'''
### 2.2 为什么适合地面车辆

普通地面车辆的 pitch 通常远离 $\pm90^\circ$，因此通常工作在 3-2-1 参数化的非奇异区域。yaw 直接描述平面行驶朝向，pitch 和 roll 分别描述纵向倾斜和横向倾斜，直观且适合道路车辆建模。yaw 可以绕完整一圈；$\pm\pi$ 处只是角度表示的分支边界，不是这里的万向节锁。若研究翻滚、接近竖直的姿态，则需要考虑四元数等表示。

### 2.3 3-1-3：yaw–roll–yaw

用被动基本旋转矩阵 $Z(a)$、$X(a)$：
$$T_{1/I}=Z(\phi_1),\qquad T_{2/1}=X(\theta),\qquad T_{b/2}=Z(\phi_2),$$
$$T_{b/I}^{313}=Z(\phi_2)X(\theta)Z(\phi_1).$$
令 $c_i=\cos\phi_i$、$s_i=\sin\phi_i$、$c=\cos\theta$、$s=\sin\theta$：
$$T_{b/I}^{313}=\begin{bmatrix}
c_2c_1-s_2cs_1&c_2s_1+s_2cc_1&s_2s\\
-s_2c_1-c_2cs_1&-s_2s_1+c_2cc_1&c_2s\\
ss_1&-sc_1&c
\end{bmatrix}.$$
下面显式输出三个子矩阵和总矩阵。
''')
code('''
phi1, theta313, phi2 = sp.symbols('phi1 theta phi2', real=True)
T313_1I = passive_z(phi1)
T313_21 = passive_x(theta313)
T313_b2 = passive_z(phi2)
T313 = simp(T313_b2 * T313_21 * T313_1I)
for label, matrix in [('T_1/I (313)', T313_1I), ('T_2/1 (313)', T313_21),
                      ('T_b/2 (313)', T313_b2), ('T_b/I (313)', T313)]:
    show(label, matrix)
c1, s1, c2, s2 = sp.cos(phi1), sp.sin(phi1), sp.cos(phi2), sp.sin(phi2)
c, s = sp.cos(theta313), sp.sin(theta313)
T313_hand = sp.Matrix([[c2*c1-s2*c*s1, c2*s1+s2*c*c1, s2*s],
                      [-s2*c1-c2*c*s1, -s2*s1+c2*c*c1, c2*s],
                      [s*s1, -s*c1, c]])
assert_zero(T313 - T313_hand)
assert_zero(T313*T313.T-sp.eye(3))
assert_zero(T313.det()-1)
print('PASS: 3-1-3 derivation and proper-rotation checks.')
''')
md(r'''
## Problem 3 — Rotating reference frames and derivatives

区分轨道半径 $R$、硬币半径 $\rho$ 和变换矩阵 $\mathcal R$。$O$ 位于硬币中心高度，因此无需额外添加 $\rho\hat E_z$。以下向量的时间导数均相对于惯性系。

移动坐标系 $[\hat e_1,\hat e_2,\hat e_3]$ 只随硬币中心绕轨道转动，**不随硬币自转**；$\hat e_2$ 指向圆心，$\hat e_3$ 向上。遵从 3.1(a) 的初始对齐条件，硬币中心位置为 $r_C=-R\hat e_2$。

### 3.1(a) 坐标变换

$$\begin{bmatrix}\hat e_1\\\hat e_2\\\hat e_3\end{bmatrix}
=\underbrace{\begin{bmatrix}\cos\gamma&\sin\gamma&0\\-\sin\gamma&\cos\gamma&0\\0&0&1\end{bmatrix}}_{\mathcal R(\gamma)}
\begin{bmatrix}\hat E_x\\\hat E_y\\\hat E_z\end{bmatrix}.$$

### 3.1(b) 坐标轴的时间导数

惯性基向量不随时间改变，链式法则给出
$$\frac{d}{dt}\begin{bmatrix}\hat e_1\\\hat e_2\\\hat e_3\end{bmatrix}
=\dot\gamma\frac{\partial\mathcal R}{\partial\gamma}\mathcal R^{\mathsf T}
\begin{bmatrix}\hat e_1\\\hat e_2\\\hat e_3\end{bmatrix}
=\begin{bmatrix}0&\dot\gamma&0\\-\dot\gamma&0&0\\0&0&0\end{bmatrix}
\begin{bmatrix}\hat e_1\\\hat e_2\\\hat e_3\end{bmatrix}.$$
即 $\dot{\hat e}_1=\dot\gamma\hat e_2$、$\dot{\hat e}_2=-\dot\gamma\hat e_1$、$\dot{\hat e}_3=0$。

### 3.1(c) 移动坐标系的角速度

$$\boldsymbol\omega_{\rm moving}=\dot\gamma\hat e_3=\dot\gamma\hat E_z.$$
这不包括硬币的滚动自转角速度。

### 3.1(d) 验证叉积公式

由右手基 $e_3\times e_1=e_2$、$e_3\times e_2=-e_1$，得
$$\boldsymbol\omega_{\rm moving}\times\hat e_i=\dot{\hat e}_i,\quad i=1,2,3.$$
''')
code('''
gamma, theta = sp.symbols('gamma theta', real=True)
gamma_dot, theta_dot = sp.symbols('gamma_dot theta_dot', real=True)
R_track, rho = sp.symbols('R rho', positive=True)
R_frame = passive_z(gamma)
e1, e2, e3 = [R_frame.row(i).T for i in range(3)]  # Inertial components
A = simp(gamma_dot * R_frame.diff(gamma) * R_frame.T)
omega_moving = gamma_dot * e3
show('3.1(a): R_frame =', R_frame)
show('3.1(b): derivative coefficients in the moving basis =', A)
show('3.1(c): omega_moving in inertial components =', omega_moving)
assert_zero(R_frame.subs(gamma, 0)-sp.eye(3))
for i, ei in enumerate([e1, e2, e3], start=1):
    direct_derivative = gamma_dot * ei.diff(gamma)
    assert_zero(direct_derivative - omega_moving.cross(ei))
    show(f'3.1(d): d(e{i})/dt in moving components =', simp(R_frame*direct_derivative))
print('PASS: all three moving-frame derivative identities.')
''')
md(r'''
### 3.2(a) 硬币的角速度

按侧视图，$\theta$ 正方向使硬币上的 $P$ 从上方转向 $+\hat e_1$，因此绕 $+\hat e_2$ 自转。对应关系为
$$\hat e_\psi=\sin\theta\hat e_1+\cos\theta\hat e_3,\quad
\hat e_\theta=\hat e_2,\quad
\hat e_\phi=\cos\theta\hat e_1-\sin\theta\hat e_3.$$
其中 $\hat e_\psi$ 沿硬币中心指向 $P$；$\hat e_\phi$ 沿 $\theta$ 增大的切向。

先叠加绕竖直轴转动和硬币自转：
$$\boldsymbol\omega_{\rm coin}=\dot\gamma\hat e_3+\dot\theta\hat e_2.$$
利用 $\hat e_3=\cos\theta\hat e_\psi-\sin\theta\hat e_\phi$，在题目要求的硬币固连基中：
$$\boxed{\boldsymbol\omega_{\rm coin}=\dot\gamma\cos\theta\hat e_\psi
+\dot\theta\hat e_\theta-\dot\gamma\sin\theta\hat e_\phi}.$$

严格地说，逐次 Euler 转动的瞬时转轴为 $\hat E_z,\hat e_2,\hat e_\phi$（此题 roll rate 为零）；它们与题目称为 body-fixed 的三轴不是同一组三个向量。上式同时给出了瞬时转轴表示和固连正交基表示，避免混用。

### 3.2(b) 固连基与惯性基的关系

$$\begin{bmatrix}\hat e_\psi\\\hat e_\theta\\\hat e_\phi\end{bmatrix}
=\underbrace{\begin{bmatrix}\sin\theta&0&\cos\theta\\0&1&0\\\cos\theta&0&-\sin\theta\end{bmatrix}}_B
\begin{bmatrix}\hat e_1\\\hat e_2\\\hat e_3\end{bmatrix}
=\begin{bmatrix}
\sin\theta\cos\gamma&\sin\theta\sin\gamma&\cos\theta\\
-\sin\gamma&\cos\gamma&0\\
\cos\theta\cos\gamma&\cos\theta\sin\gamma&-\sin\theta
\end{bmatrix}
\begin{bmatrix}\hat E_x\\\hat E_y\\\hat E_z\end{bmatrix}.$$

注意题目按 $[\psi,\theta,\phi]=[z,y,x]$ 列出轴，顺序反于通常的 $[x,y,z]$。因此上面的堆叠系数矩阵行列式为 $-1$，这不是物理旋转发生反射；若按 $[\phi,\theta,\psi]$ 排序则行列式为 $+1$。下列叉积均在惯性右手基中计算。
''')
code('''
B = sp.Matrix([[sp.sin(theta), 0, sp.cos(theta)],
               [0, 1, 0], [sp.cos(theta), 0, -sp.sin(theta)]])
C_coin = simp(B * R_frame)
e_psi, e_theta, e_phi = [C_coin.row(i).T for i in range(3)]
omega_coin = gamma_dot*e3 + theta_dot*e2
omega_body_components = simp(C_coin * omega_coin)
show('3.2(a): omega in [e_psi, e_theta, e_phi] components =', omega_body_components)
show('3.2(b): stacked [e_psi, e_theta, e_phi] in inertial axes =', C_coin)
assert_zero(omega_body_components - sp.Matrix([
    gamma_dot*sp.cos(theta), theta_dot, -gamma_dot*sp.sin(theta)]))
assert_zero(C_coin*C_coin.T-sp.eye(3))
assert_zero(C_coin.det()+1)  # Reversed axis ordering, as explained above.

def time_derivative(v):
    return simp(v.diff(gamma)*gamma_dot + v.diff(theta)*theta_dot)

for axis in [e_psi, e_theta, e_phi]:
    assert_zero(time_derivative(axis) - omega_coin.cross(axis))
print('PASS: every coin-fixed axis obeys d(e)/dt = omega_coin cross e.')
''')
md(r'''
### 3.3(a) 点 $P$ 的位置

从 $O$ 到硬币中心，再到边缘点：
$$\boxed{r_{P/O}=-R\hat e_\theta+\rho\hat e_\psi}.$$
在题目列出的固连基 $[\hat e_\psi,\hat e_\theta,\hat e_\phi]$ 中，坐标为 $[\rho,-R,0]^\mathsf T$。

惯性分量为
$$r_{P/O}^I=\begin{bmatrix}
R\sin\gamma+\rho\sin\theta\cos\gamma\\
-R\cos\gamma+\rho\sin\theta\sin\gamma\\
\rho\cos\theta
\end{bmatrix}.$$

### 3.3(b) 点 $P$ 的速度

中心速度为 $v_C=-R\dot{\hat e}_2=R\dot\gamma\hat e_1$，且
$$\dot{\hat e}_\psi=\boldsymbol\omega_{\rm coin}\times\hat e_\psi
=\dot\gamma\sin\theta\hat e_\theta+\dot\theta\hat e_\phi.$$
所以
$$\boxed{v_{P/O}=R\dot\gamma\hat e_1+\rho\dot\gamma\sin\theta\hat e_\theta
+\rho\dot\theta\hat e_\phi}.$$
题目所求三个系数：
$$v_1=R\dot\gamma,\qquad v_\theta=\rho\dot\gamma\sin\theta,\qquad v_\phi=\rho\dot\theta.$$
这里按题目要求使用混合轴表示，它们在某些角度并不构成独立的三轴；这些系数来自上面的运动学分解。

### 3.3(c) 无滑动条件

接触地面时 $\theta=\pi$，$\sin\theta=0$，$\hat e_\phi=-\hat e_1$，因此
$$v_{\rm contact}=(R\dot\gamma-\rho\dot\theta)\hat e_1=0
\quad\Longrightarrow\quad\boxed{\dot\theta=\frac{R}{\rho}\dot\gamma}.$$
利用 $\gamma(0)=\theta(0)=0$ 和常数 $\dot\gamma$：
$$\gamma(t)=\dot\gamma t,\qquad\theta(t)=\frac{R}{\rho}\dot\gamma t=\frac{R}{\rho}\gamma(t).$$
正号由题图中 $\theta$ 的方向决定；若自行把自转角正方向反过来，才会出现负号。
''')
code('''
r_center = -R_track*e2
r_P = simp(r_center + rho*e_psi)
v_P_direct = time_derivative(r_P)
v_P_requested = R_track*gamma_dot*e1 + rho*gamma_dot*sp.sin(theta)*e_theta + rho*theta_dot*e_phi
show('3.3(a): position in [e_psi, e_theta, e_phi] components =', simp(C_coin*r_P))
show('3.3(a): position in inertial components =', r_P)
show('3.3(b): [v1, v_theta, v_phi] coefficients =',
     sp.Matrix([R_track*gamma_dot, rho*gamma_dot*sp.sin(theta), rho*theta_dot]))
assert_zero(v_P_direct - v_P_requested)
assert_zero(v_P_direct - (time_derivative(r_center) + omega_coin.cross(rho*e_psi)))
contact_velocity = simp(v_P_direct.subs(theta, sp.pi))
show('3.3(c): contact velocity in moving components =', simp(R_frame*contact_velocity))
no_slip_rate = sp.solve(sp.Eq(R_track*gamma_dot-rho*theta_dot, 0), theta_dot)[0]
show('No-slip theta_dot =', no_slip_rate)
assert_zero(contact_velocity.subs(theta_dot, no_slip_rate))
print('PASS: direct derivative = rigid-body velocity; contact velocity = 0 under no slip.')
''')
md(r'''
### 第三题：若老师采用顶视图中的径向角零点

主解选择初始对齐：$\mathcal R(0)=I$，因而 $r_C(0)=-R\hat E_y$。若改为图中从 $+\hat E_x$ 朝 $+\hat E_y$ 量取的径向角 $\gamma_{\rm fig}$，则
$$r_C=R(\cos\gamma_{\rm fig}\hat E_x+\sin\gamma_{\rm fig}\hat E_y),\qquad
\gamma=\gamma_{\rm fig}+\pi/2.$$
此时
$$\mathcal R_{\rm fig}=\begin{bmatrix}-\sin\gamma_{\rm fig}&\cos\gamma_{\rm fig}&0\\
-\cos\gamma_{\rm fig}&-\sin\gamma_{\rm fig}&0\\0&0&1\end{bmatrix}.$$
这与主解只是固定零点偏移，不能同时要求 $\gamma_{\rm fig}=0$ 时两坐标系对齐。所有以移动基表示的导数、角速度、速度系数和无滑动条件不变，因为 $\dot\gamma=\dot\gamma_{\rm fig}$。若采用图中角度，则初始条件 $\gamma_{\rm fig}(0)=0,\theta(0)=0$ 对应 $\theta=(R/\rho)\gamma_{\rm fig}$。
''')
code('''
gamma_fig = sp.symbols('gamma_fig', real=True)
R_fig = simp(R_frame.subs(gamma, gamma_fig+sp.pi/2))
show('Alternative radial-angle convention R_fig =', R_fig)
assert_zero(simp(-R_track*R_fig.row(1).T) -
            sp.Matrix([R_track*sp.cos(gamma_fig), R_track*sp.sin(gamma_fig), 0]))
assert_zero(gamma_dot*R_fig.diff(gamma_fig)*R_fig.T - A)
print('PASS: the alternative diagram convention changes only the angular origin.')
''')
md(r'''
## 综合验证

除上面逐题的精确符号检查外，下面检查 200 个一般姿态的矩阵往返、两个万向节锁分支，以及硬币轨迹数值差分与解析速度是否一致。随机姿态仅用于测试，不是题目给定参数；硬币示例半径也仅用于验证。
''')
code('''
rng = np.random.default_rng(2026)
max_rotation_error = 0.0
for _ in range(200):
    angles = rng.uniform(-np.pi, np.pi, size=(3, 1))
    matrix = yawpitchroll2rotmat(angles)
    angles_back = rotmat2yawpitchroll(matrix)
    matrix_back = yawpitchroll2rotmat(angles_back)
    max_rotation_error = max(max_rotation_error, np.max(np.abs(matrix_back-matrix)))
    np.testing.assert_allclose(matrix_back, matrix, atol=1e-12, rtol=0)

for p in [np.pi/2, -np.pi/2]:
    for y, r in [(0.8, -0.4), (-2.2, 1.7)]:
        matrix = yawpitchroll2rotmat([y, p, r])
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter('always')
            recovered_lock = rotmat2yawpitchroll(matrix)
        assert len(caught) == 1
        np.testing.assert_allclose(yawpitchroll2rotmat(recovered_lock), matrix,
                                   atol=1e-12, rtol=0)

# Independent numerical derivative for an illustrative rolling trajectory.
r_func = sp.lambdify((gamma, theta, R_track, rho), r_P, 'numpy')
v_func = sp.lambdify((gamma, theta, gamma_dot, theta_dot, R_track, rho),
                     v_P_direct, 'numpy')
R_demo, rho_demo, gd_demo, t_demo = 3.0, 0.4, 0.7, 0.63
td_demo = R_demo/rho_demo*gd_demo
h = 1e-6
def position_at(t):
    return np.asarray(r_func(gd_demo*t, td_demo*t, R_demo, rho_demo), dtype=float)
velocity_difference = (position_at(t_demo+h)-position_at(t_demo-h))/(2*h)
velocity_analytic = np.asarray(v_func(gd_demo*t_demo, td_demo*t_demo,
                                     gd_demo, td_demo, R_demo, rho_demo), dtype=float)
np.testing.assert_allclose(velocity_difference, velocity_analytic, atol=1e-8, rtol=0)
print('PASS: 200 general rotations and 4 singular rotations.')
print('Maximum rotation round-trip error:', max_rotation_error)
print('Rolling velocity finite-difference error:',
      np.max(np.abs(velocity_difference-velocity_analytic)))
print('ALL CHECKS PASSED.')
''')
md(r'''
## 如何使用与保存

1. 在 Google Colab 上传 `HW1_Python_Colab.ipynb`，选择“运行时 → 全部运行”。最后应出现 `ALL CHECKS PASSED.`。
2. 每题的公式、代码和运行输出均已放在对应标题下，可以逐题阅读。
3. `.py` 文件是同一份代码的连续脚本，适合直接复制到 Colab 中运行；完整推导保留在笔记本中。
4. 原作业要求 MATLAB 文件和 PDF；本解答按你已说明的 Python 替代方式准备。若需要 PDF，可在 Colab 全部运行并展开输出后使用打印功能保存为 PDF，再检查公式和分页。

本解答没有替你发送邮件或提交作业。
''')

# Execute exactly the delivered code cells in a shared namespace and preserve outputs.
import IPython.display
env = {'__name__':'__main__'}
counter = 0
for cell in cells:
    if cell['cell_type'] != 'code':
        continue
    counter += 1
    cell['execution_count'] = counter
    buffer = io.StringIO()
    def flush():
        value = buffer.getvalue()
        if value:
            cell['outputs'].append({'output_type':'stream','name':'stdout','text':value})
            buffer.seek(0); buffer.truncate(0)
    def capture_display(*objects, **kwargs):
        flush()
        for obj in objects:
            data = {'text/plain': str(obj)}
            if hasattr(obj, '_repr_latex_'):
                rendered = obj._repr_latex_()
                if rendered:
                    data['text/latex'] = rendered
            cell['outputs'].append({'output_type':'display_data','data':data,'metadata':{}})
    IPython.display.display = capture_display
    with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(buffer):
        exec(compile(cell['source'], f'cell_{counter}', 'exec'), env)
    flush()
    print(f'Executed cell {counter}')

notebook = {'nbformat':4,'nbformat_minor':5,
            'metadata':{'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},
                        'language_info':{'name':'python','version':'3.11'},
                        'colab':{'name':'HW1_Python_Colab.ipynb','provenance':[]}},
            'cells':cells}
for i, cell in enumerate(cells):
    cell['id'] = f'hw1-{i:03d}'
(OUT/'HW1_Python_Colab.ipynb').write_text(json.dumps(notebook, ensure_ascii=False, indent=2), encoding='utf-8')
script = ['# -*- coding: utf-8 -*-\n# HW1 Python solution. Full derivations: HW1_Python_Colab.ipynb\n']
for i, cell in enumerate(cells):
    if cell['cell_type']=='code':
        script.append(f'\n# %% Code cell {cell["execution_count"]}\n'+cell['source'])
(OUT/'HW1_Python.py').write_text(''.join(script), encoding='utf-8')
log = []
for cell in cells:
    if cell['cell_type']=='code':
        log.append(f'--- Code cell {cell["execution_count"]} ---\n')
        for out in cell['outputs']:
            log.append(out.get('text', out.get('data',{}).get('text/plain',''))+'\n')
(OUT/'HW1_Verified_Results.txt').write_text(''.join(log), encoding='utf-8')
print('Created executed notebook, script, and verification output.')
