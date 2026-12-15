---
layout: default
title: Lec06 Detailed Notes
parent: Lec06
grand_parent: UFUG2601 Lecture 笔记
nav_order: 1
---

# Detailed Notes

## UFUG2601 Lec06 — Class (Part 1)

### Detailed Notes / Learning Record

> **用途**：把「怎样把相关数据和行为打包成一个类型」讲透；这是面向对象的第一块地基。
> 
> 
> **主线**：struct/class → 封装 → 构造/析构 → 初始化列表 → 特殊构造函数 → 运算符重载 → Polynomial 案例。
> 
> **标记**：`[Course Core]` 本讲正式内容；`[Preview]` 后续展开；`[Supplement]` 为理解补充。
> 

---

## 1. 从一组相关变量到一个类型

### 1.1 为什么需要 struct？

假设要描述一个商品：名字、价格、评分。用三个独立变量：

```cpp
string best_name, next_name;
double best_price, next_price;
int best_score, next_score;
```

问题很明显：变量一多就难以维护；排序/传参时要把「属于同一个商品」的几个变量绑在一起；很容易出现「名字和价格错位」。

`struct` 把相关变量打包成一个类型：

```cpp
struct Product {
    string name;
    double price;
    int score;
};   // 别忘了分号

Product bestProduct, nextProduct;
bestProduct.name = "Alice";
```

- `struct` 里的变量叫**成员（member）**；
- `Product` 现在是一个**类型**，可以像 `int` 一样声明变量；
- 用 `.` 访问成员。

### 1.2 struct 与 class 的区别

C++ 中 `struct` 和 `class` 几乎等价，唯一区别是**默认访问权限**：

```cpp
struct Product {   // 默认 public
    string name;
};

class Product {    // 默认 private
    string name;
};
```

课程后面统一用 `class`；`struct` 多用于「只装数据、没有复杂行为」的小类型。

`union` 也是类似的结构，但它同一时刻只存一个成员（所有成员共享内存），本课程不展开。

### 1.3 从「并列数组」到「对象数组」

```cpp
void bubble_sort(vector<string>& names, vector<int>& ids) {
    // 比较 ids，交换 names 和 ids
}
```

这段代码能跑，但脆弱：

- 学生属性一多，就要维护多个平行数组；
- 任何一次交换漏掉一个数组，names 和 ids 就错位；
- 无法直接表达「按学生排序」。

用类之后：

```cpp
void bubble_sort(vector<Student>& stu) {
    if (stu.at(i).id > stu.at(i + 1).id) {
        std::swap(stu.at(i), stu.at(i + 1));
    }
}
```

所有属性天然绑定在一起，交换一个对象就是交换全部属性。

---

## 2. 封装：接口与实现分离

### 2.1 public / private

```cpp
class Product {
public:
    Product();
    void read();
    bool is_better_than(const Product& b) const;
    void print() const;

private:
    string name;
    double price;
    int score;
};
```

- **public**：类外可以访问，构成**接口**；
- **private**：只有类的成员函数可以访问，构成**实现**；
- `protected` 后面继承时再讲。

### 2.2 为什么要隐藏数据？

如果数据是 public：

```cpp
Time liftoff(19, 30, 0);
liftoff.hours = liftoff.hours + 6;   // 25 点？非法状态
```

对象可以被外部改成任意状态，类无法保证「时间永远合法」。

封装后只能通过成员函数改：

```cpp
liftoff.add_seconds(6 * 60 * 60);    // 函数内部保证进位/借位
```

> **Mental Model**：封装不是「藏起来不给你看」，而是**只允许通过受控入口修改**，从而保证对象始终处于合法状态。
> 

### 2.3 accessor 与 mutator

- **accessor（访问器）**：只读，不修改对象，通常 `const`：
    
    ```cpp
    int get_hours() const;
    ```
    
- **mutator（修改器）**：修改对象状态：
    
    ```cpp
    void read();
    void add_seconds(long s);
    ```
    

不是每个字段都需要 getter/setter；接口应该按「这个类对外提供什么能力」设计，而不是机械地给每个字段配一对函数。

### 2.4 const 成员函数

```cpp
void Product::print() const {
    cout << name << " " << price << " " << score;
}
```

- `const` 写在参数列表后，表示这个函数不修改对象；
- 声明和定义都要写 `const`；
- const 对象只能调用 const 成员函数；
- 只读接口应尽量标 `const`。

