---
layout: default
title: Battle Simulator
nav_exclude: true
---

# Battle Simulator

难度：困难
知识点：类设计；继承；多态；模拟

## 题意

模拟 Team A 与 Team B 的战斗。每个角色有名字、攻击力 `atk`、当前 HP；初始 HP 为最大 HP，伤害后最低为 0，0 HP 即阵亡。

每轮：Team A 的存活成员按输入顺序行动，然后 Team B 的存活成员按输入顺序行动。

- 攻击者选择**当前 HP 最低的存活敌人**；HP 相同选输入顺序靠前的；
- 每次行动重新选目标；
- 某队最后一名成员阵亡后立即结束。

职业：

- `Warrior`：每次造成 `atk` 伤害；
- `Mage`：回合开始时 HP > 10，造成 `2 × atk` 伤害，然后自身失去 10 HP；HP ≤ 10 时跳过施法并输出 exhausted；
- `Healer`：选择 HP 最低的受伤存活队友（可包括自己；HP 相同按输入顺序），恢复 `atk` HP，不超过最大 HP；没有受伤队友则跳过；
- `Rogue`：第 3、6、9… 次攻击造成 `3 × atk`，其余造成 `atk`；每个 Rogue 独立计数。

## 输出事件

- 攻击：`X deals D damage to Y.` 然后 `Y has H HP left.`
- 击杀：再输出 `Y is defeated.`
- Mage 施法后：`X loses 10 HP from casting. X has H HP left.`
- Mage 力竭：`X is too exhausted to cast.`
- Healer 治疗：`X heals Y for N HP. Y has H HP left.`
- Healer 无人可治：`X finds no one to heal.`

战斗结束输出 `Team W wins in R rounds.`，然后按 A 输入顺序、B 输入顺序逐个输出：`X the C leaves the battlefield.`（已阵亡的也输出）。

## 输入

第一行 `nA`，接着 `nA` 行 `type name hp atk`；然后 `nB`，接着 `nB` 行。

约束：`1 ≤ nA, nB ≤ 5`，HP 1–500，atk 1–100，名字唯一。

## 样例

输入：

```
1
Warrior Arthas 100 25
1
Warrior Grom 90 20
```

输出：

```
Arthas deals 25 damage to Grom.
Grom has 65 HP left.
Grom deals 20 damage to Arthas.
Arthas has 80 HP left.
Arthas deals 25 damage to Grom.
Grom has 40 HP left.
Grom deals 20 damage to Arthas.
Arthas has 60 HP left.
Arthas deals 25 damage to Grom.
Grom has 15 HP left.
Grom deals 20 damage to Arthas.
Arthas has 40 HP left.
Arthas deals 25 damage to Grom.
Grom has 0 HP left.
Grom is defeated.
Team A wins in 4 rounds.
Arthas the Warrior leaves the battlefield.
Grom the Warrior leaves the battlefield.
```

## 思路

- 抽象基类 `Character` 保存名字/HP/攻击/职业；
- 基类提供选目标、造成伤害、治疗等受保护辅助；
- 四个派生类重写 `act()`；
- 工厂函数按字符串创建对象；
- 主循环按轮处理两队，某队全灭立即退出；
- 结束后统一输出离场并释放。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <string>
#include <utility>
#include <vector>

class Character {
public:
    Character(std::string name, int hp, int atk, std::string type)
        : name(std::move(name)), hp(hp), maxHp(hp), atk(atk), type(std::move(type)) {}
    virtual ~Character() = default;

    bool alive() const { return hp > 0; }
    int getHp() const { return hp; }
    int getMaxHp() const { return maxHp; }
    const std::string& getName() const { return name; }
    const std::string& getType() const { return type; }

    void heal(int amount) {
        hp += amount;
        if (hp > maxHp) hp = maxHp;
    }

    virtual void act(std::vector<Character*>& allies,
                     std::vector<Character*>& enemies) = 0;

protected:
    Character* chooseTarget(std::vector<Character*>& enemies) {
        Character* target = nullptr;
        for (Character* c : enemies) {
            if (!c->alive()) continue;
            if (target == nullptr || c->getHp() < target->getHp()) target = c;
        }
        return target;
    }

    void dealDamage(Character* target, int damage) {
        std::cout << name << " deals " << damage << " damage to "
                  << target->name << ".\n";
        target->hp -= damage;
        if (target->hp < 0) target->hp = 0;
        std::cout << target->name << " has " << target->hp << " HP left.\n";
        if (target->hp == 0) {
            std::cout << target->name << " is defeated.\n";
        }
    }

    std::string name;
    int hp;
    int maxHp;
    int atk;
    std::string type;
};

