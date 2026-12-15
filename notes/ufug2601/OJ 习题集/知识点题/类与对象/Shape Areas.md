---
layout: default
title: Shape Areas
nav_exclude: true
---

# Shape Areas

难度：简单
知识点：类与对象；继承；多态

## 题意

定义一个抽象基类 `Shape`，包含纯虚函数 `virtual int area() const = 0` 和虚析构函数。实现两个派生类：

- `Rectangle(int width, int height)`：面积 `width × height`；
- `Square(int side)`：面积 `side × side`。

主程序读入 `N` 个形状，每行是 `R w h` 或 `S a`，通过 `Shape*` 调用 `area()`，按输入顺序输出每个面积。

## 输入

第一行一个整数 `N`（`1 ≤ N ≤ 100`）。接下来 `N` 行：`R w h` 或 `S a`。边长均为 1–1000 的整数。

## 输出

每个形状的面积占一行。

## 样例

输入：

```
4
R 3 4
S 5
R 2 7
S 1
```

输出：

```
12
25
14
1
```

## 思路

- `Shape` 只提供接口，不能实例化；
- 两个派生类用 `public` 继承并重写 `area()`；
- 基类析构必须是 `virtual`；
- 主程序用基类指针接收派生对象，调用后释放。

## 标准答案（C++17）

```cpp
#include <iostream>

class Shape {
public:
    virtual int area() const = 0;
    virtual ~Shape() = default;
};

class Rectangle : public Shape {
public:
    Rectangle(int width, int height) : width(width), height(height) {}
    int area() const override { return width * height; }
private:
    int width, height;
};

class Square : public Shape {
public:
    explicit Square(int side) : side(side) {}
    int area() const override { return side * side; }
private:
    int side;
};

int main() {
    int n;
    std::cin >> n;

    while (n--) {
        char type;
        std::cin >> type;

        Shape* shape = nullptr;
        if (type == 'R') {
            int w, h;
            std::cin >> w >> h;
            shape = new Rectangle(w, h);
        } else {
            int a;
            std::cin >> a;
            shape = new Square(a);
        }

        std::cout << shape->area() << '\n';
        delete shape;
    }
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(N)`；
- 空间复杂度：`O(1)`。

## 易错点

- `area()` 忘记 `= 0` 或 `virtual`；
- 派生类漏 `const`；
- 基类析构不是虚函数；
- 忘记 `delete`。