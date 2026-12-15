---
layout: default
title: Lec10 Detailed Notes
parent: Lec10
grand_parent: UFUG2601 Lecture 笔记
nav_order: 1
---

# Detailed Notes

# UFUG2601 Lec10 — Inheritance & Polymorphism｜Detail Notes

## UFUG2601 Lec10 — Inheritance & Polymorphism

### Detailed Notes / Learning Record

> **用途**：复习与回查。自包含——不需要讲义也能读；每个机制给「为什么 → 怎么用 → 契约 → 坑」。
**主线**：继承的基本形状 → 向上转型与多态 → 向下转型与切片 → 构造析构与虚析构 → 抽象类与 final → 同名成员与名称查找 → 多继承与虚继承 → vptr/vtable → OOP 四支柱 → SOLID → is-a/has-a 与 UML → OOP 计算器。
**标记**：`[Course Core]` 本讲主线；`[Supplement]` 为理解补充；`[Note]` 实现/版本提示。
**口径**：结论按 C++17 标准与通用实现陈述；只有依赖具体实现的地方才单独标注。
> 

---

## 1. 为什么需要继承

### 1.1 三个具体问题

没有继承时，`Dog` 和 `Cat` 会写成两份几乎相同的代码：同样的 `name`/`age` 成员、同样的构造、同样的 `get_name`/`get_age`，只有“叫”和各自的特色动作不同。这暴露三个问题：

1. **重复**：加一个 `Bird` 就要抄第三遍；改一处存取方式要改所有类。
2. **放不进同一个容器**：`vector<Dog>` 和 `vector<Cat>` 是两个类型，没法统一处理。
3. **没法统一调用**：写“让所有动物叫一声”的函数，只能每种类型各写一个重载，每加一种动物就得回去改函数——**新增类型要改老代码**。

继承的目标：把共有部分提到基类，差异留在派生类，再通过**基类的指针/引用**统一操作所有派生对象。

### 1.2 基本形状

```cpp
class Animal {
public:
    Animal(const std::string& name, int age) : name(name), age(age) {}
    virtual ~Animal() = default;
    virtual void make_sound() {
        std::cout << "Animal " << name << " makes sound.\n";
    }
    const std::string& get_name() { return name; }
    int get_age() { return age; }
protected:
    std::string name;
    int age;
};

class Cat : public Animal {
public:
    using Animal::Animal;                      // 继承基类构造函数
    void make_sound() override {
        std::cout << "Cat " << name << " meows.\n";
    }
    void purr() { std::cout << "Cat " << name << " purrs.\n"; }
};

class Dog : public Animal {
public:
    using Animal::Animal;
    void make_sound() override {
        std::cout << "Dog " << name << " barks.\n";
    }
    void wag() { std::cout << "Dog " << name << " wags.\n"; }
};
```

逐处语义：

- `class Cat : public Animal` —— 派生类 + public 继承；
- `name`/`age` 与 `get_name`/`get_age` 被继承，不用重写；
- `protected` —— 对外私有、对派生类可见（`private` 连派生类都看不见）；
- `virtual` 加在基类函数上 —— 允许被覆盖，并通过基类指针/引用多态分派；
- `override` 加在派生类上 —— 编译期核对“确实覆盖了某个基类虚函数”；
- `using Animal::Animal;` —— 引入基类构造函数；
- `virtual ~Animal() = default;` —— 多态基类的析构必须是虚的（见 §4）。

### 1.3 派生类对象里含有一个完整的基类子对象

这是全讲最重要的一句结构性事实：**`Cat` 对象里实实在在含有一个完整的 `Animal` 子对象**（数据成员都在，基类函数都能调）。

推论：

- `Cat` 对象占的空间 ≥ `Animal` 对象占的空间（通常 = 基类部分 + 派生类新增成员 + 对齐补齐）；
- 每个 `Cat` **是一个** `Animal`（is-a），这是向上转型成立的根据；
- 反过来不成立：`Animal` 不一定是 `Cat`，所以向下转型需要检查。

---

## 2. 基类与派生类：访问控制、成员继承、构造

### 2.1 三种继承方式

| 基类成员 | `public` 继承 | `protected` 继承 | `private` 继承 |
| --- | --- | --- | --- |
| `public` | `public` | `protected` | `private` |
| `protected` | `protected` | `protected` | `private` |
| `private` | **不可访问** | **不可访问** | **不可访问** |

三个必须记住的点：

