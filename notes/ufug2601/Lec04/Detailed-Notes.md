---
layout: default
title: Lec04 Detailed Notes
parent: Lec04
grand_parent: UFUG2601 Lecture 笔记
nav_order: 1
---

# Detailed Notes

## UFUG2601 Lec04 — Vector, Array, Pointer, Reference

### Detailed Notes / Learning Record

> **用途**：把「一串同类型元素怎么存、怎么传、怎么改」讲透；这也是后面字符串、容器、动态内存的地基。
> 
> 
> **主线**：vector 基础 → vector 作参数/返回 → 引用 → 指针 → C 数组 → 字符数组 → 二维结构。
> 
> **标记**：`[Course Core]` 本讲正式内容；`[Preview]` 后续展开；`[Supplement]` 为理解补充。
> 

---

## 1. 为什么需要容器？

如果要存 5 个成绩，可以写 5 个变量：

```cpp
int score_1, score_2, score_3, score_4, score_5;
int sum = score_1 + score_2 + score_3 + score_4 + score_5;
```

但 500 个、5000 个呢？变量名无法循环，也无法统一处理。我们需要一种**用下标访问同类型元素集合**的机制：

```cpp
std::vector<int> scores(5);
int sum = 0;
for (int i = 0; i < 5; ++i) {
    sum += scores.at(i);
}
```

`vector` 是标准库提供的**动态数组**：元素类型相同、连续存放、可以增长/缩小。

---

## 2. vector 基础

### 2.1 声明与初始化

```cpp
#include <vector>

std::vector<int> v1;                  // 空
std::vector<int> v2{2, 3, 5, 7};      // 列表初始化
std::vector<int> v3(4);               // 4 个 0
std::vector<int> v4(4, 10);           // 4 个 10
std::vector<int> v5(v2);              // 拷贝
```

- `vector<type>` 是模板：尖括号里写元素类型；
- `(n)` 是「n 个默认值」，`(n, val)` 是「n 个 val」；
- `{...}` 是列表初始化，元素就是列出的值。

### 2.2 访问：`at()` 与 `[]`

```cpp
std::vector<int> scores{98, 99, 97, 97, 98};

std::cout << scores.at(3);   // 97
scores.at(3) += 2;           // 99
```

- `at(i)` 会做**边界检查**，越界抛 `std::out_of_range`；
- `scores[i]` 不检查，越界是**未定义行为**；
- 调试阶段优先用 `at()`，能更早暴露错误。

```cpp
std::vector<int> scores(5);
std::cout << scores[5];      // 越界，可能读到垃圾
std::vector<int> scores2;
scores2[0] = 10;             // 空 vector 越界写，危险
```

### 2.3 常用成员函数

| 函数 | 作用 |
| --- | --- |
| `size()` | 元素个数 |
| `empty()` | 是否为空 |
| `back()` | 最后一个元素（等价 `at(size()-1)`） |
| `push_back(val)` | 尾部追加，size + 1 |
| `pop_back()` | 删除尾部，size − 1 |
| `clear()` | 清空所有元素 |

```cpp
std::vector<int> v(2);
for (int i = 0; i < 4; ++i) {
    v.push_back(i * 100);
    std::cout << i << ", " << v.size() << "\n";
}
while (!v.empty()) {
    std::cout << v.back() << ", " << v.size() << "\n";
    v.pop_back();
}
```

`push_back` 可能触发扩容：容量不够时重新分配一块更大的内存，把旧元素搬过去。均摊下来仍是 O(1)，但**扩容会让所有指向元素的指针/迭代器失效**。

> **Rule**：遍历时不要 `push_back`/`pop_back` 修改 size；需要边遍历边删，用索引从后往前或 `erase` 返回值。
> 

### 2.4 范围 for 循环

```cpp
std::vector<int> v{0, 1, 2, 3, 4, 5};

for (auto i : v) {          // 按值拷贝，i 是 int
    std::cout << i << ' ';
}

for (auto& i : v) {         // 按引用，可修改原元素
    i *= 2;
}
```

- 不需要下标时优先用范围 for；
- 只读时用 `const auto&` 避免拷贝；
- 元素是 `int` 这种小类型时，`auto` 按值即可。

