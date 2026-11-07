# Codex＋text-to-cad 实操教程

> 一句话，让 Codex 把零件打印出来。
>
> 这套流程来自开发者 earthtojake 的开源项目 [text-to-cad](https://github.com/earthtojake/text-to-cad)：给 Codex 装上 CAD 插件后，你只需要用一句话描述想要的零件，Codex 会自己写出参数化建模代码、在查看器里预览、切片，最后发到 3D 打印机上打出来。模型是真正的 CAD 实体，不是凑合的网格图。
>
> - 作者：[@earthtojake](https://github.com/earthtojake)
> - GitHub：25,771 stars · 许可证 MIT · 最近更新 2026-11-07
> - 引擎：build123d ＋ Open CASCADE
> - 仓库：https://github.com/earthtojake/text-to-cad
> - 官网：https://www.texttocad.dev
> - 演示：[莫比乌斯环演示（Instagram，2026-05-24）](https://www.instagram.com/reel/DYunT1oBivK/)

## 六步流程

1. **一句话需求**：在 Codex 里打一句话——要什么零件、关键尺寸、打在哪台打印机上。需求越具体（尺寸、壁厚、孔径），一次成型率越高。
2. **生成建模代码**：Codex 写出 build123d 参数化建模脚本并在本机运行。
3. **查看器预览**：模型在 CAD 查看器里实时渲染，能转着看、量尺寸。
4. **检查＋切片**：制造检查（DfAM）过关后，用 OrcaSlicer 切片出 G-code。
5. **发送打印**：任务发到 3D 打印机。
6. **拿到成品**：取下成品、去掉支撑。

## 01 成片拆解：莫比乌斯环是怎么打出来的

演示来源：earthtojake 的 Instagram，2026-05-24。演示里只有一台 MacBook 和一台拓竹 Bambu Lab A1 mini。作者在手机上给 Codex 发了一句话，剩下的事——建模、预览、切片、开打——全是自动完成的，中间没有打开任何传统 CAD 软件。

提示词原文（就这一句）：

```
Generate a thick Möbius strip, 8cm wide, and print on my bambu a1 mini. Make sure the STL is high res.
```

- **第 0 分钟，一句话发出**：要求三件事——生成一个加厚的莫比乌斯环、宽 8cm、发到 A1 mini 上打印，STL 要高精度。
- **建模中，Codex 写出 build123d 代码**：cad skill 接手，把「莫比乌斯环」翻译成参数化 Python 脚本并在本机运行，生成实体模型和 STL 文件。
- **预览，CAD 查看器里出现蓝色的环**：模型实时渲染出来，能转着看——扭转一圈的带状结构对不对，一眼就知道，不用等打印完才发现错了。
- **自动开打，打印自动开始**：切片完成后任务直接发到 A1 mini，打印机自己动起来。屏幕字幕特意标注：这一切仍然只是那一句提示词。
- **约 2 小时后，成品到手**：收到打印完成通知，把白色的环从平台上取下、撕掉支撑，拿在手里转着看——一条连续的单面带，严丝合缝。

这条演示想说明的不是「AI 会建模」，而是链路完整：一句话进去，实物出来。后面的机器人手臂演示更夸张——7 自由度机械臂的 URDF、运动学和 STEP 装配体同样在 Codex 里一句话生成。

## 02 分工：谁干什么

四方各管一段，别越位。

- **你（需求方）**：只做两件事——把零件说清楚（形状、尺寸、用途、打在哪台机器上），以及在预览和开打前点头确认。不用学 CAD，不用碰代码。
- **Codex（建模工）**：理解你的话，写 build123d 建模脚本并运行，生成 STEP / STL / 3MF / GLB；你说「孔改大 2mm」，它改参数重跑，模型立刻更新。
- **text-to-cad 插件（工具箱）**：给 Codex 配齐干活的家什——cad skill（建模规范）、print3d skill（制造检查＋切片＋发打印机）、MCP 服务器（在本机跑建模引擎 cadgen）、CAD 查看器（侧边栏实时预览和量尺寸）。
- **3D 打印机（执行端）**：收到切片好的 G-code 后照单打印。拓竹机器走 Bambu Connect / Bambu Studio 对接，其他品牌打印机走 OrcaSlicer 切片后自行发送。

关键点：整条链在本机离线跑——Codex 写脚本、插件在本机生成几何、查看器在本机渲染，不依赖任何云端建模服务。这也是它和「网页版文字转 3D」服务的根本区别：模型源文件（Python 脚本）一直在你手里。

## 03 部署：在 MacBook 上装好三件套

一条命令装插件，其余按需补。text-to-cad 提供官方一键安装脚本：自动识别你装了哪些 agent 应用（Codex、Claude Code、Cursor、Gemini、Grok 都支持），把插件装进去，并注册一个 `cad` 命令。装之前先确认 Codex 桌面版已经装好并登录了你自己的账号。

### 第一步：装 text-to-cad 插件

macOS / Linux：

```bash
curl -fsSL https://texttocad.dev/install.sh | sh
```

Windows（PowerShell）：

```powershell
irm https://www.texttocad.dev/install.ps1 | iex
```

脚本跑完后重启 Codex，侧边栏会出现 CAD 入口，每个对话旁边多一个 CAD 标签页——插件装好了。第一次真正生成模型时，本机会下载建模运行时（约 800MB 的 Python 环境），耐心等它下完，只下这一次。

只想装给 Codex、或者想走插件市场手动装，也可以用这两条：

```bash
# 在 Codex 里从插件市场安装（可选方式）
codex plugin marketplace add earthtojake/text-to-cad --ref latest
codex plugin add text-to-cad@earthtojake
```

### 第二步：装切片软件 OrcaSlicer

切片（把模型切成打印机一层层走的路径）由 OrcaSlicer 完成，用你自己的打印机预设：

```bash
brew install --cask orcaslicer
```

装好后打开一次，在里面选好你的打印机型号和耗材，让预设就位，后面 Codex 切片时直接调用。

### 第三步：拓竹打印机对接（用 Bambu 的机器才需要）

装好 Bambu Studio 或 Bambu Connect，登录你的拓竹账号，并确认打印机和 MacBook 在同一个局域网。print3d skill 就是通过这条通道把打印任务发到机器上的——演示里 A1 mini 能「自动开打」靠的就是它。不是拓竹的打印机也没关系：跳过这一步，切片后把文件用你原来的方式发给打印机即可。

**验证装没装好**：在 Codex 里直接说「用 text-to-cad 做一块 60×25×6mm、中间带 8mm 通孔的安装板」，能生成模型并在 CAD 标签页里看到预览，就是通了。先验一个小件，再上正经零件。

## 04 五步实操：从一句话到成品

第一次照着走一遍，后面就是肌肉记忆。

1. **装插件，确认 CAD 标签页出现**：按第 03 节装完并重启 Codex。新建一个对话，确认侧边栏有 CAD 入口。没有的话先重跑一次安装脚本，别急着往下走。
2. **一句话要零件，把尺寸说全**：在对话里描述零件——形状＋关键尺寸（带单位）＋特征（孔、倒角、壁厚）＋用途。比如「L 形支架，底边 80mm、立边 60mm、厚 4mm，两边各两个 5mm 安装孔」。说得越具体，返工越少；拿不准的尺寸可以先让 Codex 按常理定，你在下一步再改。
3. **看预览、量尺寸、改参数**：模型出现在 CAD 标签页里，转着检查形状对不对，用查看器的量测确认关键尺寸和孔位。要改就直接说人话——「整体加宽 10mm」「孔距改成 40」——Codex 改脚本里的数字重跑，预览立刻刷新。这一步多花两分钟，能省下一次打废的耗材。
4. **跑制造检查，确认能打**：让 Codex 用 print3d skill 做打印可行性检查（DfAM）：壁厚够不够、悬空角度要不要支撑、尺寸放不放得进打印平台。检查不过就按提示改模型，别硬打。顺带确认导出格式：要打用 STL / 3MF，要留档或拿去别的 CAD 软件继续改用 STEP。
5. **切片＋打印，取成品**：检查通过后切片（OrcaSlicer 按你的预设出 G-code），确认打印机空闲、耗材够，再确认发送打印。打完取下成品、去掉支撑，拿实物和需求对一遍：孔位、配合、强度。哪里不对，回到第 3 步改参数重打——模型是代码，改一版的成本只有几分钟。

## 05 可复制的提示词

三个例子覆盖最常见的三种活：演示原句、结构件、容器件。复制后把尺寸换成你自己的即可。

### 莫比乌斯环（演示原句）

earthtojake 本人用的就是这句：

```
Generate a thick Möbius strip, 8cm wide, and print on my bambu a1 mini. Make sure the STL is high res.
```

一句话里交代了四件事：形状（加厚莫比乌斯环）、尺寸（宽 8cm）、目标打印机（Bambu A1 mini）、精度要求（STL 高分辨率）。第一次跑通全链路，用它最稳。

### 带安装孔的 L 形支架（结构件）

最常见的功能零件：

```
用 text-to-cad 做一个参数化 L 形支架：底边长 80mm、宽 40mm，立边高 60mm，板厚 4mm，折弯处带加强筋。底边和立边各打两个直径 5mm 的安装孔，孔距 30mm，孔边倒角。导出 STEP 和 STL，先在 CAD 查看器里打开预览，并量一下孔距对不对，先不要打印。
```

要点是把孔径、孔距、板厚都写死，并明确说「先不要打印」——先看预览量尺寸，确认了再单独下打印指令。

### 带盖的收纳盒（容器件）

练配合公差的好例子：

```
用 text-to-cad 做一个带盖的收纳盒：外尺寸 100×70×40mm，壁厚 2mm，盒口和盖子做卡扣配合，盖与盒之间留 0.3mm 间隙。盒体和盖子分成两个零件，分别导出 STL，并跑一遍打印检查，告诉我壁厚和悬空有没有问题。
```

带配合的零件一定要写间隙（0.3mm 是 FDM 打印的常用值），并要求「跑一遍打印检查」——盒盖类零件最容易栽在悬空和壁厚上。

### 写提示词的通用公式

- **形状＋尺寸＋单位**：统一用 mm，别混着英寸说。
- **特征逐个点名**：孔（直径、位置）、倒角、圆角、壁厚、加强筋，一个都别靠猜。
- **说明用途**：「要承重」「要和 XX 配合」会让 Codex 自动留出合理的余量。
- **指定出口**：要预览、要哪种格式、打不打印，一句话里说清，省得它自作主张。

## 06 避坑：动手前先知道这五件事

每一条都是别人打废过耗材换来的。

1. **打印前必须先跑制造检查。** 壁厚太薄、悬空太大、尺寸超平台——这些问题在屏幕上 10 秒能查出来，打到一半发现就只能扔。让 print3d skill 先过一遍 DfAM 检查再切片。
2. **print3d skill 不会自己开始打印。** 演示里看着像「自动开打」，实际流程里发送打印需要你确认。确认前检查三件事：平台是空的、耗材够打完、打印机型号选对了。
3. **模型是 Python 代码，改尺寸就是改数字。** 别想着「在预览里拖一拖」。要改就告诉 Codex 改哪个参数，或者自己打开脚本改变量重跑——这也是它比传统 CAD 快的地方：改一版只要几分钟。
4. **参数化模型不是网格，尺寸才准。** text-to-cad 生成的是 build123d 实体模型，孔径、孔距都是精确值，不是 AI 生图那种「看着像」的近似网格。反过来也注意：导出的 STEP 不保留脚本里的变量和建模历史，要改设计得回到 Python 源文件。
5. **默认会发匿名使用统计，可以关。** 插件自带匿名分析（可通过它的 analytics 开关关闭）。介意的话装完先关掉，再开始正经建模。

## 07 现成的 codex-cad：不用从零写

别人已经做好了，装上 skill 就能用。除了 text-to-cad，GitHub 上还有几个直接以 codex-cad 命名的现成项目——都是别人做好、可以直接装来用的 Codex CAD skill，不用自己从零写。三个项目同名但路线完全不同：一个走 CadQuery＋FreeCAD 的参数化建模，一个在 Windows 上直接控制桌面版 AutoCAD，还有一个是 CAD＋电子实验的学习资料库。按你的环境挑一个装即可。

### 项目一 · 参数化建模路线

**[alexanderkoller/codex-cad](https://github.com/alexanderkoller/codex-cad)**

Codex 原生 CAD skill：用 CadQuery 写参数化模型、FreeCAD 做精确几何检查，打印前在拓竹 Bambu P2S 上本地校验，成品可导出 STEP 拿去 Fusion 里继续改。用法是把 skill 装到 Codex 的 skills 目录，然后在 Codex 里用 `$cad` 直接点名调用：

```bash
# 1. skill 安装位置
~/.codex/skills/cad

# 2. 在 Codex 里调用（一句话要零件）
$cad design a printable bracket…
```

项目自带脚手架脚本 `init_cad_project.py`：跑一次就生成项目骨架和 conda 环境，之后模型代码写成 `cad_model` 并通过 `.build` 构建出几何——改参数重跑就出新模型，和 text-to-cad 的「模型即代码」是同一套思路。

### 项目二 · 控制桌面 AutoCAD 路线（Windows）

**[Dennis-pan-x/codex-cad](https://github.com/Dennis-pan-x/codex-cad)**（codex-cad-windows）

让 Codex 通过 Windows 的 COM / ActiveX 接口精确控制整套桌面版 AutoCAD，支持 AutoCAD 2022–2026，主攻 AutoCAD 2025。和参数化脚本路线不同，它是直接操作你电脑上装好的 AutoCAD 本体——已有的 DWG 图纸、图层习惯都能沿用。

用法是把仓库里的 skill 文件夹复制到 Codex 的 skills 目录：

```bash
# 把仓库的 skills/autocad-com 复制到：
$HOME\.codex\skills\autocad-com
```

复制完重启 Codex 即可生效，前提是这台 Windows 电脑上已装好 AutoCAD（2025 最佳）。

### 项目三 · 学习资料路线

**[finnandreh/codex-cad-electronics-lab](https://github.com/finnandreh/codex-cad-electronics-lab)**

Codex CAD 与电子实验库：公开可查的 CAD 建模＋电子实验记录，包含制造导出与验证过程。它更偏学习资料性质——想看别人是怎么用 Codex 一步步做出带电子部分的实体项目、每一步怎么验证的，翻这个仓库的记录比看文档直观。

**一句话选型**：Mac 上从零做 3D 打印零件用 alexanderkoller/codex-cad 或本页的 text-to-cad；Windows 上已有 AutoCAD 授权、想让 Codex 直接开图，用 Dennis-pan-x/codex-cad；先观摩学习、找完整案例，看 codex-cad-electronics-lab。

## 08 类似项目与 skill 关联

同一条赛道上的其他玩法。text-to-cad 本身就是一组 skill 的合集；社区里还有几个同思路的项目，有的专攻 Codex 原生流程，有的换了建模引擎或宿主软件。想换口味、或者现有工具链不一样（比如已经在用 FreeCAD、OpenSCAD、SketchUp），可以从这里挑。

### text-to-cad 自带的核心 skill（装完插件即有）

- **cad skill**（[earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad)，源文件在仓库 `skills/cad/SKILL.md`）：建模主力——把文字或图片需求写成 build123d 脚本，导出 STEP / STL / 3MF / GLB，还能生成带尺寸标注的工程图 PDF。
- **print3d skill**（[earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad)，源文件在仓库 `skills/print3d/SKILL.md`）：制造端——打印可行性检查（DfAM）、用 OrcaSlicer 切片出 G-code、经 Bambu Connect / Bambu Studio 发到拓竹打印机。
- **其余配套 skill**：插件一共带 12 个 skill——还有 step.parts（查现成商用零件：螺丝、轴承、电机）、DXF、URDF / SRDF / SDF（机器人描述文件）、SendCutSend（激光切割下单检查）、DFM（面向机加工和注塑的制造检查）等，按任务自动加载。

### 同类项目（换引擎 / 换宿主）

- **[alexanderkoller/codex-cad](https://github.com/alexanderkoller/codex-cad)**：专为 Codex 写的原生 CAD skill，走 CadQuery 建模、FreeCAD 校验，打印前用 Bambu Studio 在 P2S 上验证。安装与用法已在第 07 节「现成的 codex-cad」展开。
- **[flowful-ai/cad-skill](https://github.com/flowful-ai/cad-skill)**（★ 581）：给 Claude Code 用的 CAD skill，同样是 CadQuery 路线，把一句话变成参数模型、检查可打印性再导出切片文件。
- **[iancanderson/openscad-agent](https://github.com/iancanderson/openscad-agent)**：OpenSCAD 路线的 agent——模型用 OpenSCAD 脚本描述。喜欢 OpenSCAD 那套写法、或者已有 OpenSCAD 模型库的人更顺手。
- **[SOMA](https://somacad.app)**：开源 AI CAD 应用，底层 CadQuery，和 Codex 配合使用。想要一个独立应用界面而不是纯插件形态的，可以看它。
- **SolidCraft ＋ Codex 支架教程（YouTube）**：另一种思路——不换掉传统 CAD，而是让 Codex 直接操控 SolidCraft 软件建模，演示做了一个 L 形支架。已经在用 SolidCraft 的人可以照这个路子接 Codex。
- **Codex ＋ SketchUp MCP（Vagon 博客）**：通过 MCP 让 Codex 操作 SketchUp，偏建筑和室内场景建模。做空间类模型而不是机械零件时，这条线更对口。
- **Codex ＋ AutoCAD MCP（CAD Super MCP）**：通过 CAD Super MCP 把 Codex 接到 AutoCAD 2026，用对话驱动 AutoCAD 画图和建模。手里有 AutoCAD 授权、想在原有工作流里加 AI 的走这条。

**怎么选**：从零开始、目标是 3D 打印，就用本页的 text-to-cad；只认 Codex 原生体验可看 codex-cad；已经在用 SketchUp / AutoCAD 的，走 MCP 对接那两条，不用推倒重来。

---

## 内容来源（2026-11-08 整理）

- 主教程：earthtojake 的 text-to-cad 仓库（https://github.com/earthtojake/text-to-cad，25,771 stars，MIT，2026-11-07 更新）与官网（https://www.texttocad.dev）；莫比乌斯环演示为作者 2026-05-24 的 Instagram 视频（https://www.instagram.com/reel/DYunT1oBivK/）。
- 补充参考：DevPik 的 text-to-cad 介绍（https://www.devpik.com/open-source/text-to-cad）、安装与用法整理（https://www.ahhhhfs.com/en/98381/）、solosoft 的代码审计（https://www.solosoft.dev/post/text-to-cad-agent-cad-audit/）。

插件和工具本身免费开源；Codex 的用量走你自己的 OpenAI 账号额度。打印机、耗材不在此列。