- `private` 成员在任何继承方式下都不可访问，但**确实还在对象里、占着空间**。
- **`public` 继承是唯一表达 is-a 的方式**，也是惯例用法。
- **默认继承方式**：`class D : B` 是 **private**，`struct D : B` 是 **public**。`class` 漏写 `public` 能编译，但外部访问不到基类成员。

### 2.2 什么被继承、什么不被继承

**除构造函数、析构函数、赋值运算符外，其余成员全部被继承。**

- 构造函数不继承：派生类要自己决定基类部分和新增部分怎么一起初始化。C++11 起可用 `using Base::Base;` **引入**基类构造函数（编译期生成转发构造）。
- 析构函数不继承：每个类有自己的一层清理。
- 赋值运算符不继承：派生类版本由编译器生成（会调用基类的赋值处理基类部分）。

### 2.3 派生类必须初始化基类部分

基类子对象必须先构造，所以每个派生类构造函数都必须（显式或隐式）调用一个基类构造函数。

```cpp
class Cat : public Animal {
public:
    Cat(const std::string& name, int age) : Animal(name, age) {}   // 显式转发
    // 或 using Animal::Animal;
};
```

- **不写就隐式调用基类默认构造**；基类没有默认构造（例如已定义了带参构造）时必须显式调，否则编译错误。
- **初始化顺序固定**：基类 → 派生类成员（按声明顺序，不是初始化列表书写顺序）→ 构造函数体。

### 2.4 `using Base::Base;` 的边界

- 不会帮你初始化派生类新增成员（按默认方式初始化，内置类型即未初始化）；所以**派生类有新增成员时手写转发更安全**。
- 默认构造、拷贝构造、移动构造不会被“继承”，仍由编译器按规则生成。
- 不能与同签名的手写构造函数共存。

---

## 3. 向上转型与多态

### 3.1 静态类型与动态类型

- **静态类型**：声明时的类型，编译期确定（`Animal* p`）。
- **动态类型**：指针/引用实际指向的对象的类型，运行期才知道（`p` 现在指着 `Cat`）。

普通对象没有区分：`Animal a` 的静态类型和动态类型永远相同。**多态只发生在指针和引用上。**

### 3.2 向上转型（up-cast）永远安全

派生类指针/引用可以**隐式**转换为基类指针/引用：

```cpp
Dog dog("dog", 1);
Animal& r = dog;
Animal* p = &dog;
```

结构上成立（派生对象含有完整基类子对象），语义上是 is-a。但注意**编译期只认静态类型**：拿到 `Animal*` 后只能调用 `Animal` 里声明过的成员，`p->wag()` 编译错误。所以想让所有派生类统一调用，函数必须声明在基类里。

### 3.3 `virtual` 改变“调用谁”

没有 `virtual`，调用按静态类型定死：

```cpp
class A { public: void hello() { std::cout << "A::hello\n"; } };
class B : public A { public: void hello() { std::cout << "B::hello\n"; } };
B b; A* p = &b;
p->hello();     // A::hello
```

加上 `virtual` 后，通过指针/引用调用时按**动态类型**分派：

```cpp
class Animal {
public:
    virtual void make_sound() { std::cout << "Animal makes sound\n"; }
};
// Cat/Dog 各自 override
Dog dog; Cat cat;
Animal& r1 = dog; Animal& r2 = cat;
r1.make_sound();   // Dog dog barks.
r2.make_sound();   // Cat cat meows.
```

这就是**动态绑定（dynamic binding）/ 虚函数分派**。

> **Mental Model**：静态类型决定“能不能调、参数怎么检查”；动态类型决定“虚函数最终执行哪个版本”。
> 

### 3.4 动态绑定的三个条件

1. 基类函数声明为 `virtual`；
2. 通过**指针或引用**调用；
3. 派生类确实覆盖了它（没覆盖就用基类版本）。

三项缺一，都回到静态调用。特别是“通过对象（值）调用”：此时静态类型 = 动态类型，永远不会多态。

### 3.5 细节

- **虚函数在整条继承链上永远是虚的**（`virtual` 可从派生类省写，但基类漏写就全废）。
- **`override` 的价值**：名字写错（`makeSound`）时，编译器会当作新函数、多态静默失效；加 `override` 立即编译报错。
- **覆盖 vs 重载**：覆盖要求同名同参数 + 基类 `virtual`；同名但参数不同是**隐藏**（§6）。
- **虚函数有成本**：一次间接跳转，通常无法内联。接口用虚函数，实现细节不用。
- **基类只要打算多态使用，析构应为虚**（§4）。