### 2.5 扩容、容量与预留

`vector` 的 `size()` 是「当前元素个数」，`capacity()` 是「已分配空间能放多少个」。`push_back` 时如果 `size == capacity`，vector 会：

1. 申请一块更大的内存（通常是原来的 2 倍）；
2. 把旧元素搬过去；
3. 释放旧内存。

```cpp
std::vector<int> v;
std::cout << v.capacity();   // 通常是 0 或很小
v.push_back(1);
std::cout << v.capacity();   // 可能变成 1、2、4……
```

扩容的均摊代价是 O(1)，但**扩容那一刻所有指向元素的指针、引用、迭代器都会失效**。如果事先知道大概要放多少元素，可以预留：

```cpp
std::vector<int> v;
v.reserve(1000);      // 预留容量，不改变 size
```

> **OJ Warning**：不要在持有 `&amp;v[i]` 或迭代器时 `push_back`，扩容会让它们指向已释放的内存。
> 

### 2.6 删除与插入

```cpp
std::vector<int> v{10, 20, 30, 40};

v.erase(v.begin() + 1);        // 删除 20，后面元素前移
v.insert(v.begin() + 1, 15);   // 在 20 的位置插入 15
```

- `erase`/`insert` 需要迭代器（`v.begin()`）；
- 中间删除/插入要移动后面所有元素，代价 O(n)；
- 如果顺序不重要，删除可以用「末尾元素覆盖 + `pop_back`」做到 O(1)：

```cpp
void erase_unordered(std::vector<int>& v, int pos) {
    v.at(pos) = v.back();
    v.pop_back();
}
```

---

## 3. vector 作参数与返回值

### 3.1 按值传参的代价

```cpp
double average(std::vector<double> v) {   // 拷贝整个 vector
    double sum = 0;
    for (auto x : v) sum += x;
    return v.empty() ? 0 : sum / v.size();
}
```

按值传参会创建一份**新 vector**，把所有元素复制一遍；元素多时非常慢。

### 3.2 用 const 引用避免拷贝

```cpp
double average(const std::vector<double>& v) {
    double sum = 0;
    for (auto x : v) sum += x;
    return v.empty() ? 0 : sum / v.size();
}
```

- `&` 表示引用，不拷贝；
- `const` 表示函数不会修改它；
- 只读参数优先 `const T&`。

### 3.3 需要修改实参时用非 const 引用

```cpp
void multiply_by_2(std::vector<int>& vec) {
    for (int& x : vec) x *= 2;
}

std::vector<int> v{2, 3, 4};
multiply_by_2(v);           // v 变成 {4, 6, 8}
```

如果写成 `std::vector<int> vec`（按值），函数改的是副本，原 vector 不变。

### 3.4 返回 vector

```cpp
std::vector<int> range_filter(const std::vector<int>& v, int lo, int hi) {
    std::vector<int> ret;
    for (auto x : v) {
        if (lo <= x && x < hi) ret.push_back(x);
    }
    return ret;
}
```

返回局部 vector 是安全的：编译器会做返回值优化（RVO/移动），不会真的复制整个容器。

### 3.5 练习：找下标、判相等

```cpp
std::vector<int> find_all_between(const std::vector<double>& v, double lo, double hi) {
    std::vector<int> ret;
    for (int i = 0; i < v.size(); ++i) {
        if (lo <= v.at(i) && v.at(i) < hi) ret.push_back(i);
    }
    return ret;
}

bool equals(const std::vector<int>& a, const std::vector<int>& b) {
    if (a.size() != b.size()) return false;
    for (int i = 0; i < a.size(); ++i) {
        if (a.at(i) != b.at(i)) return false;
    }
    return true;
}
```

---

## 4. 引用：变量的别名

### 4.1 引用的语义

引用是已有变量的**别名**，不是新对象：

```cpp
int val = 5;
int& ref = val;        // ref 是 val 的别名

ref = 8;
std::cout << val;      // 8
```

- 引用必须在定义时绑定，之后不能改绑；
- 对引用做的操作，就是对原变量做的操作；
- 引用不占独立对象（实现上通常用地址实现，但语义上就是别名）。

