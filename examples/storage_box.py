# -*- coding: utf-8 -*-
"""
带盖收纳盒（storage box with lid）—— build123d 参数化示例

对应教程章节：
  - 第 05 节《可复制的提示词 · 带盖的收纳盒（容器件）》

思路：盒身 = 实心长方体挖掉内腔（顶部开口、四壁与盒底同厚）；
盒盖 = 一块盖板加一圈内凸沿，凸沿外形比盒内腔略小（留间隙），
盖上时凸沿卡进盒口。盒身与盒盖分别导出两个 STL。

运行方式：
    pip install build123d
    python storage_box.py
运行后在同目录生成 storage_box.stl（盒身）与 storage_box_lid.stl（盒盖）。
"""

from build123d import (
    Box,
    BuildPart,
    Location,
    Locations,
    Mode,
    export_stl,
)

# ── 可调参数（单位：mm）────────────────────────────────────────────
BOX_LENGTH_MM = 100.0      # 盒身外长
BOX_WIDTH_MM = 70.0        # 盒身外宽
BOX_HEIGHT_MM = 40.0       # 盒身外高
WALL_THICKNESS_MM = 2.4    # 壁厚（盒底同厚）
LID_HEIGHT_MM = 3.0        # 盖板厚度
LID_LIP_HEIGHT_MM = 6.0    # 盖子内凸沿高度
LID_CLEARANCE_MM = 0.4     # 凸沿与盒内腔的单边间隙（太紧盖不上）

# ── 盒身：实心盒挖内腔 ─────────────────────────────────────────────
with BuildPart() as box:
    with Locations(Location((0, 0, BOX_HEIGHT_MM / 2))):
        Box(BOX_LENGTH_MM, BOX_WIDTH_MM, BOX_HEIGHT_MM)
    # 内腔：从盒底内表面挖到盒口（顶部开口）
    cavity_height = BOX_HEIGHT_MM - WALL_THICKNESS_MM
    with Locations(Location((0, 0, WALL_THICKNESS_MM + cavity_height / 2))):
        Box(
            BOX_LENGTH_MM - 2 * WALL_THICKNESS_MM,
            BOX_WIDTH_MM - 2 * WALL_THICKNESS_MM,
            cavity_height,
            mode=Mode.SUBTRACT,
        )

# ── 盒盖：盖板 + 内凸沿 ────────────────────────────────────────────
with BuildPart() as lid:
    # 盖板（与盒身外形同长宽）
    with Locations(Location((0, 0, LID_HEIGHT_MM / 2))):
        Box(BOX_LENGTH_MM, BOX_WIDTH_MM, LID_HEIGHT_MM)
    # 内凸沿：向下伸入盒口，外形 = 内腔尺寸 − 间隙
    lip_length = BOX_LENGTH_MM - 2 * WALL_THICKNESS_MM - 2 * LID_CLEARANCE_MM
    lip_width = BOX_WIDTH_MM - 2 * WALL_THICKNESS_MM - 2 * LID_CLEARANCE_MM
    with Locations(Location((0, 0, -LID_LIP_HEIGHT_MM / 2))):
        Box(lip_length, lip_width, LID_LIP_HEIGHT_MM)

# ── 导出 ───────────────────────────────────────────────────────────
export_stl(box.part, "storage_box.stl")
export_stl(lid.part, "storage_box_lid.stl")
print("已导出 storage_box.stl 与 storage_box_lid.stl")
