---
name: mkskill
description: 当用户想要把某个重复性动作或流程整理成一个可复用的 skill 时使用
---

# mkskill

当用户想要创建一个新 skill 时，按以下步骤执行：

## 步骤

1. **确定 skill 名称** — 由用户命名；若未命名，选取贴合内容的英文短名（小写，连字符分隔）
2. **确定作用范围** — 询问用户：这个 skill 是只用于当前项目，还是通用工具？
   - **项目级**：保存到当前项目的 `.claude/skills/<name>/SKILL.md`
   - **全局**：保存到 `C:\Users\Siying\.claude\skills\<name>\SKILL.md`
3. **创建目录和文件** — 按上一步确定的路径写入内容
4. **写入 SKILL.md** — 按下方格式

## SKILL.md 格式

```
---
name: <skill名称>
description: <触发条件——Claude 在什么情况下应该调用这个 skill>
---

# <skill名称>

<正文内容>
```

### Front Matter 字段

- `name`：skill 的唯一标识符，英文
- `description`：**触发条件**，描述 Claude 应在什么场景下调用此 skill；写得越具体，触发越准确

### 正文内容应包含

- **用什么工具/库**：依赖、安装命令
- **怎么用**：具体步骤、代码片段、命令示例
- **避坑清单**：标注 `CRITICAL` / `NEVER` / `IMPORTANT` 的硬性规则，记录容易出错的地方
- **决策逻辑**（可选）：当 skill 涉及判断时，说明如何做选择

## IMPORTANT

- **路径不对 skill 就不会被加载**，必须确认范围再创建文件
- 项目级路径：`<project-root>/.claude/skills/<name>/SKILL.md`
- 全局路径：`C:\Users\Siying\.claude\skills\<name>\SKILL.md`
- description 写的是**触发条件**，不是功能说明；触发条件越精确，Claude 越不容易漏调或误调
- 正文用中文或英文均可，保持与用户交流语言一致
