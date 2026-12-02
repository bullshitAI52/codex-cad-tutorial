## 示例代码（examples/）

教程第 05 节给了三个可复制提示词，这里把它们对应的 build123d 参数化脚本各写了一份，放在 `examples/` 目录下。每个脚本的关键尺寸都提到了文件顶部，改数字、运行、拿 STL，是「一句话生成」之外更可控的一条路：

| 脚本 | 对应教程章节 | 说明 |
| --- | --- | --- |
| [examples/mobius_strip.py](examples/mobius_strip.py) | 第 01 节成片拆解、第 05 节提示词「莫比乌斯环（演示原句）」 | 沿圆周放样一圈逐渐扭转的截面（整圈扭转 180°），生成莫比乌斯环，导出 `mobius_strip.stl` |
| [examples/l_bracket.py](examples/l_bracket.py) | 第 05 节提示词「带安装孔的 L 形支架（结构件）」 | 底板 + 立板拼 L 形，两面各两个安装孔，孔径与孔距都是参数，导出 `l_bracket.stl` |
| [examples/storage_box.py](examples/storage_box.py) | 第 05 节提示词「带盖的收纳盒（容器件）」 | 盒身挖内腔、盒盖带内凸沿（留间隙防盖不上），分别导出 `storage_box.stl` 与 `storage_box_lid.stl` |

运行方式（三份脚本相同）：

```bash
pip install build123d
python examples/mobius_strip.py   # 或 l_bracket.py / storage_box.py
```

生成的 STL 就在脚本同目录，可直接送 OrcaSlicer 切片打印（见教程第 03、04 节）。
