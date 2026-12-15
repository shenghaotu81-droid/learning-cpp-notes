---
layout: default
title: Modify Array Elements
nav_exclude: true
---

# Modify Array Elements

难度：简单
知识点：函数与参数；值传递；引用；指针

## 题意

读入三个整数 `a0, a1, a2` 和一个整数 `K`，实现三个函数，分别用值传递、引用、指针给元素加上 `K`：

```cpp
int add_by_value(int x, int k);
void add_by_reference(int& x, int k);
void add_by_pointer(int* x, int k);
```

- `add_by_value` 返回 `x + k`，不修改原变量；
- `add_by_reference` 通过引用把 `k` 加到原变量；
- `add_by_pointer` 通过指针把 `k` 加到原变量。

主程序的行为：先输出 `add_by_value(a0, K)`；再对 `a1` 调用引用版本、对 `a2` 调用指针版本；最后输出修改后的三个元素。

## 输入

一行四个整数：`a0 a1 a2 K`。

## 输出

第一行输出 `add_by_value(a0, K)` 的返回值；

第二行输出修改后的 `a0 a1 a2`，以空格分隔。

## 样例

输入：

```
1 2 3 5
```

输出：

```
6
1 7 8
```

## 思路

三种传参的区别在函数内部：

- 值传递拿到副本，改副本不影响实参，所以 `a0` 保持 `1`，返回 `6`；
- 引用是别名，改 `x` 就是改 `a1`；
- 指针拿到地址，解引用后写回 `a2`。

## 标准答案（C++17）

```cpp
#include <iostream>

int add_by_value(int x, int k) {
    return x + k;
}

void add_by_reference(int& x, int k) {
    x += k;
}

void add_by_pointer(int* x, int k) {
    *x += k;
}

int main() {
    int a0, a1, a2, k;
    std::cin >> a0 >> a1 >> a2 >> k;

    std::cout << add_by_value(a0, k) << '\n';
    add_by_reference(a1, k);
    add_by_pointer(&a2, k);
    std::cout << a0 << ' ' << a1 << ' ' << a2 << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(1)`；
- 空间复杂度：`O(1)`。

## 易错点

- 在 `add_by_value` 里改正了 `x` 但没有 `return`；
- 把 `add_by_pointer` 写成 `x += k`，改的是指针本身而不是它指向的元素；
- 三个函数的参数类型写成一样，失去三种传参的对比意义。