### 3.6 多态容器

```cpp
std::vector<std::shared_ptr<Animal>> zoo;
zoo.push_back(std::make_shared<Cat>("cat1", 5));
zoo.push_back(std::make_shared<Cat>("cat2", 8));
zoo.push_back(std::make_shared<Dog>("dog1", 13));
for (auto& animal : zoo) animal->make_sound();
// Cat cat1 meows. / Cat cat2 meows. / Dog dog1 barks.
```

- 容器必须存**指针**（对象本身会被切片，§5）。
- `shared_ptr<Cat>` 能隐式转 `shared_ptr<Animal>`（`Cat*` → `Animal*`）；`unique_ptr` 同理。
- 智能指针版本的类型转换用 `std::dynamic_pointer_cast`，失败返回空 `shared_ptr`。

---

## 4. 构造与析构顺序、虚析构

### 4.1 构造顺序

**基类 → 派生类成员（声明顺序）→ 派生类构造函数体。**

```cpp
class A {
public:
    A() { std::cout << "A ctor\n"; }
    ~A() { std::cout << "A dtor\n"; }
};
class B : public A {
public:
    B() { std::cout << "B ctor\n"; }
    ~B() { std::cout << "B dtor\n"; }
};

void f() {
    A a;    // A ctor
    B b;    // A ctor → B ctor
}           // b: B dtor → A dtor；a: A dtor
```

输出：`A ctor`、`A ctor`、`B ctor`、`B dtor`、`A dtor`、`A dtor`。

副产品：**构造函数里调用虚函数，永远调到基类版本**（此时派生类还没构造，动态类型就是基类）。这是常见错误来源。

### 4.2 析构顺序

**严格逆序**：派生类析构体 → 派生类成员（声明逆序）→ 基类析构体 → 基类成员。局部对象按定义逆序销毁；全局/静态对象也按构造逆序，但跨编译单元无保证。

### 4.3 虚析构：多态销毁的必要条件

```cpp
class A {
public:
    A()  { std::cout << "A ctor\n"; }
    ~A() { std::cout << "A dtor\n"; }        // 非虚
};
class B : public A {
public:
    B()  { std::cout << "B ctor\n"; }
    ~B() { std::cout << "B dtor\n"; }
};

void f() { std::unique_ptr<A> p = std::make_unique<B>(); }   // 只打印 A dtor
```

`delete p` 的静态类型是 `A*`，析构非虚 → 只调 `~A()`，`~B()` 从不执行。若 `B` 持有资源，就是泄漏；若 `B` 析构有副作用，行为直接错。

改成 `virtual ~A() = default;` 后，输出 `B dtor`、`A dtor` —— **销毁本身变成多态**。

```
Rule —— 基类析构什么时候必须虚
只要类可能被当作基类、并通过基类指针/引用 delete，析构就必须 virtual。
最省心的写法：类里只要有虚函数，就写 virtual ~Base() = default;
```

确定不打算多态使用的类（mixin、`final` 类）可以不写。

### 4.4 两个细节

- **析构函数里也不要调用虚函数**：对象已退化回基类，只会执行基类版本。
- **析构不应抛异常**：若在栈展开期间再抛，程序会 `std::terminate`。

---

## 5. 对象切片与向下转型

### 5.1 向下转型（down-cast）

基类指针/引用 → 派生类指针/引用，**必须显式 `dynamic_cast`**，且有运行期检查：

```cpp
Dog dog("dog", 1); Cat cat("cat", 2);
Animal& r1 = dog; Animal* p1 = &dog;
Animal& r2 = cat; Animal* p2 = &cat;

Cat& c1 = dynamic_cast<Cat&>(r1);    // 抛 std::bad_cast（实际是狗）
Cat* c2 = dynamic_cast<Cat*>(p1);    // 返回 nullptr
Cat& c3 = dynamic_cast<Cat&>(r2);    // 成功
Cat* c4 = dynamic_cast<Cat*>(p2);    // 成功
```

- **指针版失败返回 `nullptr`，引用版失败抛 `std::bad_cast`**（引用不能表示空）。实战优先用指针版 + `if (p)`。
- 被转换的类型必须是**多态类型**（至少一个虚函数），否则 `dynamic_cast` 编译不过（需要 RTTI）。
- **不要用 `static_cast` 做向下转型**：不做检查，类型不对即未定义行为。

