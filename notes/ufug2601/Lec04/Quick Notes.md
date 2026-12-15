---
layout: default
title: Lec04 Quick Notes
parent: Lec04
grand_parent: UFUG2601 Lecture 笔记
nav_order: 2
---

# Quick Notes

## UFUG2601 Lec04 — Vector, Array, Pointer, Reference

### Quick Review / Master Note

> **定位**：5–10 分钟恢复整讲；不替代 Detailed。
**主线**：vector → 引用 → 指针 → C 数组 → 字符数组 → 二维结构。
**保留**：知识骨架 / 关键机制 / 代表代码 / 易混点 / OJ 高频点。
> 

---

## 1. 一页地图

```
Vector / Array / Pointer / Reference
├── 为什么：一串同类型元素 + 下标访问
├── vector
│   ├── 声明/初始化：vector<int> v{...}; v(n); v(n, val);
│   ├── 访问：at() 检查，[] 不检查
│   ├── 常用：size / empty / back / push_back / pop_back
│   ├── 范围 for：auto / const auto&
│   ├── 扩容：capacity 翻倍，指针/迭代器失效
│   └── erase/insert 中间操作 O(n)；无序删除 O(1)
├── vector 作参数/返回
│   ├── 按值 = 拷贝整个容器
│   ├── const T& = 只读不拷贝
│   ├── T& = 可修改实参
│   └── 返回 vector 安全（RVO/移动）
├── 引用
│   ├── 别名：int& r = x;
│   ├── 必须初始化、不能改绑、不能为空
│   ├── 参数：void f(int& x)
│   └── 只读：const T&
├── 指针
│   ├── & 取地址，* 解引用
│   ├── 可空、可改绑
│   ├── 数组名退化为首元素指针
│   ├── 指针算术按元素大小
│   └── 野指针 / 悬空指针
├── C 数组
│   ├── 长度编译期常量、不能扩容
│   ├── 需 companion size
│   ├── 作参数退化为指针，丢容量
│   ├── 不能返回局部数组
│   └── 字符数组以 '\0' 结尾
└── 二维
    ├── vector<vector<int>>
    ├── 二维数组按行连续
    └── 参数除第一维外都要长度
```

---

## 2. vector 基础

```cpp
#include <vector>

std::vector<int> v1;                 // 空
std::vector<int> v2{2, 3, 5, 7};     // 列表初始化
std::vector<int> v3(4);              // 4 个 0
std::vector<int> v4(4, 10);          // 4 个 10
std::vector<int> v5(v2);             // 拷贝
```

### 访问

```cpp
v.at(3);      // 边界检查，越界抛 out_of_range
v[3];         // 不检查，越界是 UB
```

调试优先 `at()`。

### 常用函数

| 函数 | 作用 |
| --- | --- |
| `size()` | 元素个数 |
| `empty()` | 是否为空 |
| `back()` | 最后一个元素 |
| `push_back(x)` | 尾部追加 |
| `pop_back()` | 删除尾部 |
| `clear()` | 清空 |

### 范围 for

```cpp
for (auto x : v) { }          // 拷贝
for (auto& x : v) { x *= 2; } // 可修改
for (const auto& x : v) { }   // 只读不拷贝
```

### 扩容

- `push_back` 满时申请更大内存并搬移元素；
- 均摊 O(1)；
- 扩容后所有指向元素的指针/引用/迭代器失效；
- 可 `reserve(n)` 预留。

> **OJ Warning**：持有 `&amp;v[i]` 时不要 `push_back`。
> 

### 删除/插入

```cpp
v.erase(v.begin() + i);      // O(n)
v.insert(v.begin() + i, x);  // O(n)

// 顺序不重要时 O(1)
v.at(i) = v.back();
v.pop_back();
```

---

## 3. vector 作参数与返回

```cpp
double average(std::vector<double> v);              // 拷贝整个容器
double average(const std::vector<double>& v);       // 只读不拷贝（推荐）
void multiply_by_2(std::vector<int>& v);            // 可修改实参
```