---

## 3. 对象、构造与析构

### 3.1 构造函数

构造函数在对象**创建时**自动调用，用来初始化对象：

```cpp
class Product {
public:
    Product();          // 默认构造
    Product(string n, double p, int s);
    // ...
};

Product::Product() {
    name = "Unknown";
    price = 0;
    score = 0;
}
```

- 构造函数**没有返回类型**；
- 只在创建对象时调用，不能当普通函数调用；
- 不能通过「再调用一次构造函数」重置对象；要重置就构造一个新对象再赋值。

### 3.2 默认构造函数

「默认构造函数」是**可以不传参数调用**的构造函数。

- 如果一个构造函数都没写，编译器生成一个**平凡的默认构造函数**（对内置类型不初始化，值是垃圾）；
- 一旦写了任何构造函数，编译器就不再生成默认构造函数；
- 想恢复：写 `Point2D() = default;`（要求成员可默认初始化）或写一个无参构造；
- 想禁止：写 `Point2D() = delete;`。

```cpp
class Point2D {
public:
    Point2D(int x, int y);
    Point2D() = default;    // 显式要求生成
    int x, y;
};

Point2D p;                  // 调用默认构造，x/y 未初始化
```

如果同时写「全缺省构造」和「无参构造」，无参调用会有歧义：

```cpp
Point2D(int x = 0, int y = 0);
Point2D() = default;
Point2D p;    // 两个都能无参调用 → 歧义
```

### 3.3 初始化列表

```cpp
Point2D::Point2D(int x, int y) : x(x), y(y) {}
```

冒号后面是**成员初始化列表**：

- 成员在进入函数体之前就已经初始化；
- 函数体内的 `this->x = x;` 是「先默认初始化，再赋值」；
- 对 `const` 成员、引用成员、没有默认构造的成员，**必须**用初始化列表；
- 初始化顺序只由**成员在类中声明的顺序**决定，与列表书写顺序无关。

```cpp
Point2D::Point2D(int val) : x(val), y(x) {}   // 危险：y 可能用到未初始化的 x
Point2D::Point2D(int val) : x(val), y(val) {} // 明确
```

### 3.4 委托构造

一个构造函数可以委托给另一个构造函数：

```cpp
Point2D::Point2D() : Point2D(0, 0) {}
Point2D::Point2D(const Point2D& p) : Point2D(p.x, p.y) {}
```

避免重复初始化逻辑。

### 3.5 转换构造与 explicit

只接受一个参数的构造函数会提供**隐式转换**：

```cpp
class Student {
public:
    Student(const string& name, int id = 0);
};

Student s1 = string("Alice");   // 隐式转换
Student s2 = "Alice";           // 可能两步转换，未必合法
```

如果不希望隐式转换，加 `explicit`：

```cpp
explicit Student(const string& name, int id = 0);
Student s3 = string("Alice");   // 现在不行，必须显式构造
```

> **Rule**：单参数构造函数默认加 `explicit`，除非你确实想要隐式转换。
> 

### 3.6 拷贝构造与赋值

```cpp
Point2D(const Point2D& p) : x(p.x), y(p.y) {}          // 拷贝构造
Point2D& operator=(const Point2D& p) {                 // 拷贝赋值
    x = p.x; y = p.y;
    return *this;
}
```

- **拷贝构造**：用已有对象**初始化一个新对象**；
- **拷贝赋值**：把一个已有对象的状态**覆盖**到另一个已有对象。

```cpp
Point2D p2 = p1;        // 拷贝构造
void foo(Point2D p);    // 按值传参 → 拷贝构造
foo(p2);
p2 = Point2D(2, 3);     // 拷贝赋值
```

编译器默认生成拷贝构造/赋值，做逐成员拷贝；如果类管理资源（指针、文件句柄），默认逐成员拷贝会出问题（浅拷贝），需要自己写（Rule of Three）。

### 3.7 析构函数

```cpp
~Point2D() {}
```

- 对象销毁时自动调用；
- 无参数、无返回值、不能重载；
- 默认析构不做事；
- 如果构造函数里申请了资源（`new`、打开文件），析构里要释放。

```cpp
~SinglyLinkedList() {
    while (head != nullptr) {
        Node* temp = head;
        head = head->next;
        delete temp;
    }
}
```

### 3.8 编译器默认提供的成员函数

如果没写，编译器会生成：

