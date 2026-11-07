# codex-cad-tutorial

Codex＋CAD 实操教程：用一句话让 Codex 生成参数化 CAD 模型，并直接 3D 打印出来。

## 里面有什么

- **[Codex-text-to-cad实操教程.md](Codex-text-to-cad实操教程.md)** —— 主教程。以 earthtojake 的开源项目 [text-to-cad](https://github.com/earthtojake/text-to-cad)（25,771 stars，MIT）为来源：一句话需求 → Codex 写 build123d 代码 → CAD 查看器预览 → 制造检查＋切片 → 发到 Bambu A1 mini 打印。含 MacBook 部署三件套、五步实操、三个可复制提示词、五条避坑。
- **现成的 codex-cad** —— 教程第 07 节：三个同名但路线不同的现成项目，装上 skill 就能用——[alexanderkoller/codex-cad](https://github.com/alexanderkoller/codex-cad)（CadQuery＋FreeCAD 参数化建模）、[Dennis-pan-x/codex-cad](https://github.com/Dennis-pan-x/codex-cad)（Windows 上控制桌面版 AutoCAD 2022–2026）、[finnandreh/codex-cad-electronics-lab](https://github.com/finnandreh/codex-cad-electronics-lab)（CAD＋电子实验记录库）。
- **类似项目与 skill 关联** —— 教程第 08 节：text-to-cad 自带的 cad / print3d skill（共 12 个），以及同类项目 flowful-ai/cad-skill、iancanderson/openscad-agent、SOMA、SolidCraft＋Codex、Codex＋SketchUp MCP、Codex＋AutoCAD MCP。

## 快速开始

```bash
# macOS / Linux：一键装 text-to-cad 插件
curl -fsSL https://texttocad.dev/install.sh | sh

# 切片软件
brew install --cask orcaslicer
```

装完重启 Codex，在对话里说一句话就能开始，例如：

```
Generate a thick Möbius strip, 8cm wide, and print on my bambu a1 mini. Make sure the STL is high res.
```

详细步骤、提示词和避坑见主教程。

## 来源

- 主教程：[earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad) 与官网 https://www.texttocad.dev；莫比乌斯环演示为作者 2026-05-24 的 Instagram 视频。
- 整理时间：2026-11-08。插件和工具本身免费开源；Codex 的用量走你自己的 OpenAI 账号额度。