语义前提：对象确实（至少）是目标类型。`Animal animal("animal", 0); dynamic_cast<Cat*>(&animal)` 返回 `nullptr`。

### 5.2 对象切片

把派生类对象赋值/拷贝给基类对象时，只有基类部分被拷贝，派生类新增成员丢失：

```cpp
Dog dog("dog", 1);
Animal animal = dog;         // 切片
animal.make_sound();         // Animal dog makes sound.（不是 barks）
```

三个可观察后果：

1. **行为退化**：虚函数走基类版本；
2. **向下转型失败**：`dynamic_cast<Dog*>(&animal)` 为 `nullptr`；
3. **数据丢失**：派生类新增成员全没了。

**指针和引用不切片**：它们只是换个视角看同一块内存，不创建新对象。

### 5.3 经典陷阱：`vector<Animal>`

```cpp
std::vector<Animal> vec;
vec.push_back(Cat("cat1", 5));     // 切片
vec.emplace_back("cat1", 5);       // 同样切片：用 Animal 的构造就地构造
for (auto& animal : vec) animal.make_sound();   // 全部 "Animal ... makes sound."
```

`emplace_back` 的坑更隐蔽：它不是在容器里构造 `Cat`，而是用 `Animal` 的构造函数吃这两个参数。

```
Rule —— 多态对象绝不按值持有
vector<Animal> 永远存不下多态；要存指针：
vector<unique_ptr<Animal>>（独占）或 vector<shared_ptr<Animal>>（共享）。
```

---

## 6. 纯虚函数、抽象类、接口、`final`

### 6.1 纯虚函数与抽象类

基类无法给出有意义的实现时（`Shape::draw` 画什么？），用 `= 0` 声明纯虚函数：

```cpp
class Shape {
public:
    virtual void draw() const = 0;
    virtual ~Shape() = default;
};
```

- 含纯虚函数的类是**抽象类**，**不能创建对象**；
- 派生类必须实现全部纯虚函数才能实例化，否则它自己也是抽象类；
- 抽象类仍可有数据成员、构造函数、普通成员函数、普通虚函数（带默认实现）。

冷知识：纯虚函数也可以有函数体（类外定义），派生类可显式调用；**纯虚析构函数必须提供定义**，否则链接错误。

### 6.2 接口类

约定写法：**全部纯虚 + 虚析构 + 无数据成员**。

```cpp
class IDrawable {
public:
    virtual void draw() const = 0;
    virtual ~IDrawable() = default;
};
```

命名常加 `I` 前缀。**基类 vs 接口**：基类带数据与部分实现（提供复用），接口只给契约（强制实现）。

### 6.3 `final`

```cpp
class Derived final : public Base {};        // ① 类不能被继承
class FurtherDerived : public Derived {};    // 错误

class Base {
public:
    virtual void foo() final;                // ② 函数不能被覆盖
};
```

价值：表达设计意图、把错误提前到编译期、给编译器去虚化机会。可与 `override` 同时写：`void f() override final;`。

---

## 7. 同名成员、覆盖与隐藏、名称查找

### 7.1 三种“同名”

| 名字 | 条件 | 结果 |
| --- | --- | --- |
| **重载**（overload） | 同一个类里，同名参数不同 | 编译器按实参选 |
| **覆盖**（override） | 基类 `virtual`，派生类同名同参数 | 多态分派 |
| **隐藏**（hiding） | 派生类声明同名函数但未构成覆盖 | 基类**所有**同名函数被遮蔽 |

**隐藏是按“名字”发生的，不是按签名。** 派生类出现一个同名函数，基类那一整组同名函数都够不着，除非 `using Base::name;` 引入：

```cpp
class A { public: void foo() {} void foo(int) {} };
class B : public A { public: void foo(double) {} };

B b;
b.foo(1.0);   // B::foo(double)
b.foo(3);     // B::foo(double)，A 的版本够不着
b.foo();      // 编译错误
b.A::foo();   // 可以（显式限定）
```

派生类新增同名重载时，几乎总该配一句 `using Base::名字;`。

### 7.2 名称查找四步

1. **确定静态类型**；
2. **从静态类型对应的类开始找这个名字**，找到即停；找不到沿基类链向上；
3. **在找到的那组同名函数里按实参挑版本**，并检查合法性（参数、访问权限）；
4. **若是虚函数且通过指针/引用调用** → 运行期按动态类型分派；否则静态调用。

