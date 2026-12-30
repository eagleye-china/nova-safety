# src/nova_safety/scripts/check_dogfooding.py (repo: scripts/check_dogfooding.py)
"""nova-safety 对 pyside-nova 组件库的 Dogfooding 门禁（静态 + 可选组件库门禁）。

判据（全部可量化、不虚报）：
  1. pyproject.toml 正式声明 pyside-nova 依赖；
  2. main.py 调用 init_nova(engine) 注册 Nova.* QML 导入路径；
  3. qml/main.qml 导入 Nova.Services / Nova.Controls；
  4. 使用的 Nova 组件/单例种类 >= 8（NovaTheme 计入）；
  5. 裸 QtQuick.Layouts 清零（布局由 NovaRow/NovaCol 承担）；
  6. 裸 Rectangle / Text 清零（视觉由 NovaCard/NovaText 等承担）；
  7. Python 与 QML 的自适应断点单一事实源一致（720 / 1200）；
  8. 响应式栅格与卡片容器落地（NovaRow + NovaCol + NovaCard + NovaCardSection）；
  9. 主题令牌驱动（NovaTheme.* 出现次数 >= 6，避免硬编码色板）；
 10. --lib：组件库 API 冻结面 161 类型零漂移 + a11y 161/161。

退出码：0 全通过，1 存在未通过项。
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIB = ROOT.parent / "pyside-nova"
PY = ROOT / "src" / "nova_safety" / "utils" / "platform.py"
MAIN_PY = ROOT / "src" / "nova_safety" / "main.py"
MAIN_QML = ROOT / "src" / "nova_safety" / "qml" / "main.qml"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--lib", action="store_true", help="同时跑 pyside-nova 冻结面与 a11y 门禁")
    args = ap.parse_args()

    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    main_py = MAIN_PY.read_text(encoding="utf-8")
    qml = MAIN_QML.read_text(encoding="utf-8")
    plat = PY.read_text(encoding="utf-8")

    deps = pyproject.get("project", {}).get("dependencies", [])
    nova_names = sorted(set(re.findall(r"\bNova[A-Z][A-Za-z0-9]*\b", qml))
                        - {"NovaScreen"})
    bare_layout = len(re.findall(r"\b(ColumnLayout|GridLayout|RowLayout)\s*\{", qml)) + (
        1 if "QtQuick.Layouts" in qml else 0)
    bare_shapes = len(re.findall(r"\bRectangle\s*\{", qml)) + len(
        re.findall(r"(?<!Nova)\bText\s*\{", qml))
    nova_tokens = re.findall(r"NovaTheme\.[A-Za-z_]+", qml)
    compact = re.search(r"COMPACT_WIDTH\s*=\s*(\d+)", plat)
    wide = re.search(r"WIDE_WIDTH\s*=\s*(\d+)", plat)
    q_compact = re.search(r"compactWidth:\s*(\d+)", qml)
    q_wide = re.search(r"wideWidth:\s*(\d+)", qml)

    checks: list[tuple[str, bool, str]] = [
        ("pyproject 正式声明 pyside-nova 依赖",
         any(str(d).lower().startswith("pyside-nova") for d in deps),
         ", ".join(str(d) for d in deps)),
        ("main.py 调用 init_nova(engine) 注册 QML 导入路径",
         "from pyside_nova import init_nova" in main_py and "init_nova(engine)" in main_py,
         "init_nova" if "init_nova(engine)" in main_py else "缺失"),
        ("QML 导入 Nova.Services / Nova.Controls",
         "import Nova.Services" in qml and "import Nova.Controls" in qml,
         f"Services={'import Nova.Services' in qml} Controls={'import Nova.Controls' in qml}"),
        (f"Nova 组件/单例种类 >= 8（实测 {len(nova_names)}）",
         len(nova_names) >= 8, ", ".join(nova_names)),
        ("裸 QtQuick.Layouts 清零（布局由 NovaRow/NovaCol 承担）",
         bare_layout == 0,
         f"{bare_layout} 处"),
        ("裸 Rectangle / Text 清零（视觉由 Nova 组件承担）",
         bare_shapes == 0,
         f"{bare_shapes} 处"),
        ("Python / QML 自适应断点单一事实源一致（720 / 1200）",
         bool(compact and wide and q_compact and q_wide)
         and (compact.group(1), wide.group(1)) == (q_compact.group(1), q_wide.group(1)),
         f"Python={compact.group(1) if compact else '?'}/{wide.group(1) if wide else '?'} "
         f"QML={q_compact.group(1) if q_compact else '?'}/{q_wide.group(1) if q_wide else '?'}"),
        ("响应式栅格与卡片容器落地",
         all(k in qml for k in ("NovaRow", "NovaCol", "NovaCard", "NovaCardSection")),
         ", ".join(k for k in ("NovaRow", "NovaCol", "NovaCard", "NovaCardSection") if k in qml) or "缺失"),
        (f"NovaTheme 令牌驱动 >= 6 处（实测 {len(nova_tokens)}）",
         len(nova_tokens) >= 6, f"{len(nova_tokens)} 处"),
    ]

    if args.lib:
        for name, script in (("组件库 API 冻结面 161 类型零漂移", "check_api_freeze.py"),
                             ("组件库 a11y 161/161", "check_a11y.py")):
            p = LIB / "scripts" / script
            r = subprocess.run([sys.executable, str(p), "--quiet"],
                               cwd=str(LIB), capture_output=True, text=True)
            checks.append((name, r.returncode == 0,
                           (r.stdout or r.stderr).strip().splitlines()[-1:] or ["FAIL"]))

    print("nova-safety × pyside-nova Dogfooding 门禁")
    failed = 0
    for title, ok, detail in checks:
        print(f"  [{'PASS' if ok else 'FAIL'}] {title} · {detail}")
        failed += 0 if ok else 1
    print(f"结果：{len(checks) - failed}/{len(checks)} PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