- 默认构造（有条件）；
- 拷贝构造；
- 拷贝赋值；
- 移动构造 / 移动赋值（C++11）；
- 析构。

一旦你手写了其中某些，编译器是否还生成其它函数，有具体规则（Rule of Five）；本讲先掌握「默认逐成员拷贝」和「析构负责释放」。

### 3.9 Rule of Three / Rule of Five

如果一个类**自己管理资源**（例如用 `new` 持有指针），默认的逐成员拷贝只是「复制指针值」，两个对象会指向同一块内存：

- 一个对象析构释放后，另一个对象的指针就悬空；
- 两个对象都析构时，同一块内存被 `delete` 两次。

这就是「浅拷贝」问题。经验规则：

- **Rule of Three**：需要自定义析构、拷贝构造、拷贝赋值中的任何一个，通常三个都要写；
- **Rule of Five**：C++11 再加上移动构造、移动赋值；
- **Rule of Zero**：能用 `std::string`、`std::vector`、智能指针等自动管理资源的成员，就不要自己写这五个函数。

```cpp
class Buffer {
public:
    explicit Buffer(size_t n) : data(new int[n]), size(n) {}
    ~Buffer() { delete[] data; }
    Buffer(const Buffer&) = delete;             // 禁止拷贝
    Buffer& operator=(const Buffer&) = delete;
private:
    int* data;
    size_t size;
};
```

> **Rule**：优先设计成「不需要自己管理资源」的类；必须管理时，把五个特殊成员函数想清楚。
> 

---

## 4. 成员函数的细节

### 4.1 this 指针

每个非静态成员函数都有一个隐藏参数 `this`，指向调用它的对象：

```cpp
Point2D::Point2D(int x, int y) {
    this->x = x;   // 区分成员 x 和参数 x
    this->y = y;
}
```

`this` 也可以用来返回当前对象：

```cpp
Point2D& operator=(const Point2D& p) {
    // ...
    return *this;
}
```

### 4.2 inline

```cpp
inline int Point2D::get_x() const { return x; }
```

- `inline` 建议编译器把函数体展开，减少调用开销；
- 只是**提示**，编译器可以忽略；
- 类内直接定义的成员函数默认视为 inline；
- 较长的实现通常放类外，避免头文件膨胀。

### 4.3 static 成员

```cpp
class Account {
public:
    Account(const string& name) : name(name) { ++account_cnt; }
    static int get_count() { return account_cnt; }
private:
    static int account_cnt;
    string name;
};

int Account::account_cnt = 0;   // 静态成员的定义
```

- 静态成员属于**类**，不属于某个对象；
- 所有对象共享同一份；
- 静态成员函数没有 `this`，不能访问非静态成员；
- 静态成员变量要在类外定义（C++17 起可用 `inline static` 在类内定义）。

### 4.4 运算符重载

```cpp
Point2D Point2D::operator+(const Point2D& rhs) const {
    return Point2D(x + rhs.x, y + rhs.y);
}
```

- 形式：`返回类型 operator@(参数)`；
- 一元运算符参数为空（`++/--` 的后缀版本有一个 `int` 哑参数）；
- 二元运算符的参数是右操作数；
- 至少有一个操作数是用户定义类型；
- `a + b` 等价于 `a.operator+(b)`。

当左操作数不是你的类时（例如 `cout << p`），要写成**非成员函数**：

```cpp
ostream& operator<<(ostream& os, const Point2D& p) {
    os << '(' << p.x << ", " << p.y << ')';
    return os;
}
```

返回 `ostream&` 是为了支持链式调用：

```cpp
cout << p1 << ", " << p2;
// 等价于 ((cout << p1) << ", ") << p2;
```

如果运算符需要访问 private 成员，可以声明为 `friend`：

```cpp
class Point2D {
    friend ostream& operator<<(ostream&, const Point2D&);
private:
    double x, y;
};
```

`friend` 不是成员函数，只是获得访问权限；不要滥用。

### 4.5 自增运算符的前缀与后缀

```cpp
Point2D& operator++();      // 前缀：++p
Point2D operator++(int);    // 后缀：p++，int 是哑参数
```

- 前缀返回引用，表示「改完后的自己」；
- 后缀返回**值**（修改前的副本），因为 `p++` 的值应该是自增前的旧值；
- 后缀的 `int` 参数只是用来和前缀版本区分，调用时不用传。