> **Mental Model**：先按“名字”找（只看静态类型，找到就停）；再按“参数”挑；最后虚函数 + 指针/引用才按动态类型。**动态类型只影响虚函数执行哪版，不影响找到哪个名字。**
> 

### 7.3 三组必会推理

```cpp
class A {
public:
    void foo()         { std::cout << "A foo\n"; }
    virtual void bar() { std::cout << "A bar\n"; }
};
class B : public A {
public:
    void foo(int x) { std::cout << "B foo int\n"; }   // 隐藏 A::foo
    void bar(int x) { std::cout << "B bar int\n"; }   // 新函数，不覆盖
    void bar()      { std::cout << "B bar\n"; }       // 覆盖 A::bar
};
A a; B b; A* pa = &a; A* pb = &b; B* p = &b;
```

**对象直接调用**：

| 调用 | 静态类型 | 找到 | 挑中 | 结果 |
| --- | --- | --- | --- | --- |
| `a.foo()` | A | A::foo | A::foo() | A foo |
| `a.bar()` | A | A::bar | A::bar() | A bar |
| `b.foo()` | B | B::foo | 只有 foo(int) | **编译错误** |
| `b.bar()` | B | B::bar | bar() | B bar |
| `b.bar(0)` | B | B::bar | bar(int) | B bar int |

**通过 `A*`**：

| 调用 | 找到 | 挑中 | 分派 | 结果 |
| --- | --- | --- | --- | --- |
| `pa->foo()` | A::foo | A::foo() | 非虚 | A foo |
| `pa->bar()` | A::bar | A::bar() | 虚，动态 A | A bar |
| `pb->foo()` | A::foo | A::foo() | 非虚 | A foo |
| `pb->bar()` | A::bar | A::bar() | 虚，动态 B | B bar |
| `pb->bar(0)` | A::bar | A::bar() | 参数过多 | **编译错误** |

**通过 `B*`**：

| 调用 | 找到 | 挑中 | 分派 | 结果 |
| --- | --- | --- | --- | --- |
| `p->foo()` | B::foo | 只有 foo(int) | 参数不足 | **编译错误** |
| `p->bar()` | B::bar | bar() | 虚，动态 B | B bar |
| `p->bar(0)` | B::bar | bar(int) | 非虚（非覆盖） | B bar int |

### 7.4 同名数据成员

每一层各存一份，`::` 点名：

```cpp
class A { public: A(int x) : x(x) {} protected: int x; };
class B : public A { public: B(int x) : A(x), x(x + 1) {} protected: int x; };
class C : public B {
public:
    C(int x) : B(x), x(x + 2) {}
    void print() { std::cout << x << ' ' << B::x << ' ' << A::x << '\n'; }
private:
    int x;
};
C c(5);
c.print();     // 7 6 5
```

`A::x = 5`、`B::x = 6`、`C::x = 7`，三个变量同时存在。限定调用的函数（`b.A::foo()`）**不参与动态分派**。

---

## 8. 多继承、菱形问题与虚继承

### 8.1 多继承

```cpp
class A { public: A(int x) : x(x) {} void print() { std::cout << "A" << x; } private: int x; };
class B { public: B(int x) : x(x) {} void print() { std::cout << "B" << x; } private: int x; };
class C : public A, public B {
public:
    C(int x) : A(x), B(2 * x), x(3 * x) {}
    void print() { std::cout << "C" << x; }
private:
    int x;
};

C c(10);
c.print();       // C30
c.B::print();    // B20
c.A::print();    // A10
```

对象里含**两个完整的基类子对象**；构造顺序按**声明列表顺序**（先 A 后 B），与初始化列表书写顺序无关。

**歧义**：若 `C` 没有自己的 `print`，`c.print()` 是歧义（编译错误），需 `c.A::print()` / `c.B::print()`，或用 `using A::print;`。

### 8.2 菱形问题

```cpp
class A { public: A(int x) : x(x) {} int x; };
class B : public A { public: B(int x) : A(x) {} };
class C : public A { public: C(int x) : A(x) {} };
class D : public B, public C {
public:
    D(int x) : B(2 * x), C(3 * x) {}
    void func() {
        // std::cout << x;                       // 歧义：两份 A::x
        std::cout << B::x;                       // 2（B 里那份 A::x）
        std::cout << C::x;                       // 3（C 里那份 A::x）
        // 要精确访问"B 里那份 A"的成员，用对象转换：
        std::cout << static_cast<B&>(*this).A::x;   // 2
        std::cout << static_cast<C&>(*this).A::x;   // 3
    }
};
```

