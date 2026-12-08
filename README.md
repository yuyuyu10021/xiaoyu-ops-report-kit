# xiaoyu-ops-report-kit · 经营报表三件套 Skill + 防 AI 失忆技能总目录模板

> 把散乱的业务 Excel 变成直接可交差的**经营报表三件套**：**全公式汇总底稿（xlsx）→ 35 KB 单文件国风交互看板（HTML）→ 按人拆分保密确认单（xlsx）**，外加一套解决「装了 Skill 却不触发」的 **`skill-index` 总目录路由模板**。
> 来自「小鱼AI实战笔记」第三期实战沉淀（169 个动态公式零报错 + 35 KB 手机直开看板 + 5 份一人一档保密提成单全流程实测验证）。

## 它解决什么痛点

1. **散乱源表暗雷多，合表极易背锅**：自动摸底多张表里的跨区重复单、金额缺失、手敲死数合计、日期混杂，保留异常原值并标黄批注，明细增加「计入提成」审计列。
2. **老板手机看 Excel 费劲、开会投屏不保密**：生成单文件零依赖 HTML 经营看板（微信/电脑双击直接打开），支持大区/销售员联动筛选，右上角一键**「隐藏提成（投屏用）」**瞬间把所有敏感提成打码成 `-`。
3. **提成总表不能发大群**：按人头自动拆分独立个人确认单，顶部带「仅限本人查收，请勿转发」保密横幅、年度排名、特殊单据说明与签字栏，一人一表互不泄密。
4. **装了一堆 Skill 换新窗口就「失忆」**：附带 `skill-index-template/` 技能总目录与全局记忆范本，解决开场列表藏描述、跨客户端路径断链导致的「装了不触发」痛点。

## 仓库结构

```text
xiaoyu-ops-report-kit/
├── SKILL.md                         # ops-report-kit 核心技能规范（四阶段流水线 + 踩坑清单）
├── scripts/
│   ├── inspect_sources.py           # 阶段 0：多张源表结构与异常值自动摸底脚本
│   └── recalc_win.py                # 阶段 2：Windows LibreOffice 公式重算补丁脚本
├── skill-index-template/
│   ├── SKILL.md                     # 防 AI 失忆：技能总目录路由表模板
│   └── CLAUDE.example.md            # 配套全局工作记忆（开学/开工必读路由规则示例）
├── LICENSE                          # MIT License
└── README.md                        # 本说明文档
```

## 前置依赖与安装方式

1. **前置技能**（推荐从 Anthropic 官方仓库 [`anthropics/skills`](https://github.com/anthropics/skills) 安装）：
   - `xlsx`（Excel 公式与重算规范）
   - `frontend-design`（网页排版与去 AI 模板化设计）
2. **本地环境**（Windows / macOS / Linux 均可，本仓库 `recalc_win.py` 专门补齐了 Windows 重算支持）：
   - Python 3.11+，安装：`pip install openpyxl`
   - 本地安装 **LibreOffice**（用于无头重算全部 Excel 公式缓存）
   - 本地安装 Edge 或 Chrome（用于无头截图与手机宽度溢出检查）
3. **安装本技能包**：
   - 将仓库根目录作为 `ops-report-kit` 放入你的 AI 客户端技能目录（例如 `~/.agents/skills/ops-report-kit/` 或 `~/.zcode/skills/ops-report-kit/`；**如使用 WorkBuddy，请一并放入 `~/.codebuddy/skills/ops-report-kit/`**）。
   - 将 `skill-index-template/SKILL.md` 放入同级 `skill-index/` 目录，并把 `skill-index-template/CLAUDE.example.md` 的内容追加进你的工具全局记忆文件（如 `CLAUDE.md` / `CODEBUDDY.md`），以后每装新技能回来登记一行即可。

## 四阶段流程与实测避坑补丁

```text
阶段 0 摸底找暗雷 → 阶段 1 建全公式汇总底稿 → 阶段 2 LibreOffice 重算 + 独立期望值校验
→ 阶段 3 生成单文件交互 HTML 看板 → 阶段 4 按人拆分保密确认单
```

本套件已将实战踩过的坑直接固化进 `SKILL.md` 与脚本：
- **Windows 重算水土不服**：`scripts/recalc_win.py` 自动定位本机 `soffice.exe`、注册 LibreOffice Basic 宏模块并修补官方 `recalc.py` 的 Unix 沙箱报错。
- **重算绿灯 0 错误 ≠ 账算对了**：强制要求另写独立期望值脚本交叉核对关键总额与个人提成。
- **逐卡写死副标文案**：禁止用自动兜底逻辑生成指标副标，杜绝「提成合计」误印「含未回款订单」等口径乌龙。
- **说明文字防 `=` 开头**：禁止备注以 `=` 开头被当成错误公式（`#NAME?` / `#N/A`）。
- **本地 Excel 打开锁死保护**：重算或覆盖失败时临时文件过渡并原子替换，同时提醒先关闭桌面正打开的表格。

## 数据安全与合规声明

- 本工具设计为**本地运行工作流**，Excel 摸底、公式汇总、重算校验、单文件看板生成及保密拆单均在本地完成。
- 处理真实企业营收、成本与全员薪资提成等涉密数据时，请务必遵守企业数据保密规范，优先在本地环境运行，切勿将敏感账本上传至不可信的第三方在线服务。

## 致谢

- 官方技能规范与基础引擎源自 [anthropics/skills](https://github.com/anthropics/skills)（`xlsx` 与 `frontend-design`）。

## ⚖️ 授权条款

作者**小鱼**（抖音「小鱼AI实战笔记」｜公众号「小鱼AI成长日记」｜星球「小鱼AI技能圈」）。本仓库供个人学习自用，欢迎转发仓库链接；未经小鱼本人授权，禁止修改后再分发、删改本条款或任何形式售卖。定制·商用·合作加微信 xiaoyuai0903。按「现状」提供，产出内容的合规与后果由使用者自负。