### 4.2 引用作参数

```cpp
void swap(int& a, int& b) {
    int t = a;
    a = b;
    b = t;
}
```

调用 `swap(x, y)` 时，`a` 绑定到 `x`、`b` 绑定到 `y`，函数内的修改直接作用到实参。

> **Mental Model**：按值传参是「复制一份再改副本」；按引用传参是「给实参起个别名」。
> 

### 4.3 const 引用

```cpp
void print(const std::vector<int>& v) {
    for (auto x : v) std::cout << x << ' ';
}
```

- 不拷贝，避免大对象复制；
- `const` 保证函数不修改；
- 能接受临时对象/字面量。

### 4.4 引用与指针的区别

|  | 引用 | 指针 |
| --- | --- | --- |
| 是否必须初始化 | 是 | 否 |
| 能否改绑 | 否 | 能 |
| 能否为空 | 否 | 能（`nullptr`） |
| 语法 | `ref` 直接用 | `*p` 解引用 |
| 典型用途 | 参数、别名 | 动态内存、数组遍历、可选对象 |

> **Rule**：能用引用表达「别名」时，优先引用；需要「可空/可改绑」时才用指针。
> 

---

## 5. 指针：保存地址的变量

### 5.1 取地址与解引用

```cpp
int val = 10;
int* ptr = &val;      // ptr 保存 val 的地址

*ptr = 5;             // 通过地址写 val
std::cout << val;     // 5
```

- `&x`：取变量 `x` 的地址；
- `*p`：访问 `p` 指向的对象（解引用）；
- `int*` 读作「指向 int 的指针」。

### 5.2 指针与引用

```cpp
int val = 10;

int* p = &val;
*p = 5;               // val = 5

int& r = val;
r = 5;                // val = 5
```

引用的地址就是原变量的地址：

```cpp
int* p2 = &r;         // p2 与 p 指向同一地址
```

指针更灵活，但语法更重、容易空指针/野指针；引用更安全易读。

### 5.3 指针与数组

数组在内存中**连续存放**，数组名在大多数表达式里**退化为指向首元素的指针**：

```cpp
int arr[10] = {2, 3, 5, 7};
int* p1 = arr;          // 等价 &arr[0]
int* p2 = &arr[0];
int* p3 = arr + 1;      // 指向 arr[1]

std::cout << *p1;       // 2
std::cout << *p3;       // 3
```

指针算术以**元素大小**为单位：`arr + 1` 前进 `sizeof(int)` 字节。

### 5.4 数组与指针的区别

```cpp
int arr[10];
int* p = arr;

++p;        // 合法：p 指向下一个元素
++arr;      // 错误：数组名不是可修改的左值
```

- 数组名不能被赋值/自增；
- `sizeof(arr)` 是整个数组的字节数（10 × 4 = 40）；
- `sizeof(p)` 是指针本身的大小（64 位下 8 字节）；
- 数组作函数参数时会退化为指针，**丢失容量信息**。

```cpp
int get_size(double a[10]) {
    return sizeof(a);      // 8，不是 80
}
```

> **OJ Warning**：函数参数里的 `T a[]` 等价于 `T* a`，`sizeof` 得到的是指针大小，不是数组大小。必须额外传 `size`。
> 

### 5.5 const 指针与指向 const 的指针

```cpp
int x = 10;
const int* p1 = &x;      // 不能通过 p1 改 x；p1 可以指向别处
int* const p2 = &x;      // p2 不能改指向；可以改 x
const int* const p3 = &x; // 都不能改
```

读法：`const` 在 `*` 左边，修饰「指向的对象」；在 `*` 右边，修饰「指针本身」。

> **Rule**：只读参数用 `const T&amp;`；需要指针时，明确是「指向只读」还是「指针只读」。
> 

### 5.6 空指针与野指针

```cpp
int* p = nullptr;      // 明确为空
if (p != nullptr) {    // 使用前检查
    std::cout << *p;
}
```

- 未初始化的指针是**野指针**，解引用是未定义行为；
- 指针指向的对象被销毁后，指针变成**悬空指针**，不能再解引用；
- 优先用引用/容器，必须用指针时明确所有权。