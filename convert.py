import os, re
from PIL import Image

INPUT = "input"      # bỏ ảnh tải từ Canva vào đây
OUTPUT = "pages"     # ảnh kết quả (01.webp ... 32.webp)
MAX_WIDTH = 900      # chiều rộng tối đa mỗi trang
QUALITY = 75         # 65-80 là hợp lý

os.makedirs(OUTPUT, exist_ok=True)

def page_number(name):
    # lấy số cuối cùng trong tên file: "Catalogue - 12.jpg" -> 12
    nums = re.findall(r"\d+", name)
    return int(nums[-1])

files = [f for f in os.listdir(INPUT)
         if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))]

if not files:
    print("Thư mục input đang trống. Hãy bỏ ảnh tải từ Canva vào input/ rồi chạy lại.")
    raise SystemExit

files.sort(key=page_number)

for f in files:
    n = page_number(f)
    img = Image.open(os.path.join(INPUT, f)).convert("RGB")

    if img.width > MAX_WIDTH:
        ratio = MAX_WIDTH / img.width
        img = img.resize((MAX_WIDTH, int(img.height * ratio)), Image.LANCZOS)

    out = os.path.join(OUTPUT, f"{n:02d}.webp")
    img.save(out, "WEBP", quality=QUALITY, method=6)
    print(f"{f}  ->  {n:02d}.webp  ({os.path.getsize(out)//1024} KB)")

print("Xong!")
