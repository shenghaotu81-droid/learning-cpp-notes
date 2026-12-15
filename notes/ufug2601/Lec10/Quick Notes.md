---
layout: default
title: Lec10 Quick Notes
parent: Lec10
grand_parent: UFUG2601 Lecture 笔记
nav_order: 2
---

# Quick Notes

# UFUG2601 Lec10 — Inheritance & Polymorphism｜Quick Review

## UFUG2601 Lec10 — Inheritance & Polymorphism

### Quick Review / Master Note

> **定位**：5–10 分钟恢复整讲；不替代 Detailed。
**主线**：继承 → 多态 → 转型 → 切片 → 析构 → 抽象类 → 名称查找 → 多继承 → 底层 → OOP/SOLID → UML → 计算器。
**保留**：知识骨架 / 关键机制 / 代表代码 / 易混点。
> 

---

## 1. 一页地图

```
继承与多态
├── 继承（is-a）：把共性提到基类，差异留派生类
│   ├── 访问控制：public/protected 继承；private 成员永不可访问但占空间
│   ├── 成员继承：除构造、析构、赋值运算符外全部继承
│   └── 构造：基类 → 成员（声明序）→ 函数体；using Base::Base 可继承构造
├── 多态：静态类型决定"能不能调"，动态类型决定"执行哪版"
│   ├── 三条件：virtual + 指针/引用 + 派生类覆盖
│   ├── override 防手滑；虚函数一旦声明永久有效
│   └── 容器必须存指针（shared_ptr / unique_ptr）
├── 转型
│   ├── 向上（派生→基类）：隐式、安全
│   └── 向下（基类→派生）：dynamic_cast，指针失败 nullptr / 引用抛 bad_cast
├── 对象切片：按值持有派生对象 → 基类部分拷贝，多态失效
│   └── vector<Base> / emplace_back 都会切片
├── 析构：派生→基类，严格逆序；多态基类必须 virtual ~Base()
├── 抽象类：纯虚 = 0；不能实例化；接口 = 全纯虚 + 虚析构 + 无数据
├── final：类不能被继承 / 函数不能被覆盖
├── 名称查找（四步）
│   ├── 静态类型 → 找到名字即停（隐藏按名字发生）
│   ├── 再按参数挑版本
│   └── 虚函数 + 指针/引用 → 按动态类型
├── 多继承：两个基类子对象；同名歧义用 A:: 消解
│   ├── 菱形：两份共同基类 → 冗余 + 歧义
│   └── 虚继承：virtual public，只留一份；虚基类由最派生类初始化
├── 底层：vptr（每对象）+ vtable（每类，共享）
├── 设计：四支柱 / SOLID / is-a vs has-a / UML
└── 练习：计算器 = 抽象 Computation + 多态 evaluate + 组合子节点
```

---

## 2. 继承的基本形状

```cpp
class Animal {
public:
    Animal(const std::string& n, int a) : name(n), age(a) {}
    virtual ~Animal() = default;
    virtual void make_sound() { std::cout << "Animal makes sound\n"; }
protected:
    std::string name;
    int age;
};

class Cat : public Animal {
public:
    using Animal::Animal;                                   // 继承构造函数
    void make_sound() override { std::cout << "Cat meows\n"; }
};
```

- **`protected`**：对外私有，对派生类可见；`private` 连派生类都看不见，但对象里仍然有它。
- **继承方式**：`public` 保留原级别；`protected`/`private` 继承把 public 降级；`class D : B` 默认 **private**，`struct` 默认 public。
- **构造**：基类先于派生类；顺序按**成员声明顺序**，不是初始化列表书写顺序；派生类不写就隐式调基类默认构造。
- **什么不被继承**：构造函数、析构函数、赋值运算符。

> **Mental Model**：派生类对象里含有一个**完整**的基类子对象。这是 is-a、向上转型、切片三件事的共同根源。
> 

---

## 3. 向上转型与多态

| 概念 | 含义 |
| --- | --- |
| 静态类型 | 声明时的类型，编译期确定 |
| 动态类型 | 实际指向对象的类型，运行期确定 |

```cpp
Dog dog("dog", 1);
Cat cat("cat", 2);
Animal& r1 = dog;      // 隐式向上转型，永远安全
Animal& r2 = cat;
r1.make_sound();       // Dog dog barks.
r2.make_sound();       // Cat cat meows.
```

**动态绑定三条件**：`virtual` + 指针/引用 + 派生类覆盖。缺一个就退回静态调用。

- 通过**对象**调用永远不多态（静态类型 = 动态类型）。
- 基类指针只能调基类声明过的成员：`p->wag()` 编译错误。
- `override`：覆盖写错（名字/参数/`const`）时立刻报错，不加就变成新函数、多态静默失效。
- 虚函数一旦声明，整条继承链上一直有效。

```cpp
std::vector<std::shared_ptr<Animal>> zoo;
zoo.push_back(std::make_shared<Cat>("cat1", 5));
zoo.push_back(std::make_shared<Dog>("dog1", 13));
for (auto& a : zoo) a->make_sound();
```

---

## 4. 向下转型与对象切片

