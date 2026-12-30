# nova-safety 🌟

> **基于 PySide6 与 QML 打造的多端自适应应用框架，自动识别桌面端 / 移动端 / 平板。**

[English](https://github.com/eagleye-china/nova-safety/blob/main/README.md) | **简体中文**

[![PyPI version](https://img.shields.io/pypi/v/nova-safety?color=blue&label=PyPI)](https://pypi.org/project/nova-safety/)
[![Python Version](https://img.shields.io/pypi/pyversions/nova-safety)](https://pypi.org/project/nova-safety/)
[![License](https://img.shields.io/badge/license-MIT-green)](https://github.com/eagleye-china/nova-safety/blob/main/LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/eagleye-china/nova-safety?style=social)](https://github.com/eagleye-china/nova-safety)

## 🤔 为什么选择 nova-safety？

- 🚀 **极致性能**:基于原生 PySide6 和 QML，拒绝笨重的 WebView。
- 🎨 **顶级颜值**:原生暗黑模式，丝滑动画，像素级布局。

## 📦 安装

```bash
pip install nova-safety
```

## 🧩 组件库 Dogfooding

应用界面 100% 由 [pyside-nova](https://github.com/eagleye-china/pyside-nova) 组件承载：`init_nova(engine)` 一行接入，`NovaTheme` 主题令牌驱动明暗双主题，`NovaRow × NovaCol` 12 栅格按 `<720 / >=720 / >=1200` 自适应 1/2/3 栏，与 `utils/platform.py` 共用同一断点判据。

```bash
python -m nova_safety.main --width 1024 --height 720 --theme dark
python scripts/check_dogfooding.py --lib   # 9 项 Dogfooding + 组件库冻结面/a11y 门禁
```

## 📜 开源协议

MIT License。

<p align="center"><sub>如果这个项目帮到你，欢迎 <a href="https://ifdian.net/a/eagleye168600">请我喝杯咖啡</a> ☕ —— 完全自愿，不设任何回报。</sub></p>
