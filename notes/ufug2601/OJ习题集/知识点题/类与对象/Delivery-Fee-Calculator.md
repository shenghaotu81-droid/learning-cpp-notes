---
layout: default
title: Delivery Fee Calculator
nav_exclude: true
---

# Delivery Fee Calculator

难度：简单
知识点：类与对象；继承；多态

## 题意

定义抽象基类 `Delivery`，包含虚函数 `int calculateFee() const`。实现两个派生类：

- `StandardDelivery(weight, distance)`：费用 `5 + 2 × weight + distance`；
- `ExpressDelivery(weight, distance)`：费用 `10 + 3 × weight + 2 × distance`。

主程序读入 `N` 个订单，每个订单是 `type weight distance`，输出每个订单费用，最后输出总费用。

## 输入

第一行一个整数 `N`（`1 ≤ N ≤ 1000`）。

接下来 `N` 行：`type weight distance`，`type` 为 `STANDARD` 或 `EXPRESS`。

约束：`1 ≤ weight ≤ 1000`，`0 ≤ distance ≤ 1000`。

## 输出

每个订单费用一行；最后一行总费用。

## 样例

输入：

```
3
STANDARD 2 4
EXPRESS 2 4
STANDARD 1 3
```

输出：

```
13
24
10
47
```

## 思路

- `Delivery` 保存 `protected` 的 `weight`、`distance`，构造函数初始化；
- 两个派生类重写 `calculateFee()`；
- 主程序用 `Delivery*` 接收派生对象，调用 `calculateFee()` 体现多态；
- 累加总费用并输出。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <string>

class Delivery {
public:
    Delivery(int weight, int distance) : weight(weight), distance(distance) {}
    virtual int calculateFee() const = 0;
    virtual ~Delivery() = default;

protected:
    int weight;
    int distance;
};

class StandardDelivery : public Delivery {
public:
    StandardDelivery(int weight, int distance) : Delivery(weight, distance) {}
    int calculateFee() const override {
        return 5 + 2 * weight + distance;
    }
};

class ExpressDelivery : public Delivery {
public:
    ExpressDelivery(int weight, int distance) : Delivery(weight, distance) {}
    int calculateFee() const override {
        return 10 + 3 * weight + 2 * distance;
    }
};

int main() {
    int n;
    std::cin >> n;

    int total = 0;
    while (n--) {
        std::string type;
        int weight, distance;
        std::cin >> type >> weight >> distance;

        Delivery* delivery = nullptr;
        if (type == "STANDARD") {
            delivery = new StandardDelivery(weight, distance);
        } else {
            delivery = new ExpressDelivery(weight, distance);
        }

        int fee = delivery->calculateFee();
        std::cout << fee << '\n';
        total += fee;
        delete delivery;
    }

    std::cout << total << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(N)`；
- 空间复杂度：`O(1)`。

## 易错点

- 忘记把 `calculateFee` 声明为 `virtual`；
- 派生类公式写错；
- 忘记累加总费用；
- 基类析构不是虚函数；
- 忘记 `delete`。