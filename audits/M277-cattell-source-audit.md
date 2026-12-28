# M277 Raymond B. Cattell原著身份与版本审计

## 一、关键发现：当前目录的中文书名与年份对应了两部不同著作

当前14张Skill的source_book均指向：

- *The Scientific Analysis of Personality*
- Raymond B. Cattell
- 1965
- 英文原著

但catalog.json原书目写作《人格与动机的结构和测量》（1965），这是书名与年份错配：

1. **《人格与动机的结构和测量》**对应英文原著 *Personality and Motivation: Structure and Measurement*，Raymond B. Cattell，World Book Company，1957，948页。
2. **《人格的科学分析》**对应英文原著 *The Scientific Analysis of Personality*，Raymond B. Cattell，1965；Wellcome Collection记录Harmondsworth: Penguin Books，395页。Routledge/Transaction 2017重印本的样章保留1965版权与12章目录，正文分页至397页。

因此，现有14张Skill的正文与章节页码明确对应1965年 *The Scientific Analysis of Personality*，不是1957年 *Personality and Motivation: Structure and Measurement*。本轮按Skill已有原文依据将M277校正为1965年作品；1957年著作是另一部书，不在本轮14张Skill的原著依据范围内。

## 二、版本与目录证据

### A. 1965年原著
- 标题：*The Scientific Analysis of Personality*
- 作者：Raymond B. Cattell
- 1965年首次出版；Wellcome Collection记录Harmondsworth: Penguin Books，395页，Pelican Books系列。
- Routledge/Transaction 2017样章标注First published 1965，版权©1965，目录共12章；样章保留原书页码，正文目录与当前Skill页码锚点相符。
- 12章：
  1. By What Methods Can Personality be Studied?
  2. The Formation of Personality by Environment and Heredity
  3. Personality Structure: The Larger Dimensions
  4. Further Traits, and their Integration
  5. The Techniques of Objective Personality Measurement
  6. Finer Issues in Personality Measurement: States, Instruments, Roles
  7. The Main Features of Our Dynamic Structure
  8. The Clinical Measurement of Conflict and Maladjustment
  9. Analysis of the Concept of Integration of Personality
  10. The Development of Personality
  11. Personality Testing and the School Child
  12. Personality Measurement and the Solution of Some Social Problems

来源：
- Wellcome Collection书目：https://wellcomecollection.org/works/a2phachc
- Routledge/Transaction 2017样章（1965版权、目录、页码）：https://www.routledge.com/The-Scientific-Analysis-of-Personality/Cattell/p/book/9781315134772
- Google Books / World Book 1957书目：https://books.google.com/books?id=Yep-AAAAMAAJ
- Oxford Academic 1958年书评（1957年书目、948页）：https://academic.oup.com/pmj/article-abstract/34/393/398/7052817

## 三、14张Skill的章节锚点

1. research-method-choice — Chapter 1, By What Methods Can Personality be Studied?，相关节pp.18–24。
2. behavior-situation-personality-equation — Chapter 2, The Formation of Personality by Environment and Heredity，pp.25–26。
3. trait-state-role-context — Chapter 2，pp.26–28；Chapter 6, Finer Issues in Personality Measurement: States, Instruments, Roles，pp.132–163。
4. trait-taxonomy — Chapter 2，pp.28–29；Chapter 3, Personality Structure: The Larger Dimensions，pp.53–76。
5. heritability-environment-boundary — Chapter 2，pp.32–51。
6. personality-learning-mechanisms — Chapter 2，pp.28–32；Chapter 10, The Development of Personality，pp.266–286。
7. factor-analysis-inference — Chapter 3，pp.53–76；Chapter 4, Further Traits, and their Integration，pp.77–102。
8. psychometric-source-triangulation — Chapter 3，p.60；Chapter 5, The Techniques of Objective Personality Measurement，pp.103–131；Chapter 6，pp.132–163。
9. test-validity-purpose-fit — Chapter 4，pp.81–88；Chapter 5，pp.103–131。
10. objective-test-method-effect — Chapter 5，pp.103–131；Chapter 6，pp.132–143。
11. dynamic-motivation-measurement — Chapter 2，pp.28–29；Chapter 7, The Main Features of Our Dynamic Structure，pp.164–204。
12. clinical-assessment-boundary — Chapter 8, The Clinical Measurement of Conflict and Maladjustment，pp.205–237；Chapter 12, Personality Measurement and the Solution of Some Social Problems，pp.326–343。
13. personality-integration-context — Chapter 9, Analysis of the Concept of Integration of Personality，pp.238–265。
14. school-social-assessment-ethics — Chapter 1，pp.11–24；Chapter 11, Personality Testing and the School Child，pp.287–325；Chapter 12，pp.326–366。

## 四、正文可得范围

- Routledge官方样章可核对书名、1965版权、12章目录、章节标题和部分正文；样章并非全书。
- Wellcome Collection可确认1965年Penguin版、395页。
- 当前Skill中部分章节的正文片段可得，另有若干章节仅核对正式目录和页码锚点。不能声称14张卡均已逐页核读全章。
- 当前14张Skill的R段均区分已取得正文与仅目录锚点；不将蒸馏流程伪装成Cattell原著步骤。

## 五、方法与测量边界

1. 行为预测式中的R、S、P必须按原著定义，不得把公式当成已验证的普适定律。
2. 特质分类、心境和角色需区分测量层级，不能把一次状态反应当成稳定人格。
3. 遗传率是群体与特定环境下的方差比例，不是个体“有多少人格由基因决定”。
4. 因子分析提取的是样本与测量条件下的协方差结构；因子名称和心理实体解释需独立论证。
5. L/Q/T数据来源应按原著定义与后续测量学发展区分；本轮正文未取得处必须标注待核。
6. 客观测验仍受任务内容、工具因素、动机和情境影响，不能将分数直接等同人格。
7. 信度、效度和用途匹配是不同问题；标准化不等于适用于所有人群。
8. 临床人格测量不能单独作精神障碍诊断，也不能替代临床访谈和专业评估。
9. 学校、招聘、职业指导与社会政治用途需单独进行伦理审查，预测准确性不能替代正当性。

## 六、执行结论

M277应按1965年 *The Scientific Analysis of Personality* 进行验收。catalog中的中文书名和年份已确认存在错配；1957年 *Personality and Motivation: Structure and Measurement* 是独立著作，不能混用本轮14张Skill的内容或页码。若书单原意确为1957年著作，需在书目目录另行确认后再启动独立蒸馏；本轮不擅自新增编号。