- 按值：改的是副本，且复制代价高；
- `const T&`：只读、零拷贝；
- `T&`：修改调用者的对象；
- 返回 vector 安全（RVO/移动），不要返回局部数组的指针。

---

## 4. 引用

```cpp
int val = 5;
int& ref = val;    // ref 是 val 的别名
ref = 8;           // val 变成 8
```

- 必须初始化；
- 不能改绑到别的变量；
- 不能为空；
- 参数示例：

```cpp
void swap(int& a, int& b) {
    int t = a; a = b; b = t;
}
```

|  | 引用 | 指针 |
| --- | --- | --- |
| 初始化 | 必须 | 可不 |
| 改绑 | 不能 | 能 |
| 空值 | 不能 | 能 |
| 语法 | `r` | `*p` |

> **Rule**：能表达别名就用引用；需要可空/可改绑才用指针。
> 

---

## 5. 指针

```cpp
int val = 10;
int* p = &val;     // 取地址
*p = 5;            // 解引用并写
```

- `&x` 取地址，`*p` 访问指向对象；
- 指针可空、可改绑；
- 未初始化 = 野指针；指向已销毁对象 = 悬空指针；
- 使用前检查 `nullptr`。

### 指针与数组

```cpp
int arr[10] = {2, 3, 5, 7};
int* p = arr;        // 等价 &arr[0]
int* q = arr + 1;    // 指向 arr[1]
```

- 数组名退化为首元素指针；
- 指针算术按**元素大小**前进；
- `sizeof(arr)` 是整个数组，`sizeof(p)` 是指针大小；
- 数组名不能自增，指针可以。

```cpp
int get_size(double a[10]) { return sizeof(a); }   // 8，不是 80
```

### const 指针

```cpp
const int* p1;         // 不能改指向对象
int* const p2;         // 不能改指向
const int* const p3;   // 都不能改
```

---

## 6. C 数组

```cpp
constexpr int CAPACITY = 80;
int scores[CAPACITY];
int size = 0;          // 实际用了多少
```

- 长度必须是编译期常量；
- 不能扩容；
- 必须自己维护 size；
- 作参数退化为指针，容量丢失：

```cpp
double maximum(double a[], int size);
// 等价 double maximum(double* a, int size);
```

- 不要返回局部数组（悬空指针）；
- 需要返回数组时，让调用者传入输出数组，或用 `std::vector`。

### 字符数组

```cpp
char greeting[] = "Hello";   // 实际 6 字节：H e l l o \0
```

- 字符串以 `'\0'` 结尾；
- `strlen` 不算 `'\0'`；
- 声明时给 `'\0'` 留空间：`char s[MAX + 1];`
- 现代 C++ 优先 `std::string`。

```cpp
std::string a = "Hello";
const char* s = a.c_str();
std::string b = s;
```

### 二维

```cpp
std::vector<std::vector<int>> v(n, std::vector<int>(m));

for (const auto& row : v) {
    for (auto x : row) std::cout << x << ' ';
}
```

- 二维数组按行连续；
- 作参数时第二维长度必须写：`double a[][10]`；
- 二维 vector 遍历用 `const auto&`，避免复制整行。

---

## 7. 高频易错速查

| 问题 | 正确理解 |
| --- | --- |
| `v[5]` 越界 | UB；用 `at()` 检查 |
| 空 vector `back()` | UB，先判 `empty()` |
| `push_back` 后旧指针 | 扩容后失效 |
| 按值传 vector | 拷贝 + 改副本 |
| `const T&` 参数 | 不能修改 |
| 引用未初始化 | 语法错误 |
| 引用改绑 | 不允许 |
| 函数参数 `sizeof` | 得到指针大小 |
| 返回局部数组 | 悬空指针 |
| 字符数组长度 | 给 `'\0'` 留位 |
| 二维数组参数 | 第二维长度必写 |
| 二维 vector `auto` | 复制整行 |