`D` 里有两份 `A` 子对象 → **数据冗余 + 歧义 + 状态不同步**。

一句实践提醒：写成 `B::A::x` 这种双重限定名，GCC 会把 `A` 判为“歧义基类”而报错；`static_cast<B&>(*this).A::x`（或 `dynamic_cast<B*>(this)->A::x`）在各编译器上都稳定成立。

### 8.3 虚继承

```cpp
class B : virtual public A { public: B(int x) : A(x) {} };
class C : virtual public A { public: C(int x) : A(x) {} };
class D : public B, public C {
public:
    D(int x) : A(x), B(2 * x), C(3 * x) {}   // 虚基类由最派生类初始化
};

D d(1);
std::cout << d.A::x << d.B::x << d.C::x;     // 1 1 1
```

- 整个 `D` 只有**一份** `A` 子对象，`B`/`C` 共享；
- `virtual` 与虚函数无关，只是关键字复用；
- **虚基类只能由最派生类初始化**，中间类写的 `A(x)` 会被忽略；漏写且 `A` 无默认构造则编译错误，有默认构造则静默用默认值；
- 构造顺序：**虚基类最先**，然后普通基类按声明顺序；
- 代价：布局需间接定位（访问略慢、对象更大）、构造规则复杂、体系难维护。

### 8.4 多继承的使用边界

- **用于继承多个纯接口**（无数据、无实现）——安全，B10 的 ISP 就这么用；
- **用于继承多个有数据/实现的基类**——能避免就避免。

is-a 的正确含义是“同时满足多个契约”，不是“复用几段代码”。想复用代码，用组合。

---

## 9. 底层实现：vptr 与 vtable

### 9.1 对象里多了什么

- 数据成员；
- 若类（或任一基类）有虚函数，多一个隐藏指针 **`vptr`**，指向该类的**虚函数表 `vtable`**。

```cpp
class A { public: void foo() {} private: double x; };   // sizeof(A) == 8
class B { public: virtual void foo() {} private: double x; };  // sizeof(B) == 16
```

64 位平台上多出的 8 字节就是 `vptr`。**虚函数本身不占对象空间**（代码属于类，被所有对象共享）。

### 9.2 vtable 的结构

- **每个类一张表**（有虚函数的类），该类的所有对象**共享**；
- 表里按固定顺序放各虚函数的地址（编译期确定槽位下标）；
- 派生类覆盖的函数槽位指向派生实现，未覆盖的保留基类实现。

```
对象 p ─► [ vptr │ name │ age ]
              │
              ▼
        Cat 的 vtable（进程内一份，Cat 所有对象共享）
        [0] ~Cat
        [1] make_sound → Cat::make_sound
```

### 9.3 一次虚调用的三步

1. 从对象取 `vptr`；
2. 用 `vptr` + 固定槽位偏移取函数地址；
3. 跳转执行。

由此解释：构造/析构中调虚函数不生效（`vptr` 正在逐层切换）；`final` 与确切静态类型能让编译器去虚化。

### 9.4 代价与边界

| 代价 | 说明 |
| --- | --- |
| 每个对象 8 字节 | 存 `vptr` |
| 每次调用一次间接跳转 | 通常无法内联 |
| RTTI | `dynamic_cast` 需运行期类型信息 |

**实现边界**：标准**不规定** `vptr` 的名字、位置、表布局、多继承下是否多个 `vptr`。标准只保证语义。所以：**不要写依赖对象布局的代码**（`memcpy` 搬对象、按偏移取成员、按字节序列化多态对象）。

---

## 10. OOP 四支柱

| 支柱 | 一句话 |
| --- | --- |
| **封装** | 数据 + 方法打包进类，限制访问，保证不变式 |
| **抽象** | 只暴露“做什么”，隐藏“怎么做” |
| **继承** | 派生复用并表达 is-a |
| **多态** | 通过基类指针/引用调用，运行期按实际类型执行 |

四者有层次：**抽象是目标，封装是手段，继承表达 is-a，多态让“面向抽象编程”成为可能。**

封装的要害不在“有 `private`”，而在“外部无法把对象搞成非法状态”（银行账户例子：所有修改走 `deposit`/`withdraw`，余额不变式恒成立）。

---

## 11. SOLID 五原则

