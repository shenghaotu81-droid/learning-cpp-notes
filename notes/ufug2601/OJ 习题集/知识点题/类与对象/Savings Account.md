---
layout: default
title: Savings Account
nav_exclude: true
---

# Savings Account

难度：中等
知识点：类与对象；继承；构造；封装

## 题意

实现一个储蓄账户类：

- 基类 `Account` 保存余额，支持存款、取款（余额不足时不改变余额）、查询余额；
- 派生类 `SavingsAccount` 公有继承 `Account`，额外保存整数利率 `rate`（百分比）；
- `SavingsAccount` 提供 `add_interest()`，按 `balance * rate / 100` 增加余额，小数部分丢弃。

主程序读入初始余额和利率，然后处理若干操作：

| 操作 | 含义 |
| --- | --- |
| `DEPOSIT x` | 存入 `x` |
| `WITHDRAW x` | 取出 `x`；余额不足时不变 |
| `INTEREST` | 加一次利息 |
| `BALANCE` | 输出当前余额 |

最后再输出一次最终余额。

## 输入

第一行两个整数 `initialBalance`、`rate`。

第二行一个整数 `Q`（`0 ≤ Q ≤ 1000`）。

接下来 `Q` 行，每行一条操作。

## 输出

每个 `BALANCE` 输出一行；最后再输出最终余额。

## 样例

输入：

```
1000 5
6
DEPOSIT 200
INTEREST
WITHDRAW 300
WITHDRAW 1000
BALANCE
INTEREST
```

输出：

```
960
1008
```

## 思路

- `Account` 用 `protected int balance`，提供 `deposit`、`withdraw`、`get_balance`；
- `SavingsAccount` 的构造函数用初始化列表调用 `Account(initialBalance)`；
- `add_interest` 直接修改基类的 `balance`：`balance += balance * rate / 100`；
- 主程序用 `SavingsAccount` 对象处理命令。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <string>

class Account {
public:
    explicit Account(int initial) : balance(initial) {}

    void deposit(int amount) { balance += amount; }

    void withdraw(int amount) {
        if (amount <= balance) balance -= amount;
    }

    int get_balance() const { return balance; }

protected:
    int balance;
};

class SavingsAccount : public Account {
public:
    SavingsAccount(int initial, int rate) : Account(initial), rate(rate) {}

    void add_interest() {
        balance += balance * rate / 100;
    }

private:
    int rate;
};

int main() {
    int initial, rate;
    std::cin >> initial >> rate;

    SavingsAccount account(initial, rate);

    int q;
    std::cin >> q;

    while (q--) {
        std::string op;
        std::cin >> op;

        if (op == "DEPOSIT") {
            int x;
            std::cin >> x;
            account.deposit(x);
        } else if (op == "WITHDRAW") {
            int x;
            std::cin >> x;
            account.withdraw(x);
        } else if (op == "INTEREST") {
            account.add_interest();
        } else if (op == "BALANCE") {
            std::cout << account.get_balance() << '\n';
        }
    }

    std::cout << account.get_balance() << '\n';
    return 0;
}
```

## 复杂度

- 每条操作 `O(1)`；
- 空间 `O(1)`。

## 易错点

- 把 `balance` 设为 `private`，派生类无法直接访问；应设为 `protected`；
- 取款时忘记判断余额，出现负余额；
- 利息用浮点计算，与题目「丢弃小数」不一致；整数除法正好满足；
- 忘记最后再输出一次余额。