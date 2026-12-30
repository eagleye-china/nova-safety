# nova-safety 🌟

> **An adaptive cross-device application framework built with PySide6 and QML, automatically detecting desktop, mobile, and tablet.**

**English** | [简体中文](https://github.com/eagleye-china/nova-safety/blob/main/README_zh.md)

[![PyPI version](https://img.shields.io/pypi/v/nova-safety?color=blue&label=PyPI)](https://pypi.org/project/nova-safety/)
[![Python Version](https://img.shields.io/pypi/pyversions/nova-safety)](https://pypi.org/project/nova-safety/)
[![License](https://img.shields.io/badge/license-MIT-green)](https://github.com/eagleye-china/nova-safety/blob/main/LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/eagleye-china/nova-safety?style=social)](https://github.com/eagleye-china/nova-safety)

## 🤔 Why nova-safety?

- 🚀 **Blazing Fast**: Built with pure PySide6 and QML.
- 🎨 **Stunning UI**: Native dark mode, smooth animations.

## 📦 Installation

```bash
pip install nova-safety
```

## 🧩 Component Library Dogfooding

The UI is 100% composed from [pyside-nova](https://github.com/eagleye-china/pyside-nova) components: `init_nova(engine)` registers `Nova.*`, `NovaTheme` drives light/dark tokens, and `NovaRow × NovaCol` adapts to 1/2/3 columns at `<720 / >=720 / >=1200` using the same breakpoints as `utils/platform.py`.

```bash
python -m nova_safety.main --width 1024 --height 720 --theme dark
python scripts/check_dogfooding.py --lib   # 9 Dogfooding checks + library freeze/a11y gates
```

## 🚀 Quick Start

```python
from nova_safety import __version__
print(f"Version: {__version__}")
```

## 📜 License

MIT License. See [LICENSE](https://github.com/eagleye-china/nova-safety/blob/main/LICENSE).

<p align="center"><sub>If this project helps you, you can <a href="https://ifdian.net/a/eagleye168600">buy me a coffee</a> ☕ — entirely optional, no strings attached.</sub></p>
