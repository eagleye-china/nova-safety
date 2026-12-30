# Changelog
所有版本变更记录，遵循 [Semantic Versioning](https://semver.org/) 规范。

## [Unreleased] - 2026-12-30
### ✨ Features
- **pyside-nova 组件库 Dogfooding 落地**：`pyproject.toml` 正式声明 `pyside-nova>=2.0.0`；`main.py` 调用 `init_nova(engine)` 注册 `Nova.*` QML 导入路径；`qml/main.qml` 业务 UI 100% 由 Nova 组件承载（11 类：`NovaTheme` / `NovaHeader` / `NovaRow` × `NovaCol` / `NovaCard` / `NovaCardSection` / `NovaText` / `NovaChip` / `NovaBtn` / `NovaSeparator` / `NovaBadge`），彻底移除 `QtQuick.Layouts` 与裸 `Rectangle` / `Text`。
- 自适应 1/2/3 栏（`<720` / `>=720` / `>=1200`）与 `utils/platform.py` 断点单一事实源一致；暗色/亮色主题切换、平台探测概览条、三能力面板按宽度重排；新增 `--width` / `--height` / `--theme` / `--shot` 离屏取证参数。
- 新增 `scripts/check_dogfooding.py` 量化门禁（9 项静态 + `--lib` 2 项组件库冻结面/a11y），基线 1/9 → 落地 11/11 PASS。

### 🔧 Reverse Dogfooding（pyside-nova 私有实现打磨，公开签名零漂移）
- `NovaCardSection._pad` 仅按宽度钳制，解除「高度 0 → padding 0 → implicitHeight 0」自锁；`NovaRow` 补响应式属性重排与子项几何/可见性回流监听。

## [0.1.0] - 2026-12-29
### ✨ Features
- 初始版本发布，搭建完整的企业级工程骨架。
- 完成 PyPI 和 GitHub 的发版流水线配置。
