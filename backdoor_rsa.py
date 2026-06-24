from Crypto.Util.number import *
from sympy import nextprime
import random
import math

print("===================================")
print("     多后门 RSA 安全实验")
print("===================================")

# ==================================================
# 后门1：弱随机数后门（固定 seed）
# ==================================================

print("\n[1] 弱随机数后门")

# 固定随机种子（后门）
random.seed(12345)

def weak_rand(n):
    return random.randbytes(n)

# 使用弱随机数生成质数
p1 = getPrime(256, randfunc=weak_rand)
q1 = getPrime(256, randfunc=weak_rand)

n1 = p1 * q1

print("n1 =", n1)

# 模拟攻击者重现随机过程
print("\n攻击者恢复随机数生成过程...")

random.seed(12345)

p1_attack = getPrime(256, randfunc=weak_rand)
q1_attack = getPrime(256, randfunc=weak_rand)

print("恢复的 p =", p1_attack)
print("恢复的 q =", q1_attack)

if p1 == p1_attack and q1 == q1_attack:
    print("弱随机数后门攻击成功！")

# ==================================================
# 后门2：接近质数后门（费马分解）
# ==================================================

print("\n===================================")
print("[2] 接近质数后门")
print("===================================")

p2 = getPrime(256)

# 故意接近
q2 = nextprime(p2 + 1000)

n2 = p2 * q2
e2 = 65537

phi2 = (p2 - 1) * (q2 - 1)
d2 = inverse(e2, phi2)

print("n2 =", n2)

# 加密
message = b"Backdoor RSA"

m = bytes_to_long(message)

c = pow(m, e2, n2)

print("密文 =", c)

# =========================
# 费马分解攻击
# =========================

print("\n开始费马分解攻击...")

a = math.isqrt(n2)

if a * a < n2:
    a += 1

while True:
    b2 = a * a - n2
    b = math.isqrt(b2)

    if b * b == b2:
        break

    a += 1

p2_attack = a - b
q2_attack = a + b

print("恢复的 p =", p2_attack)
print("恢复的 q =", q2_attack)

phi_attack = (p2_attack - 1) * (q2_attack - 1)
d_attack = inverse(e2, phi_attack)

m_attack = pow(c, d_attack, n2)

print("攻击解密结果 =", long_to_bytes(m_attack))

# ==================================================
# 后门3：小私钥后门
# ==================================================

print("\n===================================")
print("[3] 小私钥后门")
print("===================================")

# 生成正常质数
p3 = getPrime(256)
q3 = getPrime(256)

n3 = p3 * q3
phi3 = (p3 - 1) * (q3 - 1)

# 故意选择很小的私钥 d
d3 = 123457

# 计算公钥 e
e3 = inverse(d3, phi3)

print("n3 =", n3)
print("小私钥 d =", d3)

# 加密
message2 = b"Weak Private Key"

m2 = bytes_to_long(message2)

c2 = pow(m2, e3, n3)

print("密文 =", c2)

# 正常解密
m2_dec = pow(c2, d3, n3)

print("正常解密 =", long_to_bytes(m2_dec))

print("\n小私钥后门说明：")
print("由于 d 过小，容易受到 Wiener Attack 攻击。")

print("\n===================================")
print("实验结束")
print("===================================")