```cpp
Cat* c = dynamic_cast<Cat*>(animal_ptr);   // 不是猫 → nullptr
if (c) c->purr();

Cat& r = dynamic_cast<Cat&>(animal_ref);   // 不是猫 → 抛 std::bad_cast
```

- 必须显式 `dynamic_cast`；被转换类型必须是多态类型（至少一个虚函数）。
- **`static_cast` 做向下转型 = 未定义行为**，别用。

**切片**：把派生对象按值赋给基类对象，只拷贝基类部分。

```cpp
Dog dog("dog", 1);
Animal animal = dog;        // 切片
animal.make_sound();        // Animal dog makes sound.

std::vector<Animal> v;
v.push_back(Cat("cat", 5)); // 切片
v.emplace_back("cat", 5);   // 同样切片（用 Animal 的构造）
```

三个后果：行为退化、`dynamic_cast` 返回 `nullptr`、派生成员全丢。**多态对象绝不按值持有。**

> **Rule**：`vector<Animal>` 存不下多态；用 `vector<unique_ptr<Animal>>` 或 `vector<shared_ptr<Animal>>`。
> 

---

## 5. 构造与析构顺序、虚析构

```
构造：基类 → 派生类成员（声明序）→ 派生类函数体
析构：派生类函数体 → 派生类成员（逆序）→ 基类
```

**为什么析构必须虚**：

```cpp
struct A { ~A() {} };            // 非虚
struct B : A { ~B() {} };
std::unique_ptr<A> p = std::make_unique<B>();   // 只调 ~A()，~B() 不执行 → 泄漏
```

加 `virtual ~A() = default;` 后：`~B()` → `~A()`。

```
Rule —— 类里有虚函数，就写 virtual ~Base() = default;
      （确定不多态使用的类除外）
```

- 构造/析构函数里调虚函数 → 只执行基类版本。
- 析构不应抛异常（栈展开期抛会 terminate）。

---

## 6. 抽象类、接口、final

```cpp
class Shape {
public:
    virtual void draw() const = 0;     // 纯虚
    virtual ~Shape() = default;
};
// Shape s;                            // 编译错误：抽象类不能实例化

class Circle : public Shape {
public:
    void draw() const override { }
};
```

- 派生类未实现全部纯虚 → 自己也是抽象类。
- 抽象类可以有数据成员、构造函数、普通虚函数（带默认实现）。
- **接口类** = 全纯虚 + 虚析构 + 无数据成员，命名常用 `I` 前缀。
- 纯虚析构函数必须提供定义（否则链接错误）。

**`final`**：`class D final : public B {};`（不能继承）/ `virtual void f() final;`（不能覆盖）。

---

## 7. 同名成员：覆盖 vs 隐藏 vs 重载

| 类型 | 条件 | 结果 |
| --- | --- | --- |
| 重载 | 同类内同名参数不同 | 按实参选 |
| 覆盖 | 基类 virtual + 同名同参数 | 多态分派 |
| **隐藏** | 派生类同名但未覆盖 | 基类**所有**同名函数被遮住 |

**隐藏按名字发生**：派生类出现 `foo(double)`，基类的 `foo()` 和 `foo(int)` 都够不着。恢复用 `using Base::foo;`。

**名称查找四步**：

```
1. 静态类型是谁 → 从该层开始找名字
2. 找到即停（基类同名被隐藏）；找不到沿基类链上溯
3. 在找到的那组里按参数挑；挑不到 → 编译错误
4. 虚函数 + 指针/引用 → 动态类型分派；否则静态调用
```

必背三例（`A::foo()`, `A::virtual bar()`, `B::foo(int)` 隐藏、`B::bar(int)` 新函数、`B::bar()` 覆盖）：

| 调用 | 结果 |
| --- | --- |
| `b.foo()` | 编译错误（B 隐藏了 A::foo，B::foo(int) 参数不足） |
| `pb->bar()`（`A*`） | `B bar`（虚，动态类型 B） |
| `pb->foo()` | `A foo`（非虚，静态类型 A） |
| `pb->bar(0)` | 编译错误（A 里没有 bar(int)） |
| `p->bar(0)`（`B*`） | `B bar int`（不是覆盖，静态调用） |

---

## 8. 多继承、菱形、虚继承

```cpp
class C : public A, public B {          // 两个基类子对象
public:
    C(int x) : A(x), B(2 * x) {}
    void print() { }                     // 自己定义可消除歧义
};
// c.print() 歧义 → c.A::print() / c.B::print() / using A::print;
```

**菱形**：`D : B, C`，`B`/`C` 都继承 `A` → `D` 里两份 `A` → 冗余 + `d.x` 歧义。

**虚继承**：

```cpp
class B : virtual public A { … };
class C : virtual public A { … };
class D : public B, public C {
public:
    D(int x) : A(x), B(2 * x), C(3 * x) {}   // 虚基类由最派生类初始化
};
```

- 只保留**一份** `A`；`virtual` 与虚函数无关。
- 中间类的 `A(x)` 被忽略；漏写且无默认构造 → 编译错误。
- 构造顺序：**虚基类最先**。
- 多继承的安全用法：只继承**纯接口**。

