---
layout: default
title: Lec06 Quick Notes
parent: Lec06
grand_parent: UFUG2601 Lecture 笔记
nav_order: 2
---

# Quick Notes

## UFUG2601 Lec06 — Class (Part 1)

### Quick Review / Master Note

> **定位**：5–10 分钟恢复整讲；不替代 Detailed。
**主线**：struct/class → 封装 → 构造/析构 → 初始化列表 → 特殊构造 → 运算符重载 → Polynomial。
**保留**：知识骨架 / 关键机制 / 代表代码 / 易混点 / 考试高频点。
> 

---

## 1. 一页地图

```
Class (Part 1)
├── struct / class
│   ├── 把相关变量打包成类型
│   ├── struct 默认 public；class 默认 private
│   └── 用 . 访问成员
├── 封装
│   ├── public = 接口；private = 实现
│   ├── accessor（只读） / mutator（修改）
│   ├── const 成员函数
│   └── 保证对象始终合法
├── 构造 / 析构
│   ├── 构造函数：无返回类型，创建时调用
│   ├── 默认构造：写了别的就不生成
│   ├── = default / = delete
│   ├── 初始化列表：真正初始化，按声明顺序
│   ├── 委托构造
│   ├── explicit 禁止隐式转换
│   ├── 拷贝构造 vs 赋值
│   └── 析构：释放资源
├── 成员细节
│   ├── this 指针
│   ├── inline（提示）
│   ├── static 成员（属于类）
│   └── 运算符重载 / friend / << 链式
└── Polynomial
    ├── 不变量：size = degree + 1，最高位非 0
    ├── update() 规范化
    ├── print / + / * / ==
    └── 测试驱动
```

---

## 2. struct 与 class

```cpp
struct Product {   // 默认 public
    string name;
    double price;
    int score;
};

class Student {    // 默认 private
public:
    string name;
    int id;
};
```

- 把「同属一个概念」的变量打包；
- 用 `.` 访问成员；
- struct 和 class 只差默认访问权限；
- 一堆平行数组容易错位，对象数组更安全。

---

## 3. 封装

```cpp
class Product {
public:
    Product();
    void read();                               // mutator
    bool is_better_than(const Product&) const;  // accessor
    void print() const;                         // accessor
private:
    string name;
    double price;
    int score;
};
```

- public：类外可访问；
- private：只有成员函数可访问；
- 数据私有，通过受控接口修改，保证合法状态；
- `const` 成员函数不修改对象；const 对象只能调 const 成员。

> **Rule**：接口按「能力」设计，不要机械地给每个字段配 getter/setter。
> 

---

## 4. 构造与析构

### 构造函数

```cpp
Product::Product() {
    name = "Unknown";
    price = 0;
    score = 0;
}
```

- 无返回类型；
- 创建对象时自动调用；
- 不能显式调用构造函数来重置对象。

### 默认构造

```cpp
Point2D() = default;   // 要求生成
Point2D() = delete;    // 禁止
```

- 一个构造函数都没写 → 编译器生成平凡默认构造（内置类型不初始化）；
- 写了别的构造函数 → 不再生成默认构造；
- 全缺省构造 + 无参构造同时存在 → 无参调用歧义。

### 初始化列表

```cpp
Point2D::Point2D(int x, int y) : x(x), y(y) {}
```

- 真正初始化；
- 顺序按**成员声明顺序**，不按书写顺序；
- const 成员、引用成员、无默认构造的成员必须用。

### 委托构造

```cpp
Point2D::Point2D() : Point2D(0, 0) {}
```

### explicit

```cpp
explicit Student(const string& name, int id = 0);
```

- 单参数构造函数默认会隐式转换；
- 不想转换就加 `explicit`。

### 拷贝构造 vs 赋值

```cpp
Point2D p2 = p1;        // 拷贝构造（新对象）
p2 = Point2D(2, 3);     // 拷贝赋值（已有对象）
```

- 拷贝构造：用已有对象初始化新对象；
- 赋值：覆盖已有对象；
- 默认逐成员拷贝；管理资源时要自己写（Rule of Three）。

### 析构

```cpp
~Point2D() {}
```

- 对象销毁时调用；
- 释放构造中申请的资源；
- 无参数、无返回值、不能重载。

---

## 5. 成员细节

### this

```cpp
Point2D::Point2D(int x, int y) {
    this->x = x;
    this->y = y;
}
```

隐藏参数，指向调用对象；可区分同名参数；可 `return *this`。

### inline

```cpp
inline int get_x() const { return x; }
```

只是提示；类内定义默认 inline。

### static

```cpp
class Account {
    static int account_cnt;
public:
    static int get_count() { return account_cnt; }
};
int Account::account_cnt = 0;
```

- 属于类，不属于对象；
- 所有对象共享；
- 静态函数没有 `this`。

### 运算符重载

```cpp
Point2D operator+(const Point2D& rhs) const;

ostream& operator<<(ostream& os, const Point2D& p) {
    os << '(' << p.x << ", " << p.y << ')';
    return os;
}
```

- `a + b` 等价 `a.operator+(b)`；
- 左操作数不是类时写非成员（如 `cout << p`）；
- 返回 `ostream&` 支持链式；
- 访问 private 时可用 `friend`。

---

## 6. Polynomial 案例

```cpp
class Polynomial {
public:
    Polynomial();
    Polynomial(const vector<int>& v);
    void print() const;
    Polynomial operator+(const Polynomial& rhs) const;
    Polynomial operator*(const Polynomial& rhs) const;
    bool operator==(const Polynomial& rhs) const;
private:
    vector<int> coef;
    void update();
};
```

不变量：

- `coef.size() == degree + 1`；
- 最高位非 0（0 多项式为 `{0}`）。

```cpp
void Polynomial::update() {
    while (!coef.empty() && coef.back() == 0) coef.pop_back();
    if (coef.empty()) coef.push_back(0);
}
```

- 加法：先 `reserve` 到较长长度，再逐位加，最后 `update`；
- 乘法：双重循环，结果长度最多 `lhs.size + rhs.size - 1`；
- 相等：依赖唯一表示，直接比较 `coef`；
- 测试驱动：先写 `assert`，失败时用 `to_string()` 输出可读信息。

---

## 7. 高频易错速查

| 问题 | 正确理解 |
| --- | --- |
| struct/class 默认权限 | public / private |
| private 成员访问 | 只能成员函数 |
| 构造函数返回类型 | 没有 |
| 默认构造是否生成 | 写了别的构造就不生成 |
| `= default`  • 无参构造 | 可能歧义 |
| 初始化列表顺序 | 按声明顺序 |
| explicit | 禁止隐式转换 |
| 拷贝构造 vs 赋值 | 新对象 / 已有对象 |
| const 成员函数 | const 对象只能调 const |
| static 成员 | 属于类，无 this |
| 运算符重载 | 左操作数非类时用非成员 |
| friend | 不是成员函数 |