| 原则 | 一句话 | 反模式 | 修法 |
| --- | --- | --- | --- |
| **S** 单一职责 | 一个类只有一个变化理由 | `Product` 既存数据又算税 | 拆出 `TaxCalculator` |
| **O** 开闭 | 扩展不改旧码 | `get_area(type, ...)` 字符串 + if-else | 抽象基类 + 派生类 override |
| **L** 里氏替换 | 子类能在任何地方替换父类而不破坏正确性 | 正方形继承矩形（宽高不独立） | 不继承，改共同抽象 |
| **I** 接口隔离 | 客户端不依赖用不到的方法 | 胖 `IPrinter`（print/scan/fax） | 拆成 `IPrintable`/`IScannable`/`IFaxable` |
| **D** 依赖倒置 | 高层不依赖低层，两者都依赖抽象 | `Switch` 直接持有 `LightBulb` | 参数改成 `ISwitchable&` |

**LSP 判据**：子类是否强化前置条件、削弱后置条件、抛父类没声明的异常、改了不该改的状态。

**ISP 的落地**：多继承多个纯接口是合法且推荐的用法。

**DIP 注意**：存 `ISwitchable&` 要求被引对象活得更久；工程上常用指针/`shared_ptr`。

**SOLID 是判断工具不是语法规则**：反例都能编译能跑，按原则改通常更长；价值在变化成本，只在长期维护项目里划算。

---

## 12. is-a 与 has-a、UML 类图

### 12.1 两种关系

| 关系 | 手段 | 写法 |
| --- | --- | --- |
| has-a（有一个） | 成员（组合/聚合） | `class Car { Engine engine; };` |
| is-a（是一个） | 继承 | `class Cat : public Animal {};` |

**继承不能用来做 has-a**（为复用而让 `Car : Engine`）：语义错、接口泄漏、替换性不成立、运行期不可换。

判断顺序：

```
1. "A 是 B" 吗？不是 → 组合。
2. 是 is-a，但 B 的契约 A 不能完全满足 → 不继承，改共同抽象。
3. 是 is-a 且契约可替换 → 才继承。
```

### 12.2 UML 类框

```
┌──────────────────────────────┐
│           Circle             │  类名
├──────────────────────────────┤
│ - radius : double            │  属性：可见性 名字 : 类型
│ - center : Point             │
├──────────────────────────────┤
│ + getArea() : double         │  方法：可见性 名字(参数) : 返回类型
│ + setRadius(r : double) : void│
└──────────────────────────────┘
```

可见性：`+` public、`-` private、`#` protected。

### 12.3 四种关系记号

| 关系 | 记号 | 语义 | C++ 落地 |
| --- | --- | --- | --- |
| 关联 | 实线 + 多重性 | “知道彼此”，无整体-部分 | 指针/引用 |
| 聚合 | **空心菱形**（在整体端） | 整体有部分，**生命周期独立** | 容器存指针 |
| 组合 | **实心菱形** | 部分随整体生死 | 值成员或 `unique_ptr` |
| 继承 | **空心三角箭头指向父类** | is-a | `: public Base` |

**多重性**：`1` 恰好一个、`0..1` 可选、`0..*`/`*` 零或多个、`1..*` 至少一个。

---

## 13. OOP 计算器：表达式对象树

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

class Multiplication : public Computation {
public:
    Multiplication(std::shared_ptr<Computation> l, std::shared_ptr<Computation> r)
        : l(std::move(l)), r(std::move(r)) {}
    int evaluate() const override { return l->evaluate() * r->evaluate(); }
private:
    std::shared_ptr<Computation> l, r;
};

class Addition : public Computation {
public:
    Addition(std::shared_ptr<Computation> l, std::shared_ptr<Computation> r)
        : l(std::move(l)), r(std::move(r)) {}
    int evaluate() const override { return l->evaluate() + r->evaluate(); }
private:
    std::shared_ptr<Computation> l, r;
};

