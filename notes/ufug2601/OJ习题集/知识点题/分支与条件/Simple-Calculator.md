---
layout: default
title: Simple Calculator
nav_exclude: true
---

# Simple Calculator

难度：简单
知识点：分支与条件；函数；浮点数

## 题意

读入两个浮点数 `a`、`b` 和一个运算符 `op`，输出 `a op b` 的结果。

支持 `+`、`-`、`*`、`/`。

- 如果 `op` 不是这四个字符，输出 `Error: Invalid operator`；
- 如果是除法且 `b == 0`，输出 `Error: Division by zero`。

## 输入

一行：`a b op`，以空格分隔。

## 输出

计算结果，或对应的错误信息。

## 样例

输入：

```
5.5 3.2 +
```

输出：

```
8.7
```

## 思路

把运算封装成函数 `double calculate(double a, double b, char op)`：

- `switch` 按 `op` 分支；
- 除法前检查 `b == 0`；
- 非法运算符返回一个错误标记，由 `main` 输出错误信息。

为了不把错误信息和数值混在一起，函数返回 `bool` 表示是否成功，结果通过引用参数带回；下面给出完整程序。

## 标准答案（C++17）

```cpp
#include <iostream>

bool calculate(double a, double b, char op, double& result) {
    switch (op) {
        case '+': result = a + b; return true;
        case '-': result = a - b; return true;
        case '*': result = a * b; return true;
        case '/':
            if (b == 0) return false;
            result = a / b;
            return true;
        default:
            return false;
    }
}

int main() {
    double a, b;
    char op;
    std::cin >> a >> b >> op;

    if (op != '+' && op != '-' && op != '*' && op != '/') {
        std::cout << "Error: Invalid operator\n";
        return 0;
    }

    double result;
    if (!calculate(a, b, op, result)) {
        std::cout << "Error: Division by zero\n";
    } else {
        std::cout << result << '\n';
    }
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(1)`；
- 空间复杂度：`O(1)`。

## 易错点

- 除法前不检查 `b == 0`；
- 把 `=` 写成 `==`，或 `==` 写成 `=`；
- 错误信息大小写或标点不一致；
- 浮点数用整数读入。