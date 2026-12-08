# 全局工作记忆（每次新会话自动生效，放入你的工具对应记忆文件中如 CLAUDE.md / CODEBUDDY.md）

## 技能路由（动手前先扫一遍；技能列表往往只显示名字不显示描述，别靠名字猜，更别闷头手搓）
- 散乱 Excel 多张 → 汇总底稿 + 经营看板 + 按人拆分单据 → **ops-report-kit**（四阶段流水线，勿手搓）
- 单个 Excel/CSV 读写改 → **xlsx**；网页/UI/看板要好看不像模板 → **frontend-design**
- 造新 skill → **skill-creator**；**完整技能目录与维护约定 → 先读 skill-index**
- 装了新 skill 必须到 `skill-index` 登记，否则下次还是找不到

## 环境备忘（Windows）
- LibreOffice 默认路径：`C:\Program Files\LibreOffice`；xlsx 重算用：
  `RECALC_TARGET="./输出.xlsx" python -I <skill>/scripts/recalc_win.py`（ops-report-kit 已自带补丁）
- Git Bash 循环里给环境变量传含 `$var` 的路径时用正斜杠（`"./dir/$f"`），避免反斜杠把变量名吃掉
- 重算绿灯（0 错误）≠ 数字正确：必须另写独立期望值校验脚本交叉核对
- 交付网页看板前逐卡核对副标口径（禁自动补字逻辑），并在真实手机宽度下检查无裁切溢出
