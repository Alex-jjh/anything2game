# Group report：逻辑架构与要点（给组员看的提纲）

**用法**：这是一份**提纲和素材清单**，不是正文。课程规定报告必须是我们自己写的（AI usage is strictly forbidden），所以每一节的段落请负责的组员自己用英文写，用自己的话。下面的要点只说明"这一节要讲清楚什么"和"证据在仓库哪里"。

**格式**：≥2000 词，IEEE 双栏，10pt Times，单倍行距，Letter 纸（8.5"×11"），PDF 或 Word。
**注意**：LMO 上有一份 report guideline，最终章节以它为准。下面的结构按常见的设计与开发报告来排，拿到 guideline 后再对一遍。

## 全文主线（一句话串起来）

> 学生有大量碎片时间却读不进长文献 → 现有工具要么让你"读得更快"（摘要），要么是和材料无关的通用小游戏 → 我们的思路：把**你自己要读的材料**变成**要动脑才能过的关卡**，并且**每个答案都指回原文页** → 由此推出需求 → 设计上的每个选择都对应一条需求 → 实现把设计落地 → 测试和评审证明它能用 → 讨论隐私、版权、AI 诚实等责任 → 承认局限。

每一节结尾都应该能回答"所以这一节支持了主线的哪一步"。

## 字数预算（总计约 2300 词）

| 节 | 标题（英文建议） | 字数 | 建议负责人 |
|---|---|---|---|
| — | Abstract | 100 | 最后统一写 |
| I | Introduction | 250 | |
| II | Related Work | 250 | |
| III | Users and Requirements | 200 | |
| IV | Design | 450 | |
| V | Implementation | 450 | |
| VI | Testing and Evaluation | 250 | |
| VII | Professional, Legal, Social and Ethical Issues | 200 | |
| VIII | Limitations and Future Work | 100 | |
| IX | Team Organisation | 100 | |
| X | Conclusion | 80 | |

## 各节要点

### Abstract
- 一句问题、一句我们做了什么、一句怎么做的（Android、Kotlin、内容包、原生小游戏）、一句结果（能跑通的 demo 路径、测试情况）。

### I. Introduction
- **问题**：大学生的阅读任务（论文、slides）多，但空闲时间是碎片化的（通勤、排队、课间）。手机上读长 PDF 很痛苦。
- **现有做法的问题**：AI 摘要让人"感觉懂了"，其实只是读了一份更短的东西；而且摘要会说过头，用户分不清哪句可信。
- **洞察**：学习科学表明"被测试"比"重读"更有效（retrieval practice）。所以不是让 AI 替你读，而是把材料变成要思考才能过的关卡。
- **贡献**（列 3–4 条）：
  1. 材料 → 学习路线图（多邻国式），讲解和练习每一句都标出处页，能打开**真实 PDF 原页**；
  2. 不同知识类型对应不同玩法（frames：Classic / Case / Rookie / Escape），以及游乐场里的 10 个原生像素小游戏（两类机制：partition、allocation）；
  3. 为手机设计：单手拖拽、震动反馈、离线内容包、可选的"走路时暂停"；
  4. 统一的内容包格式：预置内容、服务器生成、导入用同一种格式。
- 证据：`docs/product/why-and-market.md` §1–§3。

### II. Related Work
- 按三类写，不用逐个罗列：
  - **讲给你听**：Paper2Galgame（视觉小说讲论文，但没有出处，PC 横屏）、NotebookLM / Gemini Notebook（有出处，但内容是被动消费的）；
  - **卡片和题库**：Quizlet、Kahoot!、Gizmo / Knowt、Anki（题型和知识类型无关，出处弱）；
  - **游戏化**：Duolingo（习惯养成做得好，但课程固定，不是你的材料）、ahafrog（输入话题生成小游戏，但不是基于你的文档）。
- 最后一段写**我们的位置**：你自己的材料 + 玩法跟着知识类型走 + 每个答案可查原文 + 手机碎片时间。
- 证据：`docs/product/why-and-market.md` §5（事实在 2026-11-19 核对过，标 `[verify]` 的写进报告前要再查）。

### III. Users and Requirements
- **目标用户**：有阅读任务的大学生（我们自己就是）。用户画像"林同学"一段话即可。
- **使用场景**：通勤、课间、等车、课前突击（和广告的三个场景呼应）。
- **需求清单**（建议做成表，编号 R1–R6，后面 IV、V 节引用这些编号）：
  - R1 几分钟内能完成一步，被打断也能回来继续；
  - R2 先讲懂再练（组员反馈一上来就答题压力大）；
  - R3 每个说法都能追溯到原文；
  - R4 单手、离线可用；
  - R5 语言要像人话，不堆术语；
  - R6 隐私：用户的材料和进度不离开设备，除非用户主动上传。
- 证据：`docs/product/PRODUCT.md`、`docs/product/team-review-2026-11-20.md`、`docs/archive/2026-11-20-team-review-chat.md`。

### IV. Design
- **整体流程**：三个页签 Spaces（学习空间）/ Playground（游乐场）/ Me（我的）。配一张截图拼图。
- **关键设计决策**（每条写：做了什么 → 为什么 → 考虑过的另一种做法 → 对应哪条需求）：
  1. **先讲后练**：路线里先是阿雅的视觉小说式讲解，再到练习（R2）。另一种做法是一上来就答题，组员评审后否掉了。
  2. **多邻国式地图**：一个章节一个单元，圆点表示完成 / 当前 / 锁定，让碎片时间有"下一步在哪"的感觉（R1）。
  3. **玩法跟知识类型走**：分类用拖拽，排序用拖顺序，"AI 摘要说过头"用 Case 的质证和"夸大"印章（`docs/product/frames.md`）。
  4. **出处统一**：同一个来源在所有地方都打开真实 PDF；只有拿不到 PDF 时才显示提取的文字，并明确标注"这是文字版"（R3，`docs/architecture/source-viewer.md`）。
  5. **"先看一眼"**：每个小游戏前先用几张卡说清楚这是什么知识、要怎么玩、目标是什么（R5）。
  6. **"走路时暂停"默认关闭**，由用户自己打开（R4、用户自主）。
  7. **角色**：原创的团子 / 皮皮 / 云朵，用户可选（`docs/design/characters.md`）。
- **可用性改进**（视频和报告都要求）：人话改写、对比度和字号、减少动画选项、单手布局、清楚的错误提示（`docs/design/plain-language-pass-2026-11-25.md`、`docs/design/design-review-2026-11-19.md`）。
- **迭代过程**：用 1–2 个"评审前 / 评审后"的例子说明设计是怎么改出来的，比如"假 PDF"问题、一上来答题压力大。

### V. Implementation
- **架构图**一张（模块：`:contract`、`:android:engine`、`:android:app`、`:server`），说明为什么这样分：引擎是纯 Kotlin，手机和服务器共用同一套规则。证据：`docs/architecture/ARCHITECTURE.md` §1–§2、README 的 mermaid 图。
- **技术栈**：Kotlin、Jetpack Compose、Ktor 服务器。
- **内容包**（`.a2gpack`）：带校验和的 zip，预置内容和服务器输出同一种格式（`docs/architecture/content-packs.md`）。
- **游戏引擎**：会话状态机、共享的进度计算（`docs/architecture/ARCHITECTURE.md` §5）。
- **手机原生功能**：系统分享菜单导入、原生拖拽、震动反馈、活动识别（可选）、离线（`docs/product/mobile-native.md`）。
- **服务器与生成**：手机从不直接调用 AI 服务，生成在我们的服务器上做；demo 里全部用预生成内容，并在界面上标明（`docs/architecture/layered-generation.md`）。
- **代码质量**：做过一次 SOLID 审查并按结果重构（`docs/architecture/solid-audit-2026-11-25.md`）。
- 这一节写"怎么做的"，不要变成功能列表；每个模块用一两句说清"它解决了哪条需求"。

### VI. Testing and Evaluation
- **自动化测试**：单元测试、截图测试（Roborazzi）、驱动真实 MainActivity 的用户旅程测试、lint。全仓约 840 个测试用例，写进报告前请跑一遍确认实际数字。
- **内容质量评估**：用评分程序比较生成方案。要**如实写**：有一个结论后来发现是噪声，已经更正（`docs/testing/eval-2026-11-19-ab.md` 开头的 Correction）。如实写这一点本身就是加分项。
- **人工评审**：组内评审和 demo 检查清单（`docs/testing/demo-review-checklist.md`、`docs/product/team-review-2026-11-20.md`）。
- 如果来得及做 3–5 人的小范围试用，这里写结果；没做就不要写。

### VII. Professional, Legal, Social and Ethical Issues
- **隐私**：本地档案，进度保存在设备上；手机不直接接触 AI 服务的密钥；服务器默认只监听本机，需要登录鉴权（`docs/architecture/ARCHITECTURE.md` §7）。
- **版权**：第三方论文不放进 git，构建时从 arXiv 下载并做校验；界面只显示短引用。
- **AI 诚实**：每句话都有出处，便于用户核对；预生成内容在界面和广告里都标明 "pre-generated"；Case 玩法本身就是教用户质疑 AI 摘要。
- **社会**：不做连续打卡的愧疚提醒；角色是原创的，不使用他人 IP。
- **用户行为数据**："走路时暂停"需要用户主动开启，活动数据只在本机使用。

### VIII. Limitations and Future Work
- 只写几条，展开留给个人报告：真机测试还不够；部分讲解脚本还需要人工复核；现场生成没有在 demo 里展示；游戏机制还不是插件式注册（审查里推迟的项目）。

### IX. Team Organisation
- 分工表（谁负责哪个模块），协作方式（monorepo、分支、评审、文档）。
- 贡献百分比要和视频里每个人自己报的一致。

### X. Conclusion
- 回到主线：材料 → 关卡 → 原文可查，做到了什么，下一步是什么。

## 配图建议（双栏里放 4–6 张就够）

| 图 | 来源 |
|---|---|
| 架构图 | README 的 mermaid 图，导出 |
| Spaces 地图 | `docs/design/screens/spaces-map/` |
| 讲解 + 真实 PDF 出处 | `docs/design/screens/explainer/`、`docs/design/screens/source-viewer/` |
| Case 拖拽和印章 | `docs/design/screens/drag/` |
| 游乐场和"先看一眼" | `docs/design/screens/playground/` |
| 需求 → 设计 → 实现对照表 | 自己做（R1–R6 各对应哪个设计和模块） |

## 交稿前自查

- [ ] 每一节都能对上主线的一步。
- [ ] R1–R6 在 IV、V 节都被引用到。
- [ ] 数字（测试数、游戏数、评估结果）是交稿前重新核对过的。
- [ ] 竞品事实里标 `[verify]` 的已经核对过。
- [ ] 正文是组员自己写的。
- [ ] 达到 2000 词，格式是 IEEE 双栏。
