# 心理学库全库整体验收日志

- **仓库**：xiangwujx/cangjie-psych-skills
- **启动日期**：2026-12-29
- **范围**：catalog.json登记的99本书、1096张Skill
- **状态**：进行中；当前完成目录／文件完整性和全局slug唯一性首轮检查，跨书内容重复与关系网络审计尚未完成。

## 一、验收标准

1. 目录、索引、manifest和实际Skill文件数量一致。
2. 全库Skill slug唯一，文件名与frontmatter name一致。
3. 相关Skill引用指向实际存在的文件；同书关联优先，跨书关联必须有明确方法协作理由。
4. 排查跨书方法重复、触发条件重叠、责任边界冲突和来源归属混淆。
5. 检查孤立节点、悬空引用、错误方向和不必要的循环关联。
6. 原著证据、版本和作者归属清楚；外部研究与蒸馏者自建方法分别标注。
7. 对影响实际调用的实质问题优先修复；低影响措辞和非关键版本差异不反复追究。

## 二、第一阶段：目录与文件完整性（2026-12-29）

- catalog.json：99本书，1096个Skill条目。
- GitHub递归文件树：1096个SKILL.md。
- 目录条目与实际文件：1096/1096匹配，无缺失、无额外文件。
- README.md、FRAMEWORK.md和manifest.json数量口径已校准为99本／1096张。
- M284已完成26/26张重蒸馏和本书引用闭合；详见M284-AUDIT-LOG.md。

## 三、全局slug唯一性首轮修复

首轮扫描发现4组跨书重复slug。对照原卡方法后，确认它们属于不同书籍来源下的不同方法版本，不应合并删除；改用更具体的名称区分：

| 原slug | 新slug | 区分依据 |
|---|---|---|
| m203 explanatory-style-rewrite | m203-peterson-explanatory-style-three-dimensions | 彼得森三维解释风格 |
| m198 behavioral-experiment-design | m198-behavioral-experiment-falsifiable-homework | 可证伪行为实验与家课 |
| m206 falsifiability-guard | m206-evolutionary-just-so-story-guard | 进化心理学适应故事审计 |
| m272 claim-strength-audit | m272-rebt-proposition-evidence-audit | REBT命题证据审计 |

- 已新建4个唯一slug路径并删除旧路径。
- 已更新15张同书Skill中的相关引用。
- 已同步更新catalog.json和SKILL-INDEX.md。
- 复核结果：1096个slug全局唯一；无重复完整slug；新旧路径均已核对；catalog与实际文件重新匹配。

## 四、待执行阶段

### 阶段2：跨书方法重复与触发边界

- 从相似slug、方法步骤、输入输出、触发条件和最终交付物识别候选重复。
- 区分真正重复、同一通用方法的不同学科实现、互补技能和不同理论立场。
- 只对责任边界或实际调用发生冲突的重复项进行合并、拆分或改名。

### 阶段3：关联网络闭合

- 提取各Skill的related_skills及正文中的显式引用。
- 排查悬空引用、跨书误连、循环关系、错误方向和孤立节点。
- 对跨书方法迁移明确标注来源库和责任边界。

### 阶段4：来源与元数据抽查

- 抽查作者、原著版本、章节锚点和外部研究归属。
- 核查frontmatter、RIA++标题、蒸馏时间和相关Skill字段。
- 不把无法取得的原著文本伪称为已核验。

## 五、当前限制

本轮目录完整性和slug检查基于GitHub目录、catalog、index及文件路径完成。跨书语义重复不能仅凭slug判定，必须继续抽取候选卡片的正文、方法步骤和触发条件；在该阶段完成前，不宣称心理学库全库验收通过。

- **最后更新**：2026-12-29
