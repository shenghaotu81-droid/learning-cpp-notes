---
layout: default
title: Robot Energy Management
nav_exclude: true
---

# Robot Energy Management

难度：中等
知识点：类与对象；继承；多态；共享指针

## 题意

有两种机器人：清洁机器人 `CLEANING` 和配送机器人 `DELIVERY`，都有能量值。

实现抽象基类 `Robot`：

- 纯虚函数 `int energyCost(int units) const`；
- `bool runTask(int units)`：计算消耗，能量足够则扣除并返回 `true`，否则不变并返回 `false`；
- `int getEnergy() const` 返回剩余能量。

两个派生类：

- `CleaningRobot`：消耗 `2 × units`；
- `DeliveryRobot`：消耗 `3 × units + 2`。

主程序读入机器人和操作，输出：

- `TASK i units`：`SUCCESS` 或 `FAILED`；
- `RECHARGE i amount`：不输出；
- `STATUS i`：输出机器人 `i` 的能量；
- `TOTAL`：输出所有机器人能量总和。

最后再输出一次总能量。

## 输入

第一行 `N Q`。

接下来 `N` 行：`type initialEnergy`，`type` 为 `CLEANING` 或 `DELIVERY`。

接下来 `Q` 行，每行一条操作。

约束：`1 ≤ N ≤ 100`，`0 ≤ Q ≤ 1000`，能量范围 0–10000，`units` 1–1000。

## 输出

按操作输出；最后一行输出总能量。

## 样例

输入：

```
2 8
CLEANING 10
DELIVERY 10
TASK 1 3
TASK 2 2
TASK 2 1
RECHARGE 2 5
TASK 2 1
STATUS 1
TOTAL
TASK 1 2
```

输出：

```
SUCCESS
SUCCESS
FAILED
SUCCESS
4
6
SUCCESS
2
```

## 思路

- 基类保存 `protected int energy`，`runTask` 检查后扣除；
- 派生类只重写 `energyCost`；
- 用 `vector<shared_ptr<Robot>>` 保存机器人，方便统一处理；
- 操作编号从 1 开始，取下标时减一；
- 最后遍历一次求总能量。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <memory>
#include <string>
#include <vector>

class Robot {
public:
    explicit Robot(int energy) : energy(energy) {}
    virtual ~Robot() = default;

    virtual int energyCost(int units) const = 0;

    bool runTask(int units) {
        int cost = energyCost(units);
        if (energy >= cost) {
            energy -= cost;
            return true;
        }
        return false;
    }

    int getEnergy() const { return energy; }
    void recharge(int amount) { energy += amount; }

protected:
    int energy;
};

class CleaningRobot : public Robot {
public:
    explicit CleaningRobot(int energy) : Robot(energy) {}
    int energyCost(int units) const override { return 2 * units; }
};

class DeliveryRobot : public Robot {
public:
    explicit DeliveryRobot(int energy) : Robot(energy) {}
    int energyCost(int units) const override { return 3 * units + 2; }
};

int totalEnergy(const std::vector<std::shared_ptr<Robot>>& robots) {
    int total = 0;
    for (const auto& robot : robots) total += robot->getEnergy();
    return total;
}

int main() {
    int n, q;
    std::cin >> n >> q;

    std::vector<std::shared_ptr<Robot>> robots;
    for (int i = 0; i < n; ++i) {
        std::string type;
        int energy;
        std::cin >> type >> energy;
        if (type == "CLEANING") {
            robots.push_back(std::make_shared<CleaningRobot>(energy));
        } else {
            robots.push_back(std::make_shared<DeliveryRobot>(energy));
        }
    }

    while (q--) {
        std::string op;
        std::cin >> op;

        if (op == "TASK") {
            int i, units;
            std::cin >> i >> units;
            std::cout << (robots[i - 1]->runTask(units) ? "SUCCESS" : "FAILED") << '\n';
        } else if (op == "RECHARGE") {
            int i, amount;
            std::cin >> i >> amount;
            robots[i - 1]->recharge(amount);
        } else if (op == "STATUS") {
            int i;
            std::cin >> i;
            std::cout << robots[i - 1]->getEnergy() << '\n';
        } else if (op == "TOTAL") {
            std::cout << totalEnergy(robots) << '\n';
        }
    }

    std::cout << totalEnergy(robots) << '\n';
    return 0;
}
```

## 复杂度

- 每条操作 `O(1)`，`TOTAL` 为 `O(N)`；
- 空间 `O(N)`。

## 易错点

- `runTask` 在能量不足时误扣能量；
- 派生类 `energyCost` 漏 `const`；
- 操作编号忘记减一；
- 忘记最后再输出一次总能量。