---
layout: default
title: Total Payroll
nav_exclude: true
---

# Total Payroll

难度：简单
知识点：类与对象；继承；多态

## 题意

员工分两类：

- 固定薪资 `F salary`：工资是 `salary`；
- 按小时 `H hours rate`：工资是 `hours × rate`。

读入 `N` 个员工，计算所有人的总工资。要求用抽象基类 `Employee` 和两个派生类实现，通过基类指针/引用调用 `pay()`。

## 输入

第一行一个整数 `N`。

接下来 `N` 行：`F salary` 或 `H hours rate`。

所有金额为整数。

## 输出

一个整数：总工资。

## 样例

输入：

```
4
F 3000
H 20 50
H 12 80
F 4500
```

输出：

```
9460
```

## 思路

- 抽象基类 `Employee` 定义纯虚 `int pay() const`；
- `SalariedEmployee` 返回 `salary`；
- `HourlyEmployee` 返回 `hours * rate`；
- 主程序用 `vector<Employee*>` 保存对象，遍历累加 `pay()`，最后释放。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <vector>
#include <string>

class Employee {
public:
    virtual int pay() const = 0;
    virtual ~Employee() = default;
};

class SalariedEmployee : public Employee {
public:
    explicit SalariedEmployee(int salary) : salary(salary) {}
    int pay() const override { return salary; }
private:
    int salary;
};

class HourlyEmployee : public Employee {
public:
    HourlyEmployee(int hours, int rate) : hours(hours), rate(rate) {}
    int pay() const override { return hours * rate; }
private:
    int hours, rate;
};

int main() {
    int n;
    std::cin >> n;

    std::vector<Employee*> employees;
    while (n--) {
        char type;
        std::cin >> type;

        if (type == 'F') {
            int salary;
            std::cin >> salary;
            employees.push_back(new SalariedEmployee(salary));
        } else {
            int hours, rate;
            std::cin >> hours >> rate;
            employees.push_back(new HourlyEmployee(hours, rate));
        }
    }

    int total = 0;
    for (Employee* employee : employees) {
        total += employee->pay();
        delete employee;
    }

    std::cout << total << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(N)`；
- 空间复杂度：`O(N)`（存放指针）。

## 易错点

- 基类 `pay()` 忘记 `virtual` 或 `= 0`；
- 派生类 `pay()` 漏 `const`；
- `vector<Employee>` 按值存派生对象会切片；必须存指针；
- 忘记 `delete`。