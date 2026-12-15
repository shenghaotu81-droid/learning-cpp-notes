---
layout: default
title: Campus Shuttle Card
nav_exclude: true
---

# Campus Shuttle Card

难度：困难
知识点：类与对象；封装；计费模拟

## 题意

实现一个校园班车卡系统。所有金额以「分」为整数存储（100 分 = 1 元），不要用浮点存钱。

### ShuttleCard

- 构造：姓名 + 初始余额；初始余额为负时按 0 处理；乘车历史为空。
- `topUp(fen)`：`fen > 0` 时加钱并返回 `true`，否则不改并返回 `false`。
- `balanceFen()`、`rideCount()`、`ownerName()` 返回对应信息。

### 乘车 `takeRide(day, minuteOfDay, routeId, distanceKm)`

- 普通票价：`ceil(200 + 35 × distanceKm)` 分；
- 换乘：与最近一次成功乘车同一天，且时间差 ≤ 30 分钟（含），减 100 分，票价不低于 0；
- 每日上限 800 分：如果本次票价会超过当日累计 800，只收达到 800 所需的差额；达到 800 后，当天后续成功乘车收 0 分；新的一天累计重置为 0。
- 满足任一条件则拒绝并保持对象不变：
    - `day < 0`、`minuteOfDay` 不在 0–1439、`routeId <= 0`、`distanceKm <= 0`；
    - 本次时间早于最近一次成功乘车；
    - 余额不足以支付最终费用。
- 成功则扣费、记录历史并返回 `true`；同一时间允许。

### 输出

- `TOPUP fen`：`OK` / `REJECTED`
- `RIDE ...`：`OK` / `REJECTED`
- `BALANCE`：当前余额（分）
- `STATEMENT`：按下方格式输出

```
Owner: <name>
Balance: CNY<yuan>.<two digits>
Rides: <count>
Day <day> <HH>:<MM> Route <routeId> <distance.2f>km CNY<yuan>.<two digits>
```

## 样例

输入：

```
Ming 500
5
TOPUP 200
TOPUP 0
RIDE 0 480 1 1.50
BALANCE
STATEMENT
```

输出：

```
OK
REJECTED
OK
447
Owner: Ming
Balance: CNY4.47
Rides: 1
Day 0 08:00 Route 1 1.50km CNY2.53
```

## 思路

- 金额全用 `int` 分；票价用 `ceil` 算一次，再转整数；
- 维护 `lastDay`、`lastMinute`、`dayTotal`、`hasLast`；
- 换乘：`day == lastDay && minute - lastMinute <= 30`；
- 每日上限：`charge = min(fare, max(0, 800 - dayTotal))`；
- 先算最终 charge，再检查余额；失败时对象不变。

## 标准答案（C++17）

```cpp
#include <cmath>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

struct Ride {
    int day;
    int minute;
    int routeId;
    double distanceKm;
    int fareFen;
};

class ShuttleCard {
public:
    ShuttleCard(std::string name, int initialFen)
        : name(std::move(name)), balanceFen(initialFen < 0 ? 0 : initialFen) {}

    const std::string& ownerName() const { return name; }
    int balanceFenValue() const { return balanceFen; }
    int rideCount() const { return static_cast<int>(history.size()); }

    bool topUp(int fen) {
        if (fen <= 0) return false;
        balanceFen += fen;
        return true;
    }

    bool takeRide(int day, int minute, int routeId, double distanceKm) {
        if (day < 0 || minute < 0 || minute > 1439) return false;
        if (routeId <= 0 || distanceKm <= 0) return false;
        if (hasLast) {
            if (day < lastDay) return false;
            if (day == lastDay && minute < lastMinute) return false;
        }

        int fare = static_cast<int>(std::ceil(200.0 + 35.0 * distanceKm));
        if (hasLast && day == lastDay && minute - lastMinute <= 30) {
            fare -= 100;
            if (fare < 0) fare = 0;
        }

        if (!hasDay || day != currentDay) {
            currentDay = day;
            dayTotal = 0;
            hasDay = true;
        }

        int remaining = 800 - dayTotal;
        if (remaining < 0) remaining = 0;
        int charge = fare < remaining ? fare : remaining;
        if (balanceFen < charge) return false;

        balanceFen -= charge;
        dayTotal += charge;
        history.push_back({day, minute, routeId, distanceKm, charge});
        hasLast = true;
        lastDay = day;
        lastMinute = minute;
        return true;
    }

    void printStatement(std::ostream& os) const {
        os << "Owner: " << name << '\n';
        os << "Balance: CNY" << money(balanceFen) << '\n';
        os << "Rides: " << history.size() << '\n';

        for (const Ride& ride : history) {
            os << "Day " << ride.day << ' '
               << std::setw(2) << std::setfill('0') << ride.minute / 60 << ':'
               << std::setw(2) << ride.minute % 60 << std::setfill(' ') << ' '
               << "Route " << ride.routeId << ' '
               << std::fixed << std::setprecision(2) << ride.distanceKm << "km CNY"
               << money(ride.fareFen) << '\n';
        }
    }

private:
    static std::string money(int fen) {
        std::ostringstream out;
        out << fen / 100 << '.' << std::setw(2) << std::setfill('0') << fen % 100;
        return out.str();
    }

    std::string name;
    int balanceFen;
    std::vector<Ride> history;

    bool hasLast = false;
    int lastDay = 0;
    int lastMinute = 0;

    bool hasDay = false;
    int currentDay = 0;
    int dayTotal = 0;
};

int main() {
    std::string name;
    int initial;
    std::cin >> name >> initial;

    ShuttleCard card(name, initial);

    int q;
    std::cin >> q;
    while (q--) {
        std::string cmd;
        std::cin >> cmd;

        if (cmd == "TOPUP") {
            int fen;
            std::cin >> fen;
            std::cout << (card.topUp(fen) ? "OK" : "REJECTED") << '\n';
        } else if (cmd == "RIDE") {
            int day, minute, route;
            double distance;
            std::cin >> day >> minute >> route >> distance;
            std::cout << (card.takeRide(day, minute, route, distance) ? "OK" : "REJECTED") << '\n';
        } else if (cmd == "BALANCE") {
            std::cout << card.balanceFenValue() << '\n';
        } else if (cmd == "STATEMENT") {
            card.printStatement(std::cout);
        }
    }
    return 0;
}
```

## 复杂度

- 每条操作 `O(1)`，`STATEMENT` 为 `O(乘车次数)`；
- 空间 `O(乘车次数)`。

## 易错点

- 用 `double` 存钱；
- 每日上限不是「票价减到 800」，而是只收达到 800 的差额；
- 换乘判断用 `< 30` 而不是 `<= 30`；
- 失败时已经扣了钱/记了历史；
- 金额格式 `CNY2.5` 而不是 `CNY2.50`。