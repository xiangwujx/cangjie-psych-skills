---
name: cangjie-m242-randomized-evidence-gate
description: |
  当有人声称某种训练、工具或政策“有效”时使用：先看研究如何分配处理、是否有对照、如何测量结果，再区分研究样本内的因果推断与向目标人群推广。《超预测》讨论随机对照实验及IARPA项目的训练试验；本Skill的证据分级是蒸馏者框架，不是作者提出的四级标准。随机分配不等于随机抽样。适用于培训评估、试点推广和方法效果审查；不适用于把单一实验结果无条件推广到所有人群。英文触发：randomized experiment / causal evidence / external validity.


source_book: 《超预测》 菲利普·泰特洛克 & 丹·加德纳
source_chapter: Chapter 2 "Illusions of Knowledge"；Chapter 4 "Superforecasters"；Chapter 8 "Perpetual Beta"
tags: [evidence, causality, evaluation, decision, method]
related_skills: [cangjie-m242-selection-effect-audit, cangjie-m242-brier-two-sided-score, cangjie-m242-score-treadmill-guard]
---

# 证据有几级，话就只能说到几级

## R — 原文 (Reading)

> Chapter 2以Cochrane的随机试验说明，随机分配能在样本足够时平衡组间既有差异，从而更有力地判断处理是否造成结果差异；作者同时指出实验并不完美，仍需严谨测量与统计检验。（Chapter 2, "Illusions of Knowledge"）
>
> Chapter 4用训练方案作例子说明：应把指南随机分配给一组预测者、另设对照组，再比较预测成绩；这段主要说明研究设计逻辑，不等于整个GJP样本是随机抽样。（Chapter 4, "Superforecasters"）
>
> Chapter 8明确区分两层关系：随机对照实验显示训练指南知识与实践存在交互——读过指南的人从实践中获益更多，实践较多的人也更能从指南中获益；作者随后另行指出，有效实践还必须配有清晰、及时的反馈。反馈是有效练习的必要条件，原文没有在此声称“训练×反馈”存在统计交互。（Chapter 8, "Perpetual Beta"）
>
> **关键区分：**随机分配处理与随机抽样招募解决不同问题。前者帮助识别样本内处理效应；后者关系到样本能否代表目标人群。原著没有提出本Skill的A/B/C/D四级证据表。

— 原著章节：Chapter 2、Chapter 4、Chapter 8。

## I — 方法论骨架 (Interpretation)

本Skill将证据审查拆为两条轴：

1. **内部效度**：是否有明确处理组与对照组、随机分配是否执行、组间差异是否可归因于处理、测量和分析是否可靠。
2. **外部效度**：参与者如何招募、谁没有参加或退出、研究样本与目标人群有何差异、结果能否迁移到其他环境。

随机分配不等于随机抽样。一个自愿报名的样本可以在内部被随机分组，从而支持对这些参与者的处理效应推断；但它不能自动证明效果适用于普通人群。反过来，代表性抽样也不能替代处理分配与对照设计。

本Skill的A/B/C/D证据挂牌是蒸馏者的沟通工具，不是原著标准。因果措辞须同时考虑随机化、依从性、流失、污染、测量质量和分析方案，不能只看是否出现“随机”二字。

## A1 — 书中的应用 (Past Application)

### 案例1：Cochrane的心脏护理病房试验（Chapter 2, "Illusions of Knowledge"）
- **问题**：新建心脏护理病房是否比居家休养更能改善心梗患者结局？
- **方法论的使用**：随机将患者分配到不同照护条件，比较结果；作者用此说明未经对照的政策实施无法排除其他解释。
- **结论**：随机分配与对照能加强因果判断，但仍需考虑样本量、测量与执行质量。

### 案例2：训练指南的随机对照证据（Chapter 4、Chapter 8）
- **问题**：概率训练指南是否能提高预测准确性？
- **方法论的使用**：Chapter 4说明将训练指南随机分配给预测者并与对照组比较的研究逻辑；Chapter 8报告训练指南带来的准确性改善，并明确写到训练知识与实践的效果相互促进；随后另行强调有效实践还需要清晰、及时的反馈。不要把“训练×实践”的交互表述扩大为“训练×反馈”的统计交互。
- **外部原始研究核对**：Mellers et al. (2014), “Psychological Strategies for Winning a Geopolitical Forecasting Tournament,” *Psychological Science*, 25(5), DOI: 10.1177/0956797614524255，报告training、teaming、tracking对校准与分辨力的改善；Chang et al. (2016), “Developing Expert Political Judgment: The Impact of Training and Practice on Judgmental Accuracy in Geopolitical Forecasting Tournaments,” *Judgment and Decision Making*, 11(5), 509–526, DOI: 10.1017/S1930297500004599，对四年赛事中的训练效应作进一步分析，报告训练组Brier表现持续优于对照组。2016年研究晚于本书出版，只作为后续验证，不能倒写成2015年原著内容。
- **结论**：训练效果应通过比较研究检验；原著叙述、其引用的研究与出版后续研究要分层报告。另需保留后续研究的细化：Chang et al. (2016)发现训练与目标练习分别贡献预测准确性，未发现跨年度稳定的交互效应；因此本书Chapter 8的训练—实践交互描述不能被概括成所有后续样本均复现的普遍规律。

