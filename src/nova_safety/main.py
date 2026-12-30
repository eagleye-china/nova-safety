# src/nova_safety/main.py
"""nova-safety 多端自适应启动器：自动识别运行平台并交给 QML 自适应布局。"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine
from pyside_nova import init_nova

try:
    from .utils.platform import detect_platform, layout_columns
except ImportError:  # 直接以脚本方式运行 main.py 时回退到绝对导入
    from nova_safety.utils.platform import detect_platform, layout_columns


def main() -> int:
    ap = argparse.ArgumentParser(description="nova-safety 多端自适应应用")
    ap.add_argument("--width", type=int, default=1024, help="窗口初始宽度（默认 1024）")
    ap.add_argument("--height", type=int, default=720, help="窗口初始高度（默认 720）")
    ap.add_argument("--theme", choices=("dark", "light"), default="dark", help="初始主题")
    ap.add_argument("--shot", default="", help="离屏取证：渲染后保存窗口 PNG 并退出")
    args = ap.parse_args()

    app = QGuiApplication(sys.argv)

    # 自动识别当前运行平台：android / ios / tablet / desktop
    platform_name = detect_platform()
    initial_columns = layout_columns(args.width)

    engine = QQmlApplicationEngine()
    # Dogfooding：注册 Nova.* QML 导入路径，业务 UI 全部由 pyside-nova 组件承载
    init_nova(engine)
    ctx = engine.rootContext()
    ctx.setContextProperty("novaPlatform", platform_name)
    ctx.setContextProperty("novaInitialColumns", initial_columns)
    ctx.setContextProperty("novaWidth", args.width)
    ctx.setContextProperty("novaHeight", args.height)
    ctx.setContextProperty("novaTheme", args.theme)

    qml_file = Path(__file__).parent / "qml" / "main.qml"
    engine.load(QUrl.fromLocalFile(str(qml_file)))
    if not engine.rootObjects():
        return -1
    win = engine.rootObjects()[0]
    # 同步注入 root 属性（QML 侧静态可解析，零 qmllint unqualified 告警）
    for key, value in (("novaPlatform", platform_name),
                       ("novaInitialColumns", initial_columns),
                       ("novaWidth", args.width),
                       ("novaHeight", args.height),
                       ("novaTheme", args.theme)):
        win.setProperty(key, value)
    if args.shot:
        app.processEvents()
        screen = app.primaryScreen()
        image = screen.grabWindow(win.winId()) if screen is not None else None
        ok = image is not None and not image.isNull() and image.save(args.shot)
        return 0 if ok else -1
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
