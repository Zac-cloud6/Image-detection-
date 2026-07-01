import os
import cv2
import pandas as pd

翻拍文件夹 = "spoof_samples"
输出文件夹 = "标注结果"
os.makedirs(输出文件夹, exist_ok=True)

数据列表 = []
for filename in os.listdir(翻拍文件夹):
    if not filename.lower().endswith(('.jpg', '.png', '.jpeg')):
        continue
    文件路径 = os.path.join(翻拍文件夹, filename)
    img = cv2.imread(文件路径, cv2.IMREAD_GRAYSCALE)
    if img is None:
        continue
    laplacian_var = cv2.Laplacian(img, cv2.CV_64F).var()
    mean_brightness = img.mean()
    
    if laplacian_var > 100:
        清晰度标签 = "清晰"
    elif 30 < laplacian_var <= 100:
        清晰度标签 = "一般"
    else:
        清晰度标签 = "模糊"
    
    if mean_brightness > 180:
        亮度标签 = "偏亮"
    elif 80 <= mean_brightness <= 180:
        亮度标签 = "正常"
    else:
        亮度标签 = "偏暗"
    
    数据列表.append({
        "图片名": filename,
        "拉普拉斯方差": round(laplacian_var, 2),
        "平均亮度": round(mean_brightness, 2),
        "机器-清晰度": 清晰度标签,
        "机器-亮度": 亮度标签,
    })

if not 数据列表:
    print("❌ 没有找到图片，请先运行 generate_data_en.py")
    exit()

df = pd.DataFrame(数据列表)
输出路径 = os.path.join(输出文件夹, "自动分析结果.xlsx")
df.to_excel(输出路径, index=False)
print(f"✅ 分析完成！共分析 {len(df)} 张图片。Excel已保存至 {输出路径}")