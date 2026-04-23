from pathlib import Path

OUT = Path('GT7_Menu42_攻略.pdf')

# --- Minimal PDF builder with CJK support (STSong-Light) ---
class PDFBuilder:
    def __init__(self):
        self.objects = []

    def add_obj(self, s: bytes) -> int:
        self.objects.append(s)
        return len(self.objects)

    def build(self, root_id: int) -> bytes:
        out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offsets = [0]
        for i, obj in enumerate(self.objects, start=1):
            offsets.append(len(out))
            out.extend(f"{i} 0 obj\n".encode())
            out.extend(obj)
            out.extend(b"\nendobj\n")
        xref_pos = len(out)
        out.extend(f"xref\n0 {len(self.objects)+1}\n".encode())
        out.extend(b"0000000000 65535 f \n")
        for off in offsets[1:]:
            out.extend(f"{off:010d} 00000 n \n".encode())
        out.extend(b"trailer\n")
        out.extend(f"<< /Size {len(self.objects)+1} /Root {root_id} 0 R >>\n".encode())
        out.extend(b"startxref\n")
        out.extend(f"{xref_pos}\n".encode())
        out.extend(b"%%EOF\n")
        return bytes(out)


def u16hex(text: str) -> str:
    raw = text.encode('utf-16-be')
    return raw.hex().upper()


def text_line(x, y, text, size=12):
    return f"BT /F1 {size} Tf 1 0 0 1 {x} {y} Tm <{u16hex(text)}> Tj ET\n"


def page_stream(lines):
    return ''.join(lines).encode('ascii')


pdf = PDFBuilder()

# Font object (CJK)
font_obj = pdf.add_obj(b"<< /Type /Font /Subtype /Type0 /BaseFont /STSong-Light /Encoding /UniGB-UCS2-H /DescendantFonts [2 0 R] >>")
# CIDFont descendant
pdf.add_obj(b"<< /Type /Font /Subtype /CIDFontType0 /BaseFont /STSong-Light /CIDSystemInfo << /Registry (Adobe) /Ordering (GB1) /Supplement 4 >> /DW 1000 >>")

pages_kids = []

# --- Page 1 ---
p1 = []
p1.append("0.95 0.95 0.98 rg 0 0 595 842 re f\n")
p1.append("0.15 0.2 0.35 rg 40 760 515 55 re f\n")
p1.append(text_line(60, 785, "GT7 菜单42（Gr.1 Prototype Series）攻略", 20))
p1.append(text_line(60, 755, "版本基准：1.15后开放，适用于菜单42三赛道", 11))

intro = [
    "目标：三场比赛都进入前3即可完成菜单42。",
    "赛道：Daytona Road Course、Suzuka、Sainte-Croix - C。",
    "核心难点：油耗、胎耗、天气变化（尤其铃鹿）。",
    "通用建议：先稳定圈速，再追求极限；避免无谓碰撞与罚时。",
]
y = 710
for line in intro:
    p1.append(text_line(60, y, line, 13)); y -= 28

p1.append(text_line(60, 580, "推荐车辆（优先级）", 15))
car_lines = [
    "1) Mazda LM55 VGT Gr.1：抓地强、容错高，适合大多数玩家。",
    "2) Toyota TS050 Hybrid '16：直线和油耗均衡，策略弹性大。",
    "3) Porsche 919 Hybrid '16：制动稳定，适合铃鹿技术段。",
]
y = 550
for line in car_lines:
    p1.append(text_line(70, y, line, 12)); y -= 24

p1.append(text_line(60, 470, "基础调校模板（可直接套用）", 15))
setup = [
    "轮胎：RH起跑（晴天），雨云逼近时改IM/W。",
    "下压力：前中高 / 后高（提升中高速稳定）。",
    "差速器LSD：初始10-12，加速20-28，减速15-20。",
    "刹车平衡：-1 到 +1（按驾驶习惯微调）。",
    "TCS：2（雨天3）；ABS：弱；燃油图：1~3按赛段动态切换。",
]
y = 440
for line in setup:
    p1.append(text_line(70, y, line, 12)); y -= 22

p1.append(text_line(60, 325, "图1：三赛道特性对比（示意图）", 13))
# Draw bars as illustration
# axes
p1.append("0 0 0 RG 1 w 70 200 m 520 200 l S\n")
p1.append("0 0 0 RG 1 w 70 200 m 70 290 l S\n")
# bars: overtaking/fuel/weather difficulty average index
bars = [(120, 240, 40, 30, "Daytona"), (220, 260, 40, 50, "Suzuka"), (320, 250, 40, 40, "Sainte-Croix")]
colors = [(0.2,0.6,0.9),(0.9,0.5,0.2),(0.3,0.7,0.4)]
for (x, top, w, h, label), c in zip(bars, colors):
    p1.append(f"{c[0]} {c[1]} {c[2]} rg {x} 200 {w} {h} re f\n")
    p1.append(text_line(x-2, 185, label, 9))

stream1 = page_stream(p1)
obj_stream1 = pdf.add_obj(f"<< /Length {len(stream1)} >>\nstream\n".encode()+stream1+b"endstream")

# page1 resources/pages later

# --- Page 2 ---
p2 = []
p2.append("0.98 0.98 0.98 rg 0 0 595 842 re f\n")
p2.append(text_line(50, 800, "赛道1：Daytona Road Course（10圈）", 17))
lines = [
    "赛道特征：长直道+内场慢弯，超车机会多，但出弯牵引要求高。",
    "技巧：T1重刹要直线完成，内场连续弯以“慢进快出”为主。",
    "注意：出最后一弯上倾斜弯道时，方向盘动作不要过大，防止甩尾。",
    "策略：RH起步，燃油图1-2；常见1停（约第5~6圈）。",
    "目标节奏：先跑干净圈，利用尾流在主直道完成关键超车。",
]
y = 770
for l in lines:
    p2.append(text_line(60, y, l, 12)); y -= 25

p2.append(text_line(50, 625, "赛道2：Suzuka Circuit（10圈）", 17))
lines2 = [
    "赛道特征：S弯+Degner+发卡+130R，对节奏与车身姿态要求极高。",
    "技巧：S弯重在连贯，宁可略保守也别过度压路肩。",
    "注意：天气是胜负手，建议每圈查看雷达缩放并预判进站圈。",
    "策略：晴天RH开局；若5~7圈降雨，果断切IM可大幅提升排名。",
    "目标节奏：中段稳定压缩差距，雨战窗口完成反超。",
]
y = 595
for l in lines2:
    p2.append(text_line(60, y, l, 12)); y -= 25

p2.append(text_line(50, 450, "图2：铃鹿雨战决策流程图（示意）", 13))
# flowchart boxes
p2.append("0.85 0.9 1 rg 70 360 160 45 re f\n")
p2.append(text_line(82, 387, "雷达显示降雨接近", 11))
p2.append("0 0 0 RG 150 360 m 150 330 l S\n")
p2.append("0.9 1 0.9 rg 70 285 160 45 re f\n")
p2.append(text_line(78, 312, "下一圈湿度>可控阈值", 11))
p2.append("0 0 0 RG 150 285 m 150 255 l S\n")
p2.append("1 0.92 0.85 rg 70 210 160 45 re f\n")
p2.append(text_line(88, 237, "进站换IM/W胎", 11))

stream2 = page_stream(p2)
obj_stream2 = pdf.add_obj(f"<< /Length {len(stream2)} >>\nstream\n".encode()+stream2+b"endstream")

# --- Page 3 ---
p3 = []
p3.append("1 1 1 rg 0 0 595 842 re f\n")
p3.append(text_line(50, 800, "赛道3：Circuit de Sainte-Croix - C（8圈）", 17))
lines3 = [
    "赛道特征：高速长弯多、赛道长度长，轮胎与专注力消耗明显。",
    "技巧：中高速弯优先确保前轴抓地，减少不必要修正方向。",
    "注意：进出维修区路线较特殊，提前看清进站线位。",
    "策略：多用短换挡+燃油图2/3，争取1停完成全程。",
    "目标节奏：前3圈稳住、后半程凭轮胎余量追击。",
]
y=770
for l in lines3:
    p3.append(text_line(60, y, l, 12)); y-=25

p3.append(text_line(50, 630, "完赛策略速查（菜单42）", 15))
rows = [
    ("起跑阶段", "保位置，避免碰撞和罚时"),
    ("中段", "根据油量与天气调整燃油图和进站圈"),
    ("收官", "保守过慢弯，直道利用尾流反超"),
]
# table draw
p3.append("0 0 0 RG 1 w 60 500 470 105 re S\n")
p3.append("60 535 m 530 535 l S\n")
p3.append("60 570 m 530 570 l S\n")
p3.append("190 500 m 190 605 l S\n")
p3.append(text_line(75, 585, "阶段", 12)); p3.append(text_line(220, 585, "执行重点", 12))
p3.append(text_line(75, 550, rows[0][0], 11)); p3.append(text_line(205, 550, rows[0][1], 11))
p3.append(text_line(75, 515, rows[1][0], 11)); p3.append(text_line(205, 515, rows[1][1], 11))

p3.append(text_line(50, 455, "推荐购买顺序：LM55 -> TS050 -> 919。预算有限先买一台即可通关。", 12))
p3.append(text_line(50, 425, "若反复卡关：先降一档难度，熟悉进站与天气节奏后再调回。", 12))
p3.append(text_line(50, 120, "信息依据：GT7 v1.15新增赛事（菜单42对应Gr.1系列）与玩家通用实战思路整理。", 10))

stream3 = page_stream(p3)
obj_stream3 = pdf.add_obj(f"<< /Length {len(stream3)} >>\nstream\n".encode()+stream3+b"endstream")

# Build page objects now
# placeholder ids known: font is 1, descendant 2, streams 3,4,5 maybe yes
# resources object
res_obj = pdf.add_obj(f"<< /Font << /F1 {font_obj} 0 R >> >>".encode())

for stream_obj in [obj_stream1, obj_stream2, obj_stream3]:
    page_obj = pdf.add_obj(f"<< /Type /Page /Parent 0 0 R /MediaBox [0 0 595 842] /Resources {res_obj} 0 R /Contents {stream_obj} 0 R >>".encode())
    pages_kids.append(page_obj)

kids_str = ' '.join(f"{k} 0 R" for k in pages_kids)
pages_obj = pdf.add_obj(f"<< /Type /Pages /Kids [{kids_str}] /Count {len(pages_kids)} >>".encode())

# patch parent refs by rewriting page objects? easiest recreate with correct parent ids by replacing objects
for idx, page_id in enumerate(pages_kids):
    content_ref = [obj_stream1,obj_stream2,obj_stream3][idx]
    pdf.objects[page_id-1] = f"<< /Type /Page /Parent {pages_obj} 0 R /MediaBox [0 0 595 842] /Resources {res_obj} 0 R /Contents {content_ref} 0 R >>".encode()

catalog_obj = pdf.add_obj(f"<< /Type /Catalog /Pages {pages_obj} 0 R >>".encode())

OUT.write_bytes(pdf.build(catalog_obj))
print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")
