---
layout: default
title: Student Information
nav_exclude: true
---

# Student Information

难度：简单
知识点：类与对象；继承；构造

## 题意

定义基类 `Person` 保存姓名和年龄，定义派生类 `Student` 公有继承 `Person` 并额外保存分数。

要求：

- `Person(string name, int age)` 初始化姓名和年龄；
- `Student(string name, int age, int score)` 调用基类构造，再保存分数；
- `getScore()` 返回分数；
- 主程序读入 `N` 个学生，按输入顺序输出 `name age score`。

## 输入

第一行一个整数 `N`（`1 ≤ N ≤ 100`）。接下来 `N` 行，每行 `name age score`。姓名只含字母且无空格；年龄 1–100，分数 0–100。

## 输出

每个学生一行：`name age score`，以空格分隔。

## 样例

输入：

```
3
Alice 18 90
Bob 19 75
Carol 18 100
```

输出：

```
Alice 18 90
Bob 19 75
Carol 18 100
```

## 思路

- `Person` 成员私有，通过 `getName()`、`getAge()` 读取；
- `Student` 构造函数用初始化列表调用 `Person(name, age)`；
- 输出时分别取姓名、年龄、分数。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <string>
#include <utility>

class Person {
public:
    Person(std::string name, int age) : name(std::move(name)), age(age) {}
    std::string getName() const { return name; }
    int getAge() const { return age; }

private:
    std::string name;
    int age;
};

class Student : public Person {
public:
    Student(std::string name, int age, int score)
        : Person(std::move(name), age), score(score) {}
    int getScore() const { return score; }

private:
    int score;
};

int main() {
    int n;
    std::cin >> n;

    while (n--) {
        std::string name;
        int age, score;
        std::cin >> name >> age >> score;

        Student s(name, age, score);
        std::cout << s.getName() << ' ' << s.getAge()
                  << ' ' << s.getScore() << '\n';
    }
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(N)`；
- 空间复杂度：`O(1)`。

## 易错点

- 忘记在 `Student` 初始化列表调用 `Person(name, age)`；
- 在 `Student` 里重复定义 `name`、`age`；
- 访问器漏 `const`。