# RSA Multi-Backdoor Experiment / RSA 多后门实验

## Introduction / 项目简介

This project implements a modified RSA cryptosystem with multiple intentionally designed backdoors for educational and security research purposes.

本项目实现了一个带有多种后门机制的 RSA 密码系统，用于密码学教学、安全研究以及密码分析实验。

The experiment demonstrates how insecure parameter selection and implementation flaws can significantly weaken the security of RSA.

本实验展示了当 RSA 在参数选择或实现过程中存在缺陷时，其安全性会受到严重影响。

---

## Features / 功能特性

### Implemented Functions / 已实现功能

* RSA Key Generation / RSA 密钥生成
* RSA Encryption / RSA 加密
* RSA Decryption / RSA 解密
* Weak RNG Backdoor / 弱随机数后门
* Close Prime Backdoor / 接近质数后门
* Small Private Key Backdoor / 小私钥后门
* Fermat Factorization Attack / 费马分解攻击验证
* Key Recovery Demonstration / 私钥恢复演示

---

## Backdoor Mechanisms / 后门机制设计

### 1. Weak RNG Backdoor / 弱随机数后门

A fixed random seed is used during key generation, making the generated primes predictable.

在密钥生成阶段使用固定随机种子，使生成的质数具有可预测性。

**Security Risk / 安全风险**

Attackers can reproduce the random number generation process and recover the private key.

攻击者可通过重现随机数生成过程恢复私钥。

---

### 2. Close Prime Backdoor / 接近质数后门

The two RSA primes are intentionally generated very close to each other.

故意使 RSA 的两个质数距离非常接近。

**Security Risk / 安全风险**

Attackers can efficiently factor the modulus using Fermat Factorization.

攻击者可利用费马分解法快速分解模数。

---

### 3. Small Private Key Backdoor / 小私钥后门

The private exponent is intentionally chosen to be very small.

故意选择较小的私钥指数。

**Security Risk / 安全风险**

The system may become vulnerable to Wiener's Attack.

系统可能受到 Wiener Attack 攻击。

---

## Requirements / 运行环境

* Python 3.10+
* PyCryptodome
* SymPy

Install dependencies:

安装依赖：

```bash
pip install pycryptodome sympy
```

---

## Usage / 使用方法

Run the experiment:

运行程序：

```bash
python multi_backdoor_rsa.py
```

The program will:

程序将自动完成：

1. Generate RSA keys with multiple backdoors
   生成带后门的 RSA 密钥

2. Encrypt sample messages
   加密测试消息

3. Demonstrate attack methods
   演示攻击过程

4. Recover private keys
   恢复私钥

5. Decrypt ciphertexts
   破解密文

---

## Experimental Objectives / 实验目标

* Understand RSA cryptography principles
  理解 RSA 密码学原理

* Learn RSA key generation and encryption process
  学习 RSA 密钥生成与加密流程

* Study the impact of weak parameters on cryptographic security
  研究弱参数对密码系统安全性的影响

* Explore practical cryptanalysis techniques
  学习密码分析方法与攻击原理

---

## Educational Purpose / 教学用途声明

This repository is intended for:

本项目仅用于：

* Cryptography Education / 密码学教学
* Information Security Research / 信息安全研究
* Academic Experiments / 学术实验
* Security Awareness Training / 安全意识学习

---

## Disclaimer / 免责声明

This project is provided solely for educational and research purposes.

本项目仅供教学与研究用途。

The author does not encourage or support any unauthorized attack, intrusion, or illegal activity.

作者不支持任何未经授权的攻击、入侵或违法行为。

Users are responsible for complying with all applicable laws and regulations.

使用者应遵守所在国家或地区的法律法规，并自行承担相关责任。

---

## Author / 作者

**钱泰 (Qian Tai)**

Cryptography & Information Security Laboratory Project

密码学与信息安全课程实验项目
