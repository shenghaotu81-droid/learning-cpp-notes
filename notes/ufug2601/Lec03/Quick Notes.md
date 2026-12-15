---
layout: default
title: Lec03 Quick Notes
parent: Lec03
grand_parent: UFUG2601 Lecture 笔记
nav_order: 2
---

# Quick Notes

## UFUG2601 Lec03 — Control Flow & Function

### Quick Review / Master Note

> **定位**：5–10 分钟恢复整讲；不替代 Detailed。
**主线**：if/else → switch → while → for → 跳转 → 函数 → 模块化/测试。
**保留**：知识骨架 / 关键机制 / 代表代码 / 易混点 / OJ 高频点。
> 

---

## 1. 一页地图

```
控制流与函数
├── 控制流三类：顺序 / 选择 / 重复（+ 跳转）
├── if / else
│   ├── 三种形态；条件转 bool（0 假，非 0 真）
│   ├── 链式比较：0<=x<=5 恒真 → 用 &&
│   ├── 悬垂 else：属于最近 if → 始终加花括号
│   ├── 短路：右侧可能不执行
│   └── 浮点比较用 EPS
├── switch
│   ├── 整型/字符/枚举，等值分支
│   ├── case 必须是编译期常量
│   ├── 漏 break 会贯穿
│   └── case 不是独立作用域：定义变量要加 {}
├── while
│   ├── 三要素：初始化 / 条件 / 更新
│   ├── off-by-one：先定义变量含义
│   ├── 死循环：忘记更新
│   └── 哨兵值 / cin 失败结束
├── for
│   ├── 顺序：初始化 → 条件 → 体 → 更新
│   ├── 循环变量作用域只在 for 内
│   └── break / continue；goto 不用
├── 函数
│   ├── 黑盒：名字 + 参数 + 返回类型
│   ├── 参数是拷贝
│   ├── 默认参数从右往左连续
│   ├── 所有分支都要 return
│   ├── 多返回值：tuple
│   ├── 全局 / 局部 / 遮蔽
│   ├── 重载：精确 > 提升 > 转换；歧义报错
│   └── 递归：必须有终止条件
└── 模块化：小函数、assert、调试器、TDD
```

---

## 2. if / else

```cpp
if (score >= 60) {
    std::cout << "pass";
} else if (score >= 0) {
    std::cout << "fail";
} else {
    std::cout << "invalid";
}
```

- 条件转 `bool`：0 为 false，非 0 为 true；`'\0'` 为 false，`'0'`（48）为 true；
- **始终加花括号**，避免悬垂 else。

### 常见错误

```cpp
if (0 <= x <= 5)          // 等价于 (0<=x)<=5，恒真
if (0 <= x && x <= 5)     // 正确
```

```cpp
if (num > 9)
    if (num > 99) ...
    else ...              // else 属于内层 if
```

### 短路与浮点

```cpp
if (p != nullptr && p->value > 0)   // 依赖短路
if (std::abs(r * r - 2) < 1e-9)     // 浮点用 EPS
```

> **OJ Warning**：不要把必须执行的副作用放在 `&&`/`||` 右侧。
> 

---

## 3. switch

```cpp
switch (digit) {
case 0: {
    std::string name = "zero";
    break;
}
case 1:
    break;
default:
    break;
}
```

- `case` 必须是**整型常量表达式**；变量不行；
- 漏 `break` 会贯穿到下一个 case；
- `case` 不是独立作用域，定义变量要加 `{}`；
- 适合「多个等值分支」，范围判断用 if。

---

## 4. while

```cpp
double balance = initial;
int year = 0;
while (balance < 2 * initial) {
    balance *= (1 + rate / 100);
    ++year;
}
```

三要素：

1. 初始化；
2. 条件；
3. 更新（最容易漏）。

### 哨兵与 EOF

```cpp
double sum = 0, val;
std::cin >> val;
while (val != -1) {
    sum += val;
    std::cin >> val;
}
```

- 哨兵值不能与合法数据冲突；
- 也可用 `while (std::cin >> val)` 读到 EOF；
- OJ 多数先给数据个数，不考 EOF。

> **Rule**：写循环前先定义「变量含义、从几开始、到几结束」。
> 

---

## 5. for 与跳转

```cpp
for (int i = start; i < end; ++i) {
    // 初始化 → 条件 → 体 → 更新
}
```

- `i` 只在 for 内可见；
- 不要在循环体里改索引；
- 不要用 `rate != 10` 这种浮点/不等终点条件。

```cpp
for (int i = 0; i < 5; ++i) {
    if (i == 3) break;      // 012
}
for (int i = 0; i < 5; ++i) {
    if (i == 3) continue;   // 0124
}
```

`goto` 不用。

---

## 6. 函数

```cpp
double future_value(double initial, double p, int n = 20) {
    return initial * std::pow(1 + p / 100, n);
}
```

- 函数 = 返回类型 + 名字 + 参数列表 + 函数体；
- 参数是**拷贝**：改形参不影响实参；
- 默认参数从右往左连续；
- 非 void 函数所有分支都要 `return`；
- 多返回值用 `std::tuple`（或结构体）。

### 全局 / 局部

```cpp
int cnt = 0;          // 全局，所有函数可见
void click() { ++cnt; }

void set_val2(int val) {
    int cnt = val;    // 局部，遮蔽全局
}
```

### 重载

```cpp
int add(int, int);
double add(double, double);

add(3, 5);      // int
add(3.0, 5.0);  // double
add(3, 5.0);    // 歧义：编译错误
```

规则：**精确匹配 > 提升 > 转换**；仅返回类型不同不算重载。

### 递归

```cpp
int factorial(int n) {
    if (n <= 1) return 1;
    return n * factorial(n - 1);
}
```

必须有终止条件，否则栈溢出。

---

## 7. 模块化与测试

- 小函数、单一职责、接口清晰；
- 不要把值硬编码，参数化；
- 单元测试用 `assert`：

```cpp
assert(int_name(19) == "nineteen");
```

- 测试覆盖正常路径、边界值、非法输入；
- 调试器：断点、单步、观察变量、调用栈；
- 先最小复现，再验证假设。

---

## 8. 高频易错速查

| 问题 | 正确理解 |
| --- | --- |
| `0 <= x <= 5` | 恒真，要拆成两个比较 |
| 悬垂 else | 属于最近 if，始终加花括号 |
| switch 漏 break | 贯穿到下一分支 |
| case 内定义变量 | 加 `{}` 建作用域 |
| case 用变量 | 必须是编译期常量 |
| while 忘记更新 | 死循环 |
| off-by-one | 初始化/条件/计数含义不一致 |
| 哨兵值 | 不能与合法数据冲突 |
| for 体里改索引 | 容易跳过元素 |
| 值传递改实参 | 改的是副本 |
| 缺少 return | 未定义行为/警告 |
| 重载歧义 | 没有唯一最佳匹配 |
| 递归无终止 | 栈溢出 |