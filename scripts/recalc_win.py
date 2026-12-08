# -*- coding: utf-8 -*-
r"""
ops-report-kit/scripts/recalc_win.py —— Windows 下的 LibreOffice 公式重算垫片
复用 anthropics xlsx skill 的 recalc.py 全部校验/回写/报告逻辑，仅修补其
Unix 沙箱依赖（AF_UNIX 引导、裸 "soffice" 命令名），并注册 Basic 宏模块。

用法（目标文件经环境变量传入，不接收命令行路径）:
  RECALC_TARGET="D:\路径\输出.xlsx" python -I recalc_win.py
可选: RECALC_SOFFICE_DIR 指定 LibreOffice 目录；RECALC_XLSX_SCRIPTS 指定 xlsx
skill 的 scripts 目录。退出码 0 = 重算成功且 0 公式错误。

前置: 已安装 anthropics xlsx skill（~/.zcode/skills/xlsx 或 ~/.agents/skills/xlsx）
      且本机装有 LibreOffice。
"""
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

# ---- 定位 LibreOffice ----
SOFFICE_CANDIDATES = [
    os.environ.get("RECALC_SOFFICE_DIR"),
    r"C:\Program Files\LibreOffice\program",
    r"C:\Program Files (x86)\LibreOffice\program",
]
SOFFICE_DIR = next((d for d in SOFFICE_CANDIDATES if d and Path(d, "soffice.exe").exists()), None)
if SOFFICE_DIR is None:
    print(json.dumps({"error": "未找到 LibreOffice (soffice.exe)；可用 RECALC_SOFFICE_DIR 指定目录"}))
    raise SystemExit(1)
if SOFFICE_DIR not in os.environ.get("PATH", ""):
    os.environ["PATH"] = os.environ["PATH"] + os.pathsep + SOFFICE_DIR

# ---- 定位 xlsx skill 的 scripts 目录 ----
XLSX_SCRIPT_CANDIDATES = [
    os.environ.get("RECALC_XLSX_SCRIPTS"),
    Path.home() / ".zcode" / "skills" / "xlsx" / "scripts",
    Path.home() / ".agents" / "skills" / "xlsx" / "scripts",
]
SKILL_SCRIPTS = next((d for d in XLSX_SCRIPT_CANDIDATES
                      if d and Path(d, "recalc.py").exists()), None)
if SKILL_SCRIPTS is None:
    print(json.dumps({"error": "未找到 xlsx skill 的 recalc.py；请先安装 anthropics xlsx skill，"
                               "或用 RECALC_XLSX_SCRIPTS 指定其 scripts 目录"}))
    raise SystemExit(1)

sys.path.insert(0, str(SKILL_SCRIPTS))

import office.soffice as _so  # noqa: E402

_so.get_soffice_env = lambda: None   # 子进程继承当前环境（Windows 无 AF_UNIX 沙箱引导）

import recalc  # noqa: E402  (在补丁之后导入)

recalc.get_soffice_env = lambda: None  # recalc 模块内同名字段一并补丁

MACRO_ENTRY = ' <library:element library:name="Module1"/>\n'


def _write_macro_module(macro_dir: Path):
    """写入 Basic 宏模块并确保 script.xlb 注册之（否则 LibreOffice 不执行宏）。"""
    (macro_dir / "Module1.xba").write_text(recalc.RECALCULATE_MACRO, encoding="utf-8")
    xlb = macro_dir / "script.xlb"
    if xlb.exists():
        text = xlb.read_text(encoding="utf-8")
        if "Module1" not in text:
            text = text.replace("</library:library>", MACRO_ENTRY + "</library:library>")
            xlb.write_text(text, encoding="utf-8")
    else:
        xlb.write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<!DOCTYPE library:library PUBLIC "-//OpenOffice.org//DTD OfficeDocument 1.0//EN" "library.dtd">\n'
            '<library:library xmlns:library="http://openoffice.org/2000/library" library:name="Standard"'
            ' library:readonly="false" library:passwordprotected="false">\n'
            + MACRO_ENTRY + "</library:library>\n", encoding="utf-8")


def setup_profile(profile_dir: Path, timeout=30):
    """初始化 LibreOffice 配置目录并写入宏模块（等价原 setup_libreoffice_macro + xlb 注册）。"""
    url = profile_dir.as_uri()
    _so.run_soffice(["--headless", "--terminate_after_init", f"-env:UserInstallation={url}"],
                    capture_output=True, timeout=timeout)
    macro_dir = profile_dir / "user" / "basic" / "Standard"
    if not macro_dir.exists():
        return None, "LibreOffice did not create a usable profile"
    _write_macro_module(macro_dir)
    return url, None


recalc.setup_libreoffice_macro = setup_profile


if __name__ == "__main__":
    raw = os.environ.get("RECALC_TARGET")
    if not raw:
        print(json.dumps({"error": "用法: RECALC_TARGET=<文件.xlsx> python -I recalc_win.py"}))
        sys.exit(2)

    # 路径安全策略：显式拒绝 ..，规范化后必须位于当前目录或用户目录之内
    if ".." in raw:
        print(json.dumps({"error": "路径不允许包含 .."}))
        sys.exit(2)
    ALLOWED_ROOTS = (Path.cwd().resolve(), Path.home().resolve())
    target = Path(raw).resolve()
    if not any(target.is_relative_to(root) for root in ALLOWED_ROOTS):
        print(json.dumps({"error": "目标文件必须位于当前目录或用户目录之内"}))
        sys.exit(2)
    if not target.is_file():
        print(json.dumps({"error": f"目标文件不存在: {target}"}))
        sys.exit(1)

    timeout = int(os.environ.get("RECALC_TIMEOUT") or 120)
    with tempfile.TemporaryDirectory(prefix="recalc-lo-", ignore_cleanup_errors=True) as work:
        copy_path = os.path.join(work, "copy", target.name)
        profile_dir = Path(work) / "profile"
        os.mkdir(os.path.dirname(copy_path))
        shutil.copyfile(target, copy_path)
        profile_dir.mkdir()
        result = recalc._recalc_with_profile(str(target), str(target), copy_path, timeout, profile_dir)

    print(json.dumps(result, ensure_ascii=False, indent=2))
    ok = result.get("status") == "success" and not result.get("total_errors")
    sys.exit(0 if ok else 1)