```cpp
Point2D& Point2D::operator++() {
    ++x; ++y;
    return *this;
}

Point2D Point2D::operator++(int) {
    Point2D old = *this;
    ++(*this);
    return old;
}
```

> **Rule**：不需要旧值时用前缀 `++p`，少一次拷贝。
> 

---

## 5. 综合案例：Polynomial

### 5.1 表示与不变量

用 `vector<int> coef` 存系数，`coef[i]` 是 x^i 的系数。

要保证的**不变量**：

- `coef.size() == degree + 1`；
- 最高位系数非 0（除非多项式就是 0）；
- 0 多项式表示为 `{0}`。

这些不变量由类自己维护，外部不能直接破坏——这就是封装的价值。

### 5.2 规范化 update()

```cpp
void Polynomial::update() {
    while (!coef.empty() && coef.back() == 0) coef.pop_back();
    if (coef.empty()) coef.push_back(0);
}
```

- 去掉高位 0；
- 如果全去掉了，保留一个 0；
- 应该是 private，外部不应调用。

### 5.3 构造与打印

```cpp
Polynomial::Polynomial() : coef({0}) {}
Polynomial::Polynomial(const vector<int>& v) : coef(v) { update(); }
```

打印要处理：

- 系数 1 / −1 省略；
- 正系数前加 `+`；
- 0 系数跳过；
- 常数项单独处理；
- 多项式为 0 时输出 `0`。

### 5.4 加法、乘法、相等

```cpp
Polynomial Polynomial::operator+(const Polynomial& rhs) const {
    Polynomial ret = *this;
    ret.reserve(rhs.coef.size());
    for (int i = 0; i < rhs.coef.size(); ++i)
        ret.coef.at(i) += rhs.coef.at(i);
    ret.update();
    return ret;
}
```

乘法用双重循环，结果长度最多 `lhs.size + rhs.size - 1`，最后 `update()`。

相等比较依赖「每个多项式只有唯一表示」：

```cpp
bool Polynomial::operator==(const Polynomial& rhs) const {
    return coef == rhs.coef;
}
```

### 5.5 测试驱动

```cpp
assert(p0 + p0 == p0);
assert(p1 + p2 == p0);
assert(p3 * p3 == p6);
```

先写测试，再实现；测试失败时用 `to_string()` 输出可读信息，比「对象不相等」有用得多。

---

## 6. 考场速查

| 主题 | 常见考法 | 陷阱 |
| --- | --- | --- |
| struct vs class | 默认访问权限 | struct 默认 public，class 默认 private |
| 封装 | 哪些代码能编译 | private 成员只能成员函数访问 |
| 构造函数 | 调用时机/重载 | 无返回类型；不能显式调用重置 |
| 默认构造 | 是否生成 | 写了别的构造就不生成 |
| `= default`/`= delete` | 语法判断 | 全缺省 + 无参同时存在会歧义 |
| 初始化列表 | 执行顺序 | 按声明顺序，不按书写顺序 |
| 委托构造 | 语法 | 冒号后调用另一个构造函数 |
| explicit | 是否允许隐式转换 | 单参数构造默认应 explicit |
| 拷贝构造 vs 赋值 | 判断调用哪个 | 新对象 = 拷贝构造；已有对象 = 赋值 |
| 析构 | 调用时机 | 负责释放资源 |
| const 成员函数 | 能否调用/修改 | const 对象只能调 const 成员 |
| static 成员 | 属于类/对象 | 静态函数无 this |
| 运算符重载 | 写法/等价调用 | 左操作数不是类时用非成员 |
| friend | 访问权限 | 不是成员函数 |

### 术语表

| 英文 | 中文 |
| --- | --- |
| class / struct | 类 / 结构体 |
| object / instance | 对象 / 实例 |
| member variable / function | 成员变量 / 成员函数 |
| interface / implementation | 接口 / 实现 |
| encapsulation | 封装 |
| accessor / mutator | 访问器 / 修改器 |
| constructor / destructor | 构造函数 / 析构函数 |
| default constructor | 默认构造函数 |
| copy constructor | 拷贝构造函数 |
| assignment operator | 赋值运算符 |
| initializer list | 初始化列表 |
| delegating constructor | 委托构造函数 |
| converting constructor | 转换构造函数 |
| operator overloading | 运算符重载 |
| friend function | 友元函数 |
| invariant | 不变量 |

> **下一讲**：Class (Part 2) —— 移动语义、多文件工程。
>