class Warrior : public Character {
public:
    Warrior(std::string name, int hp, int atk)
        : Character(std::move(name), hp, atk, "Warrior") {}

    void act(std::vector<Character*>&, std::vector<Character*>& enemies) override {
        if (Character* target = chooseTarget(enemies)) dealDamage(target, atk);
    }
};

class Mage : public Character {
public:
    Mage(std::string name, int hp, int atk)
        : Character(std::move(name), hp, atk, "Mage") {}

    void act(std::vector<Character*>&, std::vector<Character*>& enemies) override {
        if (hp <= 10) {
            std::cout << name << " is too exhausted to cast.\n";
            return;
        }
        if (Character* target = chooseTarget(enemies)) {
            dealDamage(target, 2 * atk);
            hp -= 10;
            std::cout << name << " loses 10 HP from casting. "
                      << name << " has " << hp << " HP left.\n";
        }
    }
};

class Healer : public Character {
public:
    Healer(std::string name, int hp, int atk)
        : Character(std::move(name), hp, atk, "Healer") {}

    void act(std::vector<Character*>& allies, std::vector<Character*>&) override {
        Character* target = nullptr;
        for (Character* c : allies) {
            if (!c->alive() || c->getHp() >= c->getMaxHp()) continue;
            if (target == nullptr || c->getHp() < target->getHp()) target = c;
        }

        if (!target) {
            std::cout << name << " finds no one to heal.\n";
            return;
        }

        int healed = atk;
        if (target->getHp() + healed > target->getMaxHp()) {
            healed = target->getMaxHp() - target->getHp();
        }
        target->heal(healed);
        std::cout << name << " heals " << target->getName() << " for " << healed
                  << " HP. " << target->getName() << " has " << target->getHp()
                  << " HP left.\n";
    }
};

class Rogue : public Character {
public:
    Rogue(std::string name, int hp, int atk)
        : Character(std::move(name), hp, atk, "Rogue") {}

    void act(std::vector<Character*>&, std::vector<Character*>& enemies) override {
        if (Character* target = chooseTarget(enemies)) {
            ++attacks;
            int damage = (attacks % 3 == 0) ? 3 * atk : atk;
            dealDamage(target, damage);
        }
    }

private:
    int attacks = 0;
};

Character* createCharacter(const std::string& type, const std::string& name,
                           int hp, int atk) {
    if (type == "Warrior") return new Warrior(name, hp, atk);
    if (type == "Mage") return new Mage(name, hp, atk);
    if (type == "Healer") return new Healer(name, hp, atk);
    return new Rogue(name, hp, atk);
}

bool teamAlive(const std::vector<Character*>& team) {
    for (Character* c : team) if (c->alive()) return true;
    return false;
}

int main() {
    int nA;
    std::cin >> nA;
    std::vector<Character*> teamA;
    for (int i = 0; i < nA; ++i) {
        std::string type, name;
        int hp, atk;
        std::cin >> type >> name >> hp >> atk;
        teamA.push_back(createCharacter(type, name, hp, atk));
    }

    int nB;
    std::cin >> nB;
    std::vector<Character*> teamB;
    for (int i = 0; i < nB; ++i) {
        std::string type, name;
        int hp, atk;
        std::cin >> type >> name >> hp >> atk;
        teamB.push_back(createCharacter(type, name, hp, atk));
    }

    int round = 1;
    while (teamAlive(teamA) && teamAlive(teamB)) {
        for (Character* c : teamA) if (c->alive()) c->act(teamA, teamB);
        if (!teamAlive(teamB)) break;
        for (Character* c : teamB) if (c->alive()) c->act(teamB, teamA);
        if (!teamAlive(teamA)) break;
        ++round;
    }

    char winner = teamAlive(teamA) ? 'A' : 'B';
    std::cout << "Team " << winner << " wins in " << round << " rounds.\n";

    for (Character* c : teamA) {
        std::cout << c->getName() << " the " << c->getType()
                  << " leaves the battlefield.\n";
        delete c;
    }
    for (Character* c : teamB) {
        std::cout << c->getName() << " the " << c->getType()
                  << " leaves the battlefield.\n";
        delete c;
    }
    return 0;
}
```

## 复杂度

- 每轮最多 `5 × 2` 次行动，行动 `O(5)`；总规模很小；
- 空间 `O(nA + nB)`。

## 易错点

- 目标 HP 相同没有按输入顺序选；
- Mage 力竭时仍扣血；
- Healer 不能治疗自己，或没有按最低 HP 选；
- Rogue 计数没有独立；
- 阵亡角色仍行动；
- 结束后忘记输出已阵亡角色的离场行。