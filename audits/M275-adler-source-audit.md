# M275《自卑与超越》原著溯源与Skill重建审计

## 一、书目身份与原著版本

- 作者：Alfred Adler（阿尔弗雷德·阿德勒，1870–1937）。
- 原著书名：What Life Should Mean to You。
- 初版：Boston, Little, Brown, 1931；原著扉页标注编辑 Alan Porter。
- 核读文本：Classical Adlerian Translation Project 提供的数字文本。文本说明其依据原书扫描件进行OCR及PDF制作，并明确标注为“Original 1931 Version”；文本附完整目录、正文及原书印刷页码。
- 版本边界：本轮以该数字文本作为1931年版正文的工作底本；它是扫描/OCR数字化文本，不等于逐页人工校勘的原版影印本。OCR个别拼写、断行和标点可能有误，引用时以可核读上下文为准。
- 书目交叉确认：Google Books记录1931年Little, Brown出版、300页；美国国家医学图书馆目录记录1933年英国版；S. Fischer出版社说明德文版Wozu leben wir?的英文原版于1931年以What Life Should Mean to You出版。
- 文本范围：已取得全文可检索文本，核对扉页、目录、12章正式标题、章节起始和相关正文段落；本轮并未逐页人工通读全书每一行。新Skill只把实际核读的正文观点、案例和章节锚点作为原著依据；不能据此宣称完成逐页校勘。

## 二、原著正式目录

1. Chapter I — The Meaning of Life
2. Chapter II — Mind and Body
3. Chapter III — Feelings of Inferiority and Superiority
4. Chapter IV — Early Memories
5. Chapter V — Dreams
6. Chapter VI — Family Influences
7. Chapter VII — School Influences
8. Chapter VIII — Adolescence
9. Chapter IX — Crime and Its Prevention
10. Chapter X — Occupation
11. Chapter XI — Man and Fellow Man
12. Chapter XII — Love and Marriage

以上章节标题以原著目录为准。中文译本中各小节标题、页码和分章细目可能因译者、版次而不同；本轮不将中文译本自拟的小节标题当作英文原著章节。

## 三、旧版25张Skill的主要问题

旧版25张卡的source_chapter大量使用解析稿内部的“第一节/第三节/第四章模型/表格/推理引擎/研究题目”等标题，而非1931年原著正式章节。例如：

- argument-flaw-checklist：来源锚点写为“第七节表5论证瑕疵审计”；
- five-step-case-formulation：来源锚点写为“第四章表3 个体心理学分析流程复原”；
- impostor-overwork-loop：来源锚点写为“第三节模型一”；
- marriage-equal-community：来源锚点写为“第五章家庭与婚姻”；
- same-title-different-book-check：来源锚点写为“第一节合规说明与版本风险”。

这些内容可以作为蒸馏者的后设分析线索，但不是原著的正式章节或可直接归属于阿德勒的原文方法。旧版还将部分通用论证审计、版本辨析和后设研究题目混入本书专属Skill，造成书源边界混乱、技能重复和触发职责交叉。

处理决定：旧25张全部退役，不保留旧卡作为可自动触发的活动Skill；其可用操作思路仅在确有价值时吸收为新卡的证据纪律或边界条款。旧版文件删除后，历史内容仍可从Git提交历史追溯。

## 四、新建15张Skill

1. cangjie-m275-life-meaning-three-tasks：三大生活任务地图。来源：Chapter I、X、XII。
2. cangjie-m275-life-meaning-revision：生活意义修正。来源：Chapter I。
3. cangjie-m275-mind-body-goal-integration：身心目标整合观察。来源：Chapter II。
4. cangjie-m275-inferiority-compensation-analysis：自卑与补偿路径分析。来源：Chapter III。
5. cangjie-m275-encouragement-at-discouragement：受挫点鼓励法。来源：Chapter III、VII。
6. cangjie-m275-whole-style-case-formulation：整体生活风格个案建构。来源：Chapter I、IV。
7. cangjie-m275-early-memory-interpretation：早期记忆意义访谈。来源：Chapter IV。
8. cangjie-m275-dream-goal-analysis：梦境的目标导向分析。来源：Chapter V。
9. cangjie-m275-family-cooperation-ecology：家庭合作生态分析。来源：Chapter VI。
10. cangjie-m275-school-cooperation-design：学校合作环境设计。来源：Chapter VII。
11. cangjie-m275-adolescence-independence-transition：青春期独立过渡支持。来源：Chapter VIII。
12. cangjie-m275-crime-prevention-cooperation：犯罪预防的合作路径。来源：Chapter IX。
13. cangjie-m275-occupation-contribution-design：职业任务与贡献匹配。来源：Chapter X。
14. cangjie-m275-social-interest-evidence-check：社会兴趣行为证据检验。来源：Chapter I、XI。
15. cangjie-m275-equal-partnership-cooperation：平等伴侣合作评估。来源：Chapter XI、XII。

数量由原著中可独立迁移的任务决定，不按旧版25张凑数。每张卡保留RIA++结构，包含触发场景、原著锚点、案例路径、可执行步骤、判停条件和适用边界。

## 五、原著观点与现代操作边界

- “生活意义”“追求优越”“生活风格”“社会兴趣”等是阿德勒的理论构念；新卡将其标为理论解释框架，不把它们伪装成现代心理学已完全验证的单一因果机制。
- 早期记忆和梦境仅作为当事人意义建构的线索，不作为事件事实、创伤事实或诊断证据。
- 三大生活任务的历史表述包含1931年性别二元和婚姻生育前提；新卡不把异性婚姻或生育设为普遍义务。
- 关于家庭角色、性取向、性别规范、犯罪和精神障碍的原著部分观点带有时代局限；新卡明确禁止直接作为当代事实判断。
- 犯罪预防卡不将犯罪简化为“社会兴趣不足”，同时要求法律证据、受害者安全、风险评估和结构性因素。
- 鼓励卡区分鼓励、表扬、纵容和取消责任；学校卡要求观察环境与任务结构，避免把学习困难人格化。
- 所有临床案例均作为历史案例和作者的解释示例，不以单个案例证明普遍因果。

## 六、文件状态与验收

- catalog.json：M275从旧25张更新为新15张。
- README.md：更新M275书目行；README本身未列全库Skill总数。
- SKILL-INDEX.md：更新M275技能数、slug和索引行。
- audits/M275-adler-source-audit.md：新增本审计记录。
- 旧25张M275技能文件从活动目录退役；新15张技能写入活动目录。
- 回读验收项目：文件存在性、frontmatter、source_book、source_chapter、related_skills引用、六段结构、目录数量一致性、README与索引一致性。