# <img width="48" height="48" alt="icon" src="https://github.com/user-attachments/assets/ec1e4d07-566f-4667-9aa7-39734427358c" /> Catalina Classic: macOS theme for Visual Studio Code

<!-- Row 1: install & reach -->
[![Install on VS Code Marketplace](https://img.shields.io/badge/Install_on-VS_Code_Marketplace-blue)](https://marketplace.visualstudio.com/items?itemName=ArreatSystems.theme-catalina-classic)
[![Marketplace installs](https://vsmarketplacebadges.dev/installs-short/ArreatSystems.theme-catalina-classic.svg?label=installs)](https://marketplace.visualstudio.com/items?itemName=ArreatSystems.theme-catalina-classic)
![VS Code 1.70+](https://img.shields.io/badge/VS_Code-1.70%2B-informational)
[![License](https://img.shields.io/github/license/Arreat-Systems/vscode-catalina-classic)](https://github.com/Arreat-Systems/vscode-catalina-classic/blob/main/LICENSE)
[![Version](https://img.shields.io/github/package-json/v/Arreat-Systems/vscode-catalina-classic)](https://github.com/Arreat-Systems/vscode-catalina-classic/blob/main/package.json)
[![Stars](https://img.shields.io/github/stars/Arreat-Systems/vscode-catalina-classic?style=social)](https://github.com/Arreat-Systems/vscode-catalina-classic/stargazers)

A native macOS style theme for Visual Studio Code, so it looks like TextMate, Safari and other native macOS apps.

- macOS Native style theme (Light and Dark mode);
- Syntax colors based on Xcode 11, in Catalina's system colors;
- Icon theme;

## Look & Feel

**Light**

![Catalina Classic light theme](screenshots/light.png)

**Dark**

![Catalina Classic Dark theme](screenshots/dark.png)


## Installation

[Install Now](vscode:extension/ArreatSystems.theme-catalina-classic)

https://marketplace.visualstudio.com/items?itemName=ArreatSystems.theme-catalina-classic

## Usage

You can setup settings to get best effect:

```json
{
  "window.nativeTabs": false,
  "workbench.activityBar.location": "top",
  "editor.fontFamily": "Menlo, Monaco, Consolas, 'Courier New', monospace",
  "editor.fontSize": 12,
  "window.autoDetectColorScheme": true,
  "workbench.sideBar.location": "left",
  "workbench.editor.tabActionLocation": "left",
  "workbench.editor.showIcons": false,
  "workbench.preferredLightColorTheme": "Catalina Classic",
  "workbench.preferredDarkColorTheme": "Catalina Classic Dark",
  "workbench.iconTheme": "catalina-classic-icons",
  "editor.renderLineHighlight": "none",
  "editor.minimap.enabled": false,
  "editor.glyphMargin": false,
  "editor.guides.indentation": true,
  "editor.selectionHighlight": false,
  "editor.scrollbar.verticalScrollbarSize": 4,
  "editor.scrollbar.horizontalScrollbarSize": 4
}
```

## Development Guides

Reference https://code.visualstudio.com/docs/getstarted/theme-color-reference

Both themes' syntax colors, and the UI colors listed in `tools/build_syntax.py`, are generated. Edit the tables in that script, then run `python3 tools/build_syntax.py`. Edits made by hand in `theme/` to those parts are overwritten.

## Credits

Catalina Classic continues [macOS Classic](https://github.com/huacnlee/vscode-macos-classic.theme) by Jason Lee, released under the MIT license.

The original author also made macOS Classic themes for [Zed](https://github.com/huacnlee/zed-theme-macos-classic) and [Warp](https://github.com/huacnlee/warp-theme-macos-classic).

The file icons come from [Catalina-reloaded](https://github.com/kem-a/Catalina-reloaded), based on [Os-Catalina-icons](https://github.com/zayronxio/Os-Catalina-icons) by adolfo (zayronxio).

## License

Copyright (C) 2026 Arnis Kemlers. Licensed under the [GNU General Public License v3.0](LICENSE).

This project includes MIT-licensed work from macOS Classic and GPL-3.0 icons from Catalina-reloaded. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
