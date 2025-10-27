import os

def rename_tif_files(folder_path):
    """
    安全地按阿拉伯数字顺序重命名文件夹中的 .tif 文件
    采用“两步重命名法”防止文件名冲突
    """
    tif_files = [f for f in os.listdir(folder_path) if f.lower().endswith('.jpg')]
    tif_files.sort()  # 排序保证顺序一致

    # 第一步：改为临时文件名，防止冲突
    for i, filename in enumerate(tif_files):
        old_path = os.path.join(folder_path, filename)
        temp_name = f"temp_{i}.jpg"
        temp_path = os.path.join(folder_path, temp_name)
        os.rename(old_path, temp_path)

    # 第二步：再改成最终名称
    temp_files = [f for f in os.listdir(folder_path) if f.startswith('temp_')]
    temp_files.sort(key=lambda x: int(x.split('_')[1].split('.')[0]))  # 保持原顺序
    for idx, filename in enumerate(temp_files, start=1):
        old_path = os.path.join(folder_path, filename)
        new_name = f"{idx}.jpg"
        new_path = os.path.join(folder_path, new_name)
        os.rename(old_path, new_path)
        print(f"✅ {filename} → {new_name}")

    print(f"\n重命名完成，共处理 {len(temp_files)} 个文件。")


if __name__ == "__main__":
    folder = r"dataset"   # ← 修改为您的.tif文件夹路径
    rename_tif_files(folder)
