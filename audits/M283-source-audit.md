# M283《知识之树》原著身份与旧版Skill预审记录

## 一、目标书目与原著身份

- 目录名称：**《知识之树：人类理解的生物学根源》**，Humberto R. Maturana 与 Francisco J. Varela。
- 西班牙语原著：*El árbol del conocimiento: las bases biológicas del entendimiento humano*（1984），Editorial Universitaria／Programa de Comunicación Transcultural, Organización de Estados Americanos，Santiago de Chile，约171页。
- 题名存在书目变体：部分作者书目写作“las bases biológicas del conocer humano”；本次以智利国家图书馆／Open Library的1984年记录及瓦雷拉基金会书目所列题名为主，并在正式引用时按所用实体版本版权页统一。
- 西班牙语后续版本：Editorial Universitaria多次重印；1990年马德里Editorial Debate版约219页，图书馆目录列为该出版社的第1版。它不是1984年原始出版记录，不应与1984年OEA／Editorial Universitaria版混作同一版次。
- 英译本：*The Tree of Knowledge: The Biological Roots of Human Understanding*，Robert Paolucci译，Shambhala，1987；1992年修订版增加Francisco Varela的Afterword。英译本可作辅助对照，不替代西班牙语原著。
- 中文目录当前只登记中文书名与作者，未登记译者、出版社、ISBN或对应英／西文版次。不能根据中文副标题直接推断译本究竟依据1987年英译还是西班牙语版本。

## 二、版本结构差异：必须避免章节号混用

### 西班牙语1990年版图书馆目录列出的九章

1. Capítulo I. Conocer el conocer
2. Capítulo II. La organización de lo vivo
3. Capítulo III. Historia: reproducción y herencia
4. Capítulo IV. La vida de los metacelulares
5. Capítulo V. La deriva natural de los seres vivos
6. Capítulo VI. Dominios conductuales
7. Capítulo VII. Sistema nervioso y conocimiento
8. Capítulo VIII. Los fenómenos sociales
9. Capítulo IX. Dominios lingüísticos y conciencia humana

### 英译本结构

1987／1992年英译本目录将上述主题译为英文第1—9章，并另列Chapter 10: “The Tree of Knowledge”。1992年修订版另含Varela Afterword。

因此，旧Skill中引用的英文Chapter 10 “The Knowledge of Knowledge Compels”不能不加说明地写成西班牙语原著第10章。须对照西班牙语版本，判断其在原著中属于第IX章的结尾、结语还是独立结构；未核实前统一标注“英译本第10章／结尾部分，西班牙语原著位置待核”。

## 三、旧版24张Skill的初步问题

1. **原著与英译混用**：多张卡的章节标题、引文和页码直接采用英译本，尚未逐条映射到西班牙语原著。
2. **伪章节锚点**：`第7.1`、`第7.3`、`第4.5`、`第6.3`等编号不是已确认的原著章号；其中部分明显是蒸馏分析稿的内部小节或场景编号，不能放入`source_chapter`冒充原著位置。
3. **蒸馏流程误归作者**：`cangjie-m283-five-step-maturana-loop`把五步审查程序写成“第5.3节专属流程”，但五步顺序属于蒸馏者后设操作，不是Maturana与Varela命名的作者模型。
4. **外部研究混入原著**：
   - `adaptivity-patch`：Di Paolo 2005的适应性／生成主义讨论，是后续外部理论。
   - `autopoiesis-overreach`：Maturana 2002及Mingers等后续争论，需逐篇核实，不是1984原著直接论述。
   - `representation-pressure-test`：Fodor与Pylyshyn 1988对连接主义的批评，是外部争论。
   - `experience-gap`：关于经验现象与意识解释缺口的批评，需补足确切来源和文本位置。
5. **现代应用误归原著**：
   - `ai-autonomy-ruler`是对AI系统的当代应用，不是原著内容；其中“训练一次成形、参数不变、没有自身维持域”等断言需要技术性拆分，不能一概而论。
   - `education-as-perturbation`是将结构决定、扰动与结构耦合迁移到教育的应用，不是作者在本书中提出的教学流程。
6. **规范性推论需拆分**：
   - `knowledge-compels-ethics`依据英译本结尾关于“知识的知识”与伦理责任的论述，可作为原著主题。
   - `love-normative-gap`提出“描述性社会条件如何推出规范性义务”的哲学质疑，属于蒸馏者批判性分析，不得伪装为作者承认的逻辑缺口。
7. **概念过度延伸风险**：`mind-not-in-brain`、`communication-no-transmission`、`operational-closure`等卡必须分别说明作者的操作性定义，不能简化成“心智完全不在脑中”“沟通没有信息”等绝对命题。
8. **引文状态**：旧卡中的英文引文和中文“自译”目前主要以英译本为参照；在未取得可核西班牙语正文前，不得标为“西班牙语原文逐字核验”。

## 四、相关仓颉Skill方法调用

本书涉及生命科学、认识论、科学解释与观察者问题。本轮读取并调用以下科学方法Skills作为审查工具：
- `cangjie-whewell-thought-fact-coordination`：区分经验事实与概念组织，防止把观察与解释混为一谈。
- `cangjie-whewell-theory-fact-audit`：检查理论前提、经验依据、反例和理论修订条件。
- `cangjie-whewell-experience-evidence-calibration`：区分经验输入、观察条件、解释观念和独立检验。

这些惠威尔方法是本次审查的外部方法工具，不是Maturana与Varela原著内容。哲学Skill库未检索到直接以“自创生／知识之树”为对象的现成Skill；本次不以无关哲学卡片强行套用。

## 五、当前材料可得范围

- 已取得：1984年西班牙语原著书目记录；智利国家图书馆关于原书171页及出版背景的记录；西班牙语1990年版的九章目录；1987年英译本与1992年修订版的书目信息及英译本目录。
- Library检索未发现用户上传的西班牙语原著或完整中文译本；检索到的相关文件主要为书目分类表和用户既有生命哲学论文，不能替代原著正文。
- 目前尚未取得可逐章核对的1984年西班牙语原著全文。因此，现阶段只能完成版本身份、目录映射和旧Skill来源归属审计；不能声称已完成西班牙语原著逐页校勘。

## 六、下一步执行

1. 先将24张卡的`source_book`统一补全为1984年西班牙语原著，并把英译本明确标作辅助版本。
2. 将英译本第1—9章逐项映射到西班牙语九章；第10章结尾内容单独标注待核，不直接编号为西班牙语第10章。
3. 将蒸馏者流程、后续理论、批判性分析和现代应用从原著论述中拆分。
4. 逐张重蒸馏，决定保留、合并、删除或新建；不为维持24张数量而保留重复卡。
5. 最后完成索引、关联网络与证据边界闭合。

本文件为预审记录，不代表M283已经验收通过。
