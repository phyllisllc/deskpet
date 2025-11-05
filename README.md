# 桌面宠物使用说明

## 功能介绍
这是一个基于PyQt5的简单桌面宠物应用程序。宠物会在桌面上活动，你可以和它互动。

## 安装依赖
```bash
pip install PyQt5
```

## 使用方法
1. 确保已安装Python 3和PyQt5
2. 运行程序：
   ```bash
   python desktop_pet.py
   ```
3. 基本操作：
   - 拖动：使用鼠标左键拖动宠物到任意位置
   - 右键菜单：右键点击宠物可以看到操作菜单
   - 系统托盘：程序会在系统托盘中显示图标，可以从那里控制宠物

## 互动功能
- 喂食物：让宠物显示满足的表情
- 陪玩：宠物会高兴并随机移动
- 隐藏/显示：可以暂时隐藏宠物

## 自定义宠物
要使用自己的图片作为宠物，请按照以下步骤操作：

1. 创建一个animation_frames文件夹
2. 在文件夹中放入一系列连续的图片帧
3. 修改代码中的load_default_pet方法，加载你的图片

示例：
```python
def load_default_pet(self):
    # 加载动画帧
    animation_dir = "animation_frames"
    for i in range(1, 11):  # 假设有10个动画帧
        frame_path = os.path.join(animation_dir, f"frame_{i}.png")
        if os.path.exists(frame_path):
            pixmap = QPixmap(frame_path)
            if not pixmap.isNull():
                # 调整图片大小
                pixmap = pixmap.scaled(100, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.animation_frames.append(pixmap)
    
    # 如果有动画帧，设置第一张
    if self.animation_frames:
        self.pet_label.setPixmap(self.animation_frames[0])
        self.resize(self.animation_frames[0].width(), self.animation_frames[0].height())
```

## 注意事项
- 确保图片格式正确（推荐PNG格式，支持透明背景）
- 图片尺寸不宜过大，建议控制在200x200像素以内
- 如果程序无法运行，请检查是否正确安装了PyQt5
