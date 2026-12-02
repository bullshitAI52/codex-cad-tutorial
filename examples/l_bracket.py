# -*- coding: utf-8 -*-
"""
带安装孔的 L 形支架（L bracket）—— build123d 参数化示例

对应教程章节：
  - 第 05 节《可复制的提示词 · 带安装孔的 L 形支架（结构件）》

思路：底板与立板两块板拼成 L 形（共用一条边、厚度一致），
再在底板和立板上各打两个安装孔。所有关键尺寸都是顶部参数，
改数字即可换规格，是结构件最常见的参数化写法。

运行方式：
    pip install build123d
    python l_bracket.py
运行后在同目录生成 l_bracket.stl，可直接送切片软件打印。
"""

from build123d import (
    Box,
    BuildPart,
    Cylinder,
    Location,
    Locations,
    Mode,
    export_stl,
)

# ── 可调参数（单位：mm）────────────────────────────────────────────
LEG_LENGTH_MM = 60.0       # 底板长度
LEG_HEIGHT_MM = 50.0       # 立板高度
BRACKET_WIDTH_MM = 40.0    # 支架宽度（底板与立板同宽）
PLATE_THICKNESS_MM = 4.0   # 板厚
HOLE_DIAMETER_MM = 5.0     # 安装孔直径（M5 螺丝）
HOLE_EDGE_X_MM = 10.0      # 孔中心距板端的距离
HOLE_EDGE_Y_MM = 10.0      # 孔中心距板侧边的距离

# ── 建模（坐标约定：底板贴着 XY 平面，立板在 X 负方向一端竖起）────
with BuildPart() as bracket:
    # 底板：中心在原点，Z 从 0 到板厚
    with Locations(Location((0, 0, PLATE_THICKNESS_MM / 2))):
        Box(LEG_LENGTH_MM, BRACKET_WIDTH_MM, PLATE_THICKNESS_MM)
    # 立板：贴着底板左端，Z 从 0 到立板高度
    with Locations(
        Location(
            (
                -LEG_LENGTH_MM / 2 + PLATE_THICKNESS_MM / 2,
                0,
                LEG_HEIGHT_MM / 2,
            )
        )
    ):
        Box(PLATE_THICKNESS_MM, BRACKET_WIDTH_MM, LEG_HEIGHT_MM)

    # 底板安装孔 ×2（沿 Z 方向打穿）
    base_hole_x = LEG_LENGTH_MM / 2 - HOLE_EDGE_X_MM
    for y in (
        -BRACKET_WIDTH_MM / 2 + HOLE_EDGE_Y_MM,
        BRACKET_WIDTH_MM / 2 - HOLE_EDGE_Y_MM,
    ):
        with Locations(Location((base_hole_x, y, PLATE_THICKNESS_MM / 2))):
            Cylinder(
                radius=HOLE_DIAMETER_MM / 2,
                height=PLATE_THICKNESS_MM * 3,
                mode=Mode.SUBTRACT,
            )
    # 立板安装孔 ×2（沿 X 方向打穿，圆柱绕 Y 轴转 90°）
    upright_hole_z = LEG_HEIGHT_MM - HOLE_EDGE_X_MM
    upright_x = -LEG_LENGTH_MM / 2 + PLATE_THICKNESS_MM / 2
    for y in (
        -BRACKET_WIDTH_MM / 2 + HOLE_EDGE_Y_MM,
        BRACKET_WIDTH_MM / 2 - HOLE_EDGE_Y_MM,
    ):
        with Locations(Location((upright_x, y, upright_hole_z), (0, 90, 0))):
            Cylinder(
                radius=HOLE_DIAMETER_MM / 2,
                height=PLATE_THICKNESS_MM * 3,
                mode=Mode.SUBTRACT,
            )

# ── 导出 ───────────────────────────────────────────────────────────
export_stl(bracket.part, "l_bracket.stl")
print("已导出 l_bracket.stl")