auto five    = std::make_shared<Const>(5);
auto product = std::make_shared<Multiplication>(five, five);   // 5 * 5
auto sum     = std::make_shared<Addition>(five, product);      // 5 + 5 * 5
std::cout << sum->evaluate();                                  // 30
```

三个要点：

- **抽象**（`Computation`）+ **多态**（`evaluate`）+ **组合**（节点持有子节点）三者一起才成立；
- 加运算符只需新增类，老代码不动（OCP）；
- 共享子表达式 → `shared_ptr`；严格树形独占 → `unique_ptr` 更省；反向引用用 `weak_ptr` 防循环泄漏。

**消重**：把两个子节点抽到 `BinaryOp` 基类（继承构造函数 + `protected` 成员），子类只实现运算符；进一步可让 `evaluate` 在基类写一次、派生类只实现 `apply(int,int)`（模板方法模式）。

**表达式问题**：类型维度（加运算符）用继承很好扩展；操作维度（加 `print()`/`simplify()`）用继承要改所有类。没有设计能免费扩展两个维度。

---

## 14. 考场速查

### 14.1 主题 × 考法 × 陷阱

| 主题 | 常见考法 | 陷阱 |
| --- | --- | --- |
| 继承语法 | 判断能否编译、成员可见性 | 默认 private 继承；`private` 成员不可访问但占空间 |
| 构造函数 | 补初始化列表、判断调用顺序 | 漏调基类构造；顺序按声明而非初始化列表 |
| 向上转型 | 判断合法性 | 基类指针调不到派生特有成员 |
| 多态调用 | 输出预测 | 漏 `virtual`；参数不同未构成覆盖；按值调用 |
| `override` | 判断是否覆盖成功 | 名字/参数写错变成新函数，静默失效 |
| 向下转型 | 判断返回/抛异常 | 指针版 nullptr vs 引用版 bad_cast |
| 切片 | 输出预测、判断 vector 行为 | `emplace_back` 也切片 |
| 虚析构 | 析构顺序与调用哪些析构 | 基类析构非虚 → 派生析构不执行 |
| 抽象类 | 判断能否实例化 | 派生类未实现全部纯虚仍是抽象类 |
| `final` | 判断能否继承/覆盖 | 与 `override` 混用写法 |
| 同名成员 | 三张表的推理 | 隐藏按名字发生；参数对不上是编译错误 |
| 多继承 | 歧义判断、菱形 | 两份基类数据；虚基类只能由最派生类初始化 |
| vptr/vtable | 对象大小、调用机制 | 标准不规定布局 |
| SOLID | 判断违反哪条原则 | 都能编译；看“变化时改哪里” |
| 计算器/设计 | 补类、判断该继承还是组合 | 节点是 has-a，别用继承 |

### 14.2 必背骨架

**① 多态基类 + 派生**

```cpp
class Base {
public:
    virtual ~Base() = default;
    virtual void f() = 0;
};
class D : public Base {
public:
    void f() override { }
};
```

**② 多态容器**

```cpp
std::vector<std::unique_ptr<Base>> v;
v.push_back(std::make_unique<D>());
for (auto& p : v) p->f();
```

**③ 安全向下转型**

```cpp
if (auto* d = dynamic_cast<D*>(base_ptr)) d->extra();
```

**④ 组合（has-a）**

```cpp
class Car {
private:
    Engine engine;      // 值成员：同生共死
};
```

### 14.3 高频错误清单

| # | 错误 | 后果 |
| --- | --- | --- |
| E1 | 基类析构非虚 | 通过基类指针 delete 时派生析构不执行 |
| E2 | 基类函数漏 `virtual` | 多态失效，调到基类版本 |
| E3 | 覆盖写成不同签名（含漏 `const`） | 变成隐藏/新函数，编译不报错 |
| E4 | 按值持有派生对象 | 切片，多态失效 |
| E5 | `vector<Base>` 装派生对象 | 全部切片 |
| E6 | `emplace_back` 以为能放派生对象 | 仍用基类构造，切片 |
| E7 | 用 `static_cast` 做向下转型 | 类型不符即 UB |
| E8 | 构造/析构函数里调虚函数 | 只执行基类版本 |
| E9 | 派生类未实现全部纯虚函数 | 仍是抽象类，无法实例化 |
| E10 | 派生类新增同名函数未 `using` | 基类同名重载被隐藏 |
| E11 | 多继承同名成员不限定 | 歧义编译错误 |
| E12 | 菱形继承未用虚继承 | 两份基类数据、状态不同步 |
| E13 | 虚继承漏初始化虚基类 | 用默认值静默出错 |
| E14 | 依赖对象字节布局 | 换编译器/优化级别即崩 |
| E15 | 接口里塞用不到的方法 | 实现类被迫抛异常（违反 ISP） |

### 14.4 一句话总纲

**继承表达 is-a，并让“通过基类接口编程”成为可能；多态是运行期按实际类型分派，代价是 vptr 与间接调用；析构必须虚、对象不可按值多态持有——这三条是正确性的底线，其余都是设计取舍。**