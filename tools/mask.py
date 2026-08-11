# -*- coding: utf-8 -*-
"""把原始手机截图打码后输出到 evidence/。

打码只做两件事，绝不改动任何对话内容：
  1. 订单号 —— 涂黑（避免被平台用来反向定位账号）
  2. 客服头像 —— 像素化（头像是真人照片，与本案无关的个人隐私）

用法：
    python tools/mask.py            # 从默认源目录读取
    python tools/mask.py <源目录>
"""
import os
import sys

from PIL import Image, ImageDraw

SRC_DEFAULT = os.path.expanduser("~/projects/fuckxiecheng/screenshot-cellphone/裁剪")
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "evidence")

# 所有源图均为 1080 x 2290。坐标以此为准。
AVATAR = (135, 32, 240, 132)          # 左上角客服头像（真人照片的那几张）

# 文件名 -> (输出名, 涂黑区域列表, 是否像素化头像)
JOBS = [
    ("订单信息.jpg", "01-订单信息.jpg",
     [(383, 45, 755, 105)], False),                 # 顶部「订单号1128147982206701」
    ("修改日期.jpg", "02-我提出改期.jpg",
     [], False),                                    # 头像是携程卡通吉祥物，不用处理
    ("不提供拒绝证据.jpg", "03-我要求出示证据.jpg",
     [], True),
    ("不提供拒绝证据2.jpg", "04-主管一直没有回应.jpg",
     [], True),
    ("不提供拒绝证据3.jpg", "05-又换了一位管家.jpg",
     [], True),
    ("事后回复.jpg", "06-携程07-26书面答复.jpg",
     [(130, 1243, 565, 1297)], False),              # 正文里的订单号
]


def pixelate(img, box, block=14):
    region = img.crop(box)
    w, h = region.size
    small = region.resize((max(1, w // block), max(1, h // block)), Image.BOX)
    img.paste(small.resize((w, h), Image.NEAREST), box)


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else SRC_DEFAULT
    os.makedirs(OUT, exist_ok=True)
    for name, out_name, blackouts, do_avatar in JOBS:
        path = os.path.join(src, name)
        img = Image.open(path).convert("RGB")
        assert img.size == (1080, 2290), f"{name} 尺寸是 {img.size}，坐标需要重新校准"
        d = ImageDraw.Draw(img)
        for box in blackouts:
            d.rectangle(box, fill=(24, 24, 24))
        if do_avatar:
            pixelate(img, AVATAR)
        img.save(os.path.join(OUT, out_name), quality=92)
        print("->", out_name)


if __name__ == "__main__":
    main()
