# -*- coding: utf-8 -*-
"""
莫比乌斯环（Möbius strip）—— build123d 参数化示例

对应教程章节：
  - 第 01 节《成片拆解：莫比乌斯环是怎么打出来的》
  - 第 05 节《可复制的提示词 · 莫比乌斯环（演示原句）》
    原句：Generate a thick Möbius strip, 8cm wide, and print on my bambu a1 mini.

思路：沿圆周布置一圈截面矩形，截面绕路径切线方向逐渐扭转，
走完一整圈正好扭转 180°，再把所有截面放样（loft）成带状实体，
天然就是只有一面的莫比乌斯环。

运行方式：
    pip install build123d
    python mobius_strip.py
运行后在同目录生成 mobius_strip.stl，可直接送切片软件打印。
"""

import math

from build123d import (
    BuildPart,
    BuildSketch,
    Plane,
    Rectangle,
    Vector,
    export_stl,
    loft,
)

# ── 可调参数（单位：mm）────────────────────────────────────────────
CENTERLINE_RADIUS_MM = 35.0  # 环中心线半径（整体外径约 = 2×(半径+带宽/2)）
STRIP_WIDTH_MM = 20.0        # 带宽
STRIP_THICKNESS_MM = 3.0     # 带厚（教程演示为 thick 版，可加大）
SEGMENTS = 36                # 圆周分段数，越大越光滑、生成越慢

# ── 建模 ───────────────────────────────────────────────────────────
with BuildPart() as mobius:
    for i in range(SEGMENTS + 1):
        theta = 2 * math.pi * i / SEGMENTS       # 当前截面所在角度
        twist = theta / 2                        # 扭转角：整圈累计 180°
        center = Vector(
            CENTERLINE_RADIUS_MM * math.cos(theta),
            CENTERLINE_RADIUS_MM * math.sin(theta),
            0,
        )
        tangent = Vector(-math.sin(theta), math.cos(theta), 0)   # 路径切线
        radial = Vector(math.cos(theta), math.sin(theta), 0)     # 径向
        # 截面宽度方向 = 径向绕切线扭转 twist 后的方向
        x_dir = radial * math.cos(twist) + Vector(0, 0, 1) * math.sin(twist)
        plane = Plane(origin=center, x_dir=x_dir, z_dir=tangent)
        with BuildSketch(plane):
            Rectangle(STRIP_WIDTH_MM, STRIP_THICKNESS_MM)
    loft(ruled=True)

# ── 导出 ───────────────────────────────────────────────────────────
export_stl(mobius.part, "mobius_strip.stl")
print("已导出 mobius_strip.stl")
