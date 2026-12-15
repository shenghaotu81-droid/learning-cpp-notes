---
layout: default
title: Mirror Mural
nav_exclude: true
---

# Mirror Mural

难度：简单
知识点：递归与回溯；数组；回文

## 题意

给定一个整数序列，判断它是否左右对称（回文序列）。空序列和只有一个元素的序列都算对称。要求用递归实现。

## 输入

第一行一个整数 `N`（`0 ≤ N ≤ 1000`），表示元素个数。

如果 `N > 0`，第二行包含 `N` 个整数；`N = 0` 时没有第二行。

## 输出

对称输出 `YES`，否则 `NO`。

## 样例

输入：

```
5
-3 0 8 0 -3
```

输出：

```
YES
```

## 思路

用两个下标 `left`、`right` 指向当前比较的一对元素：

- 如果 `left >= right`，所有对都匹配，返回 `true`；
- 如果 `a[left] != a[right]`，返回 `false`；
- 否则递归比较 `left + 1` 和 `right - 1`。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <vector>

bool is_mirror(const std::vector<int>& a, int left, int right) {
    if (left >= right) return true;
    if (a[left] != a[right]) return false;
    return is_mirror(a, left + 1, right - 1);
}

int main() {
    int n;
    std::cin >> n;

    std::vector<int> a(n);
    for (int i = 0; i < n; ++i) std::cin >> a[i];

    std::cout << (is_mirror(a, 0, n - 1) ? "YES" : "NO") << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(N)`；
- 空间复杂度：`O(N)`（递归栈，最坏 `N/2` 层）。

## 易错点

- `N = 0` 时仍然去读第二行；
- 递归终止条件写成 `left == right`，漏掉空序列；
- 比较时越界，忘记 `left >= right` 先返回。