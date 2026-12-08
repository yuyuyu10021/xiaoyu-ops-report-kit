---
name: skill-index
description: 技能目录与路由表。凡是新任务开始时不确定该用哪个技能、想知道"有没有现成 skill 可用"、或准备动手手搓 Excel 汇总/看板/课件/文档/自动化之前，先调用本技能查目录，避免重复造轮子或漏用已装技能。Skill catalog & router — consult before starting any task or when choosing a skill.
---

# 技能目录（每次接任务先扫这张表）

> **为什么需要这个文件**：很多 AI 客户端开场只显示技能英文名、不显示描述，光看名字猜不出用途。
> 踩坑教训：`ops-report-kit` 早已装好，接了完全匹配的任务却没被调用，AI 自己从头手搓了一遍。
> **约定：接任务 → 先扫路由表 → 有匹配就调用对应 skill → 没有才手搓。**

## 路由表：任务特征 → 用什么

| 任务特征 | 用什么 | 说明 |
|---|---|---|
| 一堆散乱业务 Excel → 合并成汇总底稿 + 经营/数据看板 + 按人拆分单据 | `ops-report-kit` | 四阶段流水线（摸底→底稿→重算验证→看板→拆分单），自带 Windows 重算补丁，勿手搓 |
| 读写/编辑单个 Excel/CSV（公式、格式、图表、数据清洗） | `xlsx` | anthropics 官方；全公式驱动 + LibreOffice 重算规范 |
| 做网页/看板/UI，要求"好看、不像 AI 模板" | `frontend-design` | 官方设计方法论；先出设计方案再编码，附 AI 俗手黑名单 |
| Word / PDF / PPT 生成或编辑 | `docx` / `pdf` / `pptx` | 官方文档处理技能 |
| 造一个新 skill | `skill-creator` | 标准化封装与目录结构检查 |

## 自装技能详表（维护重点）

### ops-report-kit —— 经营报表三件套
- 位置：`~/.agents/skills/ops-report-kit/`（如用 WorkBuddy 请同步至 `~/.codebuddy/skills/ops-report-kit/`）
- 干什么：多张散乱业务 Excel → ① 公式驱动汇总底稿（xlsx）② 单文件 HTML 经营看板（可按大区/人员筛选、提成一键隐藏、双击直开）③ 按人拆分的保密确认单
- 何时用：经营汇总、年度/季度报表、销售提成核算、业绩核对、老板看板、dashboard、合并多表、拆分个人单据
- 关键资产：`scripts/inspect_sources.py`（源表摸底）、`scripts/recalc_win.py`（Windows LibreOffice 重算补丁，`RECALC_TARGET` 环境变量传目标文件）

### xlsx —— Excel 全能（anthropics 官方，本地副本）
- 位置：`~/.agents/skills/xlsx/`（或你当前工具对应的 skills 目录）
- 要点：全公式不写死值；写完必须 LibreOffice 重算（`scripts/recalc.py`）；禁用 XLOOKUP/FILTER 等 LO 不支持的函数；批注所有假设

### frontend-design —— UI 设计（anthropics 官方，本地副本）
- 位置：`~/.agents/skills/frontend-design/`
- 要点：先出设计方案（概念、色板、字体、版式、唯一记忆点）再编码；自查 AI 模板俗手清单

## 维护约定（重要）

1. **装/写新 skill 后必须回来登记**：路由表加一行 + 详表加一节（名字、位置、一句话用途、触发词）。不登记 = 下次照样找不到，等于白做。
2. 使用某 skill 时发现实际用途与本目录记载不符 → 当场修正这条记录。
3. 删除 skill → 同步删除对应记录。
4. 路由表没匹配的任务且手搓完成 → 评估是否值得沉淀为新 skill（用 `skill-creator`），做出来立即登记。
