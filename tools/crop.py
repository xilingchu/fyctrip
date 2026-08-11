# -*- coding: utf-8 -*-
"""第一步：裁掉手机截图顶部的状态栏（时间/信号/电量/通知图标）。

这批截图都是同一台机器拍的，1080x2400，状态栏高度固定 STATUS_H，
按行扫描确认过内容起始位置，不用逐张调。裁完是 1080x2290 ——
下一步 mask.py 的打码坐标就是按这个尺寸写死的。

用法：
    python tools/crop.py [源目录] [输出目录]

默认输出到 <源目录>/裁剪/。
"""
import os
import sys

from PIL import Image

SRC_DEFAULT = os.path.expanduser("~/projects/fuckxiecheng/screenshot-cellphone")

STATUS_H = 110       # 顶部状态栏：时间、通知图标、信号、电量


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else SRC_DEFAULT
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(src, "裁剪")
    os.makedirs(out, exist_ok=True)

    names = sorted(n for n in os.listdir(src) if n.lower().endswith((".jpg", ".jpeg", ".png")))
    if not names:
        print("没找到截图：", src)
        return
    for n in names:
        im = Image.open(os.path.join(src, n))
        w, h = im.size
        im.crop((0, STATUS_H, w, h)).save(os.path.join(out, n), quality=95)
        print("  %-22s %dx%d -> %dx%d" % (n, w, h, w, h - STATUS_H))
    print("\n->", out)


if __name__ == "__main__":
    main()
