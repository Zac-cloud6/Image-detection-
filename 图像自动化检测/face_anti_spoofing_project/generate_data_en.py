import os
import cv2
import numpy as np

raw_folder = "raw_images"
output_folder = "spoof_samples"   # 全英文，避开中文

os.makedirs(raw_folder, exist_ok=True)
os.makedirs(output_folder, exist_ok=True)

print("Generating 5 original images...")
# 清空 raw_images 旧文件
for f in os.listdir(raw_folder):
    if f.lower().endswith(('.jpg', '.png', '.jpeg')):
        os.remove(os.path.join(raw_folder, f))

# 生成5张原图
for i in range(1, 6):
    img = np.zeros((300, 400, 3), dtype=np.uint8)
    for y in range(300):
        for x in range(400):
            img[y, x] = [(x + y) % 100 + 50, (x * 2 + y) % 80 + 30, (y * 3 + x) % 60 + 20]
    noise = np.random.randint(0, 30, (300, 400, 3), dtype='uint8')
    img = cv2.add(img, noise)
    cv2.imwrite(os.path.join(raw_folder, f"sample_{i}.jpg"), img)
    print(f"  Generated: sample_{i}.jpg")

print("Generating spoofed variants...")
img_files = [f for f in os.listdir(raw_folder) if f.lower().endswith('.jpg')]

for img_file in img_files:
    img_path = os.path.join(raw_folder, img_file)
    img = cv2.imread(img_path)
    if img is None:
        continue
    
    name = os.path.splitext(img_file)[0]
    
    # A: Normal (轻微模糊)
    A = cv2.GaussianBlur(img, (5, 5), 0)
    cv2.imwrite(os.path.join(output_folder, f"{name}_A_normal.jpg"), A)
    
    # B: Overexposed (过曝)
    B = cv2.convertScaleAbs(img, alpha=0.8, beta=60)
    B = cv2.GaussianBlur(B, (7, 7), 0)
    cv2.imwrite(os.path.join(output_folder, f"{name}_B_overexposed.jpg"), B)
    
    # C: Dark & Blurry (暗光模糊)
    C = cv2.convertScaleAbs(img, alpha=0.6, beta=-40)
    C = cv2.GaussianBlur(C, (9, 9), 0)
    noise = np.random.randint(0, 40, C.shape, dtype='uint8')
    C = cv2.add(C, noise)
    cv2.imwrite(os.path.join(output_folder, f"{name}_C_dark_blurry.jpg"), C)

# 统计实际生成的文件数（这次绝对准确）
actual_files = [f for f in os.listdir(output_folder) if f.lower().endswith('.jpg')]
print(f"\n✅ Done! Generated {len(actual_files)} images in '{output_folder}'.")