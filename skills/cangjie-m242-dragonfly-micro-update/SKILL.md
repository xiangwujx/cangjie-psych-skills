---
name: cangjie-m242-dragonfly-micro-update
description: |
  当新信息出现，需要判断应小幅更新还是大幅改判时使用：记录原概率、证据的诊断价值、调整方向与新概率；弱信号通常小幅调整，能推翻关键前提的诊断性证据可以大幅改判。《超预测》把“dragonfly-eyed”（整合多种视角）与“thoughtful updaters”（事实变化时修正判断）分开讨论；本Skill只处理后者。适用于持续风险监测、政策和项目预测、概率判断复盘；不适用于把每条新闻都当作新证据。英文触发：incremental belief updating / thoughtful updater.


source_book: 《超预测》 菲利普·泰特洛克 & 丹·加德纳
source_chapter: Chapter 3 "Keeping Score" (section "Dragonfly Eye")；Chapter 7 "Supernewsjunkies?"；Chapter 8 "Perpetual Beta"；Appendix, Commandment 4
tags: [updating, bayes, tracking, bias, judgment]
related_skills: [cangjie-m242-settle-able-proposition-card, cangjie-m242-fermi-decomposition, cangjie-m242-score-treadmill-guard]
---

# 渐进更新：按证据强度修正信念

## R — 原文 (Reading)

> Chapter 3的“Dragonfly Eye”指整合多种视角；Chapter 7讨论事实变化时的小幅、渐进式更新及必要时大幅改判；Chapter 8以“Perpetual Beta”强调持续练习、反馈和修正。三者相关但不等同，不能把“蜻蜓眼”误写为更新步长。（Chapter 3、Chapter 7、Chapter 8）
>
> Chapter 7讨论持续跟踪新信息与更新判断，并指出优秀预测者常作小幅、渐进式更新；但当关键证据显示原有判断基础失效时，也应重新评估甚至大幅改判。Chapter 8强调持续练习、反馈和修正。（Chapter 7–8）
>
> 附录第4条要求在对证据反应不足与反应过度之间保持平衡。原著没有给出固定百分点步长或“每条新闻都小幅更新”的机械规则。（Appendix, Commandment 4）

— 原著章节：Chapter 7、Chapter 8、Appendix。

## I — 方法论骨架 (Interpretation)

更新不是追逐新闻，而是**根据新证据的诊断价值修正先验判断**。记录四个量：原概率、证据内容、证据在不同假设下出现的可能性、更新后的概率。能估计似然比时，可用贝叶斯定理的赔率形式理解：
\[
\text{后验赔率}=\text{先验赔率}\times\text{似然比}
\]
其中似然比为“证据在假设成立时出现的概率”除以“证据在假设不成立时出现的概率”。这条公式是原著在Chapter 7介绍Bayes theorem时给出的通用关系；本卡将其转成逐条证据的记录工具，属于操作化，不表示作者要求每次更新都精确计算似然比。
无法量化似然比时，至少说明证据为何支持或削弱某个假设，并给出更新区间。

小幅更新适用于方向明确但诊断性有限的信号；若证据推翻原判断所依赖的关键前提，应重新建模并大幅调整。小步不是目的，校正判断才是目的。固定“每次±5个百分点”或只准微调，均不是原著规则。

“蜻蜓眼”属于多视角整合技能；本卡只处理事实变化后的信念更新。

## A1 — 书中的应用 (Past Application)

### 案例：Bill Flack、Devyn Duffy与Doug Lorch的更新（Chapter 7, "Supernewsjunkies?"）
- **问题**：预测提出后，如何持续吸收新闻而不被噪声牵引？
- **方法论的使用**：作者描述Devyn Duffy设置新闻提醒并频繁更新；同时用Doug Lorch面对北极海冰预测时的案例说明，当原先依赖的报告明显失效时，应回到起点重估，而非机械地继续小幅调整。
- **结论**：渐进更新是常见做法，但遇到诊断性强、足以推翻关键前提的证据时，允许大幅重估。

## A2 — 触发场景 (Future Trigger) ★

### 用户会在什么情境下需要此 skill？

1. 长期议题的持续跟踪（项目、纠纷、政策）。
2. 舆情突变后的判断调整。
3. 经营与投资预期管理。
4. 团队对同一风险反复改口。
5. 自查"该动却不动"。

### 语言信号（出现这些就应激活）

- 「这下彻底变了」「看到新闻就改」「一天三变」「等大消息再说」
- 「听说……所以肯定……」
- 英文：incremental belief updating / thoughtful updater

### 与相邻 skill 的区分

- 与 `cangjie-m242-settle-able-proposition-card` 的区别：那张建命题，本 skill 改命题的概率。
- 与 `cangjie-m242-score-treadmill-guard` 的区别：那张防评分制度副作用，本 skill 防更新失序。
- 与 `cangjie-m242-failed-to-settle-fallback` 的区别：那张给不可结算情形的替代法。

---

## E — 可执行步骤 (Execution)

1. **封存当前判断**：概率、日期、主要依据和关键假设。
   - 完成标准：有可追溯的旧版本。
2. **识别新证据**：记录来源、时间、是否独立、是否可核验。
   - 完成标准：证据记录一条。
3. **评估诊断价值**：问该证据在“事件会发生”与“事件不会发生”两种假设下分别有多可能。
   - 完成标准：方向和强弱各有理由；能估似然比时记录估计。
4. **决定更新幅度**：弱而可靠的信号通常小幅调整；能推翻关键假设的证据可以大幅改判。
   - 完成标准：写明为何采用该幅度，不套固定百分点。
5. **记录新旧差异**：旧概率→新概率，并写出改变的具体依据。
   - 完成标准：一条版本记录。
6. **设复查条件**：什么新信息会使当前更新再次调整或撤回。
   - 判停条件：来源无法核验或只是热度变化 → 暂不更新；原关键假设被直接推翻 → 停止微调，重新建立预测。

## B — 边界 (Boundary) ★

### 不要在以下情况使用此Skill
- 新消息没有新增信息，只是重复传播或情绪升温。
- 预测命题、结算标准或时间范围已经改变，却没有先重定义问题。
- 证据足以推翻原有模型时，仍以“小步更新”为纪律。

### 原著边界
- 作者明确指出，更新频率高本身不足以解释优秀预测；初始判断质量与持续更新都重要。
- 作者以Doug Lorch大幅回退的案例说明，机械坚持“小步更新”可能更糟。
- “dragonfly-eyed”是多视角综合，不是更新步长规则。

### 来源归属
- 渐进更新、诊断性信号和必要时大幅重估来自原著案例。
- 贝叶斯赔率公式及其先验赔率、似然比、后验赔率关系见原著Chapter 7对Bayes theorem的介绍；本Skill的逐条证据记录表和复查流程属于蒸馏者操作化。原著不要求每次新闻更新都精确估算似然比。

## 相关 skills

- composes-with: `cangjie-m242-settle-able-proposition-card`（命题基准）
- composes-with: `cangjie-m242-fermi-decomposition`（初值来源）
- composes-with: `cangjie-m242-score-treadmill-guard`（评分副作用）

## 审计信息
- **蒸馏/审计时间**：2026-12-29
- **原著核验**：Chapter 3“Dragonfly Eye”讨论多视角整合；Chapter 7讨论渐进更新和例外；Chapter 8讨论持续练习与修正；Appendix Commandment 4强调更新幅度需有判断。
- **实质纠偏**：旧版把“dragonfly-eyed”（多视角综合）误写为“蜻蜓式微调更新”，并添加原著没有的固定步长区间；现已拆分概念，删除固定步长。
- **证据边界**：微调不是绝对规则；关键假设被推翻时可以大幅重估。