## A2 — 触发场景 (Future Trigger) ★

### 用户会在什么情境下需要此 skill？

1. 培训方案要不要采购与全铺。
2. 试点效果能否作为推广依据。
3. 写项目申报里的"实践成效"表述。
4. 评估某个工具或方法是否值得投入。
5. 决定在证据不足时是否先行。

### 语言信号（出现这些就应激活）

- 「实践证明有效」「我们试过效果很好」「业内都这么做」「专家都说行」
- 「先干起来，效果自然看得见」
- 英文：random assignment / causal evidence / external validity

### 与相邻 skill 的区分

- 与 `cangjie-m242-selection-effect-audit` 的区别：那张查样本入口（找问题），本 skill 定结论等级（定措辞）。
- 与 `cangjie-m242-brier-two-sided-score` 的区别：那张给度量。
- 与 `cangjie-m242-score-treadmill-guard` 的区别：那张防度量带来的行为扭曲。

---

## E — 可执行步骤 (Execution)

1. **明确效果命题**：处理是什么、比较对象是什么、结果指标和时间窗是什么。
   - 完成标准：可检验的效果命题。
2. **检查分配设计**：是否随机分配？如何生成和执行分配？是否有对照组？
   - 完成标准：分配流程可复核。
3. **检查执行质量**：依从性、污染、退出、缺失数据和测量口径是否可能造成偏差？
   - 完成标准：列出主要风险及处理方式。
4. **判断内部效度**：结果差异能否合理归因于处理，还是仍有关键替代解释？
   - 完成标准：因果措辞与设计质量相匹配。
5. **判断外部效度**：样本如何招募，是否自愿报名，目标人群是否相似？
   - 完成标准：写明可推广的人群与环境范围。
6. **确定下一步证据**：必要时增加复现、异质性分析或不同人群验证。
   - 判停条件：只有单组前后变化 → 不作强因果结论；随机分配样本高度自选 → 仅谨慎推断该样本内效应，不自动推广至总体。

## B — 边界 (Boundary) ★

### 不要在以下情况使用此Skill
- 把“随机”二字当作研究质量的充分证明。
- 把随机分配误当随机抽样，直接推广到总体。
- 忽略退出、执行偏差、干预污染、测量误差和分析选择。

### 原著边界
- 作者用随机试验强调控制比较的重要性，同时承认实验设计并不完美。
- Chapter 8所述训练指南×实践交互与及时反馈要求是两个相邻但不同的论点，不得混写为训练×反馈交互。
- IARPA参与者是自愿报名者；项目中的随机分组不能消除招募样本的选择性。

### 来源归属
- Cochrane随机试验、IARPA训练试验与训练反馈来自原著。
- A/B/C/D挂牌、内部／外部效度审查清单和推广决策门槛是蒸馏者框架，不是作者的四级证据体系。

## 相关 skills

- composes-with: `cangjie-m242-selection-effect-audit`（问题定位）
- composes-with: `cangjie-m242-brier-two-sided-score`（度量口径）
- composes-with: `cangjie-m242-score-treadmill-guard`（行为扭曲）

## 审计信息
- **蒸馏/审计时间**：2026-12-29
- **原著核验**：Chapter 2以Cochrane随机试验解释对照设计；Chapter 4和Chapter 8讨论IARPA训练试验、随机分配、训练与反馈。外部原始研究交叉核对：Mellers et al. (2014) 为书中相关训练／团队／追踪研究的正式论文；Chang et al. (2016) 是出版后的四年训练效果分析，作为后续证据，不归入原著。
- **实质纠偏**：旧版把随机分配与随机抽样混为一谈，并将A/B/C/D证据表写成作者标准；现拆分内部效度与外部效度，证据挂牌标为蒸馏者框架。
- **证据边界**：随机分配可帮助识别研究样本内的处理效应；志愿者招募的选择性仍限制总体推广。