---

## 9. 底层：vptr 与 vtable

```
class A { double x; };                    // sizeof = 8
class B { virtual void f(); double x; };  // sizeof = 16（多了 vptr，8 字节）
```

- **每个类一张 vtable**（有虚函数的类），该类所有对象共享；
- **每个对象一个 vptr**，指向自己的表；
- 调用 = 取 vptr → 查固定槽位 → 间接跳转；
- 代价：每对象 8 字节、一次间接调用、无法内联；`dynamic_cast` 依赖 RTTI。

> **Note**：标准不规定布局，只保证语义。**不要写依赖对象字节布局的代码。**
> 

---

## 10. OOP 四支柱

| 支柱 | 一句话 |
| --- | --- |
| 封装 | 打包 + 访问控制，保证不变式 |
| 抽象 | 只暴露 what，隐藏 how |
| 继承 | 复用 + is-a |
| 多态 | 基类接口，运行期分派 |

---

## 11. SOLID

| 原则 | 一句话 | 反例 |
| --- | --- | --- |
| **S** 单一职责 | 一个类一个变化理由 | Product 既存数据又算税 |
| **O** 开闭 | 扩展不改旧码 | `get_area(type,...)` if-else |
| **L** 里氏替换 | 子类可替换父类 | 正方形继承矩形（宽高独立被破坏） |
| **I** 接口隔离 | 不依赖用不到的方法 | 胖 IPrinter 被迫实现 fax |
| **D** 依赖倒置 | 都依赖抽象 | Switch 直接持有 LightBulb |

LSP 判据：子类强化前置条件 / 削弱后置条件 / 抛新异常 / 改不该改的状态 → 违反。

DIP 注意：接口引用成员要求对象活得更久，常用指针/智能指针。

---

## 12. is-a / has-a 与 UML

| 关系 | 手段 | 写法 |
| --- | --- | --- |
| has-a | 成员 | `class Car { Engine e; };` |
| is-a | 继承 | `class Cat : public Animal {};` |

**继承不能做 has-a**：语义错、接口泄漏、替换性不成立、运行期不可换。

**UML 类框**：类名 / 属性（可见性 名字 : 类型）/ 方法（可见性 名字(参数) : 返回类型）；`+` public、`-` private、`#` protected。

**四种关系**：

| 关系 | 记号 | C++ |
| --- | --- | --- |
| 关联 | 实线 + 多重性 | 指针/引用 |
| 聚合 | 空心菱形（整体端） | 容器存指针，生命周期独立 |
| 组合 | 实心菱形 | 值成员 / unique_ptr，同生共死 |
| 继承 | 空心三角指向父类 | `: public Base` |

多重性：`1`、`0..1`、`0..*`/`*`、`1..*`。

---

## 13. OOP 计算器

```cpp
class Computation {
public:
    virtual int evaluate() const = 0;
    virtual ~Computation() = default;
};
class Const : public Computation {
public:
    explicit Const(int v) : value(v) {}
    int evaluate() const override { return value; }
private:
    int value;
};
class Addition : public Computation {
public:
    Addition(std::shared_ptr<Computation> l, std::shared_ptr<Computation> r)
        : l(std::move(l)), r(std::move(r)) {}
    int evaluate() const override { return l->evaluate() + r->evaluate(); }
private:
    std::shared_ptr<Computation> l, r;
};

auto five = std::make_shared<Const>(5);
auto sum  = std::make_shared<Addition>(five, std::make_shared<Multiplication>(five, five));
std::cout << sum->evaluate();    // 30
```

- 抽象 + 多态 + 组合三者缺一不可；节点是 **has-a**。
- 加运算符 = 加类，老代码不动（OCP）。
- 共享子表达式用 `shared_ptr`；严格独占用 `unique_ptr`；反向引用用 `weak_ptr`。
- 消重：抽 `BinaryOp` 持有两个子节点（模板方法模式）。
- 表达式问题：类型维度好扩展，操作维度要改所有类。

---

## 14. 高频易错速查

| 错误 | 后果 |
| --- | --- |
| 基类析构非虚 | 基类指针 delete → 派生析构不执行 |
| 基类函数漏 `virtual` | 多态失效 |
| 覆盖签名不一致（漏 `const`/参数不同） | 变隐藏或新函数，静默失效 |
| 按值持有派生对象 | 切片 |
| `vector<Base>` / `emplace_back` | 切片 |
| `static_cast` 向下转型 | UB |
| 构造/析构里调虚函数 | 只调基类版本 |
| 派生类未实现全部纯虚 | 仍是抽象类 |
| 新增同名函数未 `using` | 基类重载被隐藏 |
| 多继承同名未限定 | 歧义 |
| 菱形未虚继承 | 两份数据、状态不同步 |
| 虚继承漏初始化基类 | 静默用默认值 |
| 依赖对象字节布局 | 换编译器即崩 |

**一句话总纲**：继承表达 is-a，多态靠 vptr 在运行期分派；**析构必须虚、多态对象不可按值持有、向下转型必须检查**——这三条是正确性底线，其余是设计取舍。

---