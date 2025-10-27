# -*- coding: utf-8 -*-
# @Author  : NaiChuan
# @Time    : 2025/10/27 10:54
# @File    : Mydataset.py
# @Software: PyCharm

import torch
from torchvision import transforms
from PIL import Image
from torch.utils.data import Dataset, DataLoader
import cv2
import os


# ----------------------------
# 图像预处理函数
# ----------------------------
def prepare_image(image):
    """对图像进行预处理（BGR → RGB、缩放、归一化、张量化）"""
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    image = Image.fromarray(image)
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406],
                             std=[0.229, 0.224, 0.225])
    ])
    return transform(image).to(torch.float32)


# ----------------------------
# 自定义数据集类
# ----------------------------
class MyDataset(Dataset):
    def __init__(self, txt_path):
        """
        Args:
            txt_path (str): 包含图像路径和标签的txt文件路径
                            每行格式: 'image_path label'
        """
        self.samples = []
        with open(txt_path, 'r', encoding='utf-8') as f:
            for line in f:
                parts = line.strip().split(' ')
                label = int(parts[-1])
                image_path = " ".join(parts[:-1])
                if os.path.exists(image_path):
                    self.samples.append((image_path, label))
                else:
                    print(f"⚠️ 警告: 文件不存在 {image_path}")

        print(f'✅ 数据加载完毕，共 {len(self.samples)} 张图片')

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, index):
        image_path, label = self.samples[index]
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"无法读取图像: {image_path}")
        image = prepare_image(image)
        return image, label


# ----------------------------
# 测试代码
# ----------------------------
if __name__ == '__main__':
    dataset = MyDataset(r'标签示例.txt')
    dataloader = DataLoader(dataset, batch_size=32, shuffle=True, num_workers=0)

    for images, labels in dataloader:
        print(images.shape, labels)
