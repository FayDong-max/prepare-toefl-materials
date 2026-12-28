# 托福阅读与听力材料整理

**prepare-toefl-materials** 是一个面向托福教师的 Agent Skill。把题目、答案和听力稿交给支持技能及文档处理的助手，先整理出 A4 学生卷，再按同一份题序制作答案和中文教案。

| 阅读学生卷 | 听力学生卷 |
| :--- | :--- |
| ![阅读示例：独立填词格、通知及选择题](assets/reading-preview.png) | ![听力示例：短应答、通知及英文分组标题](assets/listening-preview.png) |

以上为原创演示题的 Word 页面节选，点击图片可放大。示例只演示排版，不代表正式考试题量。

## 最快上手

**用助手整理已有课件**：在支持本地技能的 Codex 项目中，将本仓库文件夹命名为 `prepare-toefl-materials`，放到项目的 `.agents/skills/` 目录下。检查路径应为 `.agents/skills/prepare-toefl-materials/SKILL.md`。个人使用也可以放入用户主目录下的 `.agents/skills/`，两处任选其一。详见 [OpenAI 技能文档](https://learn.chatgpt.com/docs/build-skills)。

在同一项目中提供题目和答案，输入：

> 请用 $prepare-toefl-materials 整理这套阅读。只输出可编辑的 Word 学生卷。核对每个填词空的字母格，保留篇名、原题号和所有选项。

确认学生卷后，可继续输入：

> 以刚才的学生卷为准，单独做答案。填词只写完整单词。  
> 再做教师教案。逐空讲词性和语法，其他题在原文中高亮依据并解释干扰项。

**只想看效果**：跳到[本地演示](#本地演示)，不需要账号、模型或真实试题。

## 适合哪些备课任务

| 任务 | 提供的材料 | 整理结果 |
| --- | --- | --- |
| 阅读练习 | 题目 PDF、图片或 Word，最好附答案 | 每个缺失字母独立一格；篇名、材料和题目同页排版 |
| 听力练习 | 题目、答案或逐字稿，可附音频 | 保留模块和播放顺序，按英文小标题分组，移除路径与答案 |
| 分日组卷 | 多套材料、天数、每天的题型与篇数 | 按日期筛选、去重；续编时提供前一辑以便排除已用材料 |
| 答案与教案 | 定稿学生卷、答案，听力另附原文或录音 | 依最终题序配对；教师版标出证据，逐题解释解法与错项 |
| 单篇精讲 | 指定文章及题目 | 逐段英中对照、结构与长难句、逐题讲解及课堂追问 |

### 可直接使用的指令

- **听力**：按答案中的英文小标题整理这份听力。删除音频路径，不把录音原句放进学生卷。
- **组卷**：做六天练习，每天一篇填词，前三天各配两篇短阅读，后三天各配一篇学术阅读。先用日期较早的材料，不重复。缺题先报告。
- **模考**：对照适用的 ETS 官方材料核对模块、题型和时间。符合要求时在卷首标注作答时间并生成 Word。
- **精讲**：只精讲最后一篇学术阅读。先逐段翻译，再拆文章结构，最后每题单独一页讲定位、同义替换和干扰项。

## 本地演示

在仓库根目录执行以下命令。推荐 Python 3.10 或更新版本；Windows 可用 `py` 代替 `python`，macOS 或 Linux 可用 `python3`。

```bash
python -m pip install -r requirements.txt
python examples/demo.py
```

打开 `output/reading.docx` 和 `output/listening.docx` 查看排版。重复运行会重新生成这两份演示文件。听力示例不含音频，可用下面的录音稿朗读。

<details>
<summary>演示题答案与教师朗读稿</summary>

**阅读**：1. study　2. changes　3. warmer　4. B　5. A

**听力 Q1**：Could you bring my notebook back this afternoon?

**听力 Q2–Q3**：Heavy rain is expected on Saturday, so the garden workshop will take place in the science building. We'll supply the plants, gloves and shovels. Please bring a clean jar for your seedling.

**听力答案**：1. C　2. B　3. D

</details>

### 检查自己的学生卷

```bash
python scripts/worksheet.py output/reading.docx --pairs examples/pairs.json
python scripts/worksheet.py output/listening.docx
```

把示例路径换成自己的文件。`--pairs` 可选，提供它时，按学生卷中的出现顺序列出 **[已给词头, 完整单词]**，不能只写缺失词尾。例：`[["stud", "study"], ["chan", "changes"]]` 分别应有 1 格和 3 格。建议把自己的配对表放在 `private/` 中。

脚本检查 A4 竖版、疑似连写横线、音频路径及部分答案标记。提供词表时还会比对词头、空格数量和顺序。退出码 0 表示未发现或未触发这些问题；出现提示时请检查对应段落。图片中的文字、页眉页脚、跨页和题目含义需另行核对。

## 文件与能力边界

- [SKILL.md](SKILL.md)：助手执行的整理规则。默认版式已写入技能，无需原有私人模板。
- [scripts/worksheet.py](scripts/worksheet.py)：创建 Word 底稿、填词格、题目段落及检查文档的 Python 工具。
- [examples/demo.py](examples/demo.py) 和 [examples/pairs.json](examples/pairs.json)：演示如何生成并核对两份学生卷。
- [agents/openai.yaml](agents/openai.yaml)：技能名称和默认提示语。

PDF 提取、OCR、听力辨识、题目配对、中文讲解和网页核查由助手及其可用工具完成。单独运行 Python 脚本不会把任意 PDF 自动变成整套教案。没有原文或音频时，不应根据选项虚构听力内容。

本项目为独立教学辅助工具，与 ETS 无关联。仓库仅包含工作流程、工具和原创示例。请将自己的课件、录音、答题记录放在仓库之外，或使用已在 `.gitignore` 中排除的 `private/` 与 `output/` 目录。
