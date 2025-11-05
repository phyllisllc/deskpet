# 桌面宠物应用程序集合

本目录包含多个版本的桌面宠物应用程序，使用PyQt5开发。以下是各版本的功能介绍和使用方法。

## 已创建的宠物程序

### 1. 增强版宠物 (enhanced_pet.py) - 推荐使用
- **主要特点**：持续运行的动画宠物，支持多种交互方式
- **动画效果**：随机移动、情绪变化、弹跳动画
- **交互功能**：
  - 左键拖动：移动宠物位置
  - 右键点击：触发随机互动（跳跃、摆动、开心表情）
- **运行方式**：`python enhanced_pet.py`

### 2. 动画版宠物 (animated_pet.py)
- **主要特点**：基础动画功能
- **动画效果**：随机移动、弹跳、摆动
- **交互功能**：左键拖动移动
- **运行方式**：`python animated_pet.py`

### 3. 简化版宠物 (simple_pet.py)
- **主要特点**：轻量级，基本显示和拖动功能
- **动画效果**：无自动动画
- **交互功能**：左键拖动移动
- **运行方式**：`python simple_pet.py`

### 4. 完整版宠物 (desktop_pet.py)
- **主要特点**：完整功能版，包含系统托盘和右键菜单
- **动画效果**：支持多帧动画（需添加图片资源）
- **交互功能**：喂食、陪玩等多种互动
- **运行方式**：`python desktop_pet.py`

## 安装依赖

在运行任何宠物程序前，需要先安装PyQt5库：

```bash
# 使用国内源安装（推荐）
pip install PyQt5 -i https://pypi.tuna.tsinghua.edu.cn/simple

# 或使用默认源
pip install PyQt5
```

## 一键启动脚本

可以使用提供的批处理脚本自动安装依赖并启动：

```bash
# 双击运行或在命令行中执行
start_pet.bat
```

## 交互说明

### 增强版宠物交互方式：
- **左键拖动**：将宠物移动到桌面任意位置
- **右键点击**：与宠物互动，会触发以下随机动作之一：
  - 跳跃动画
  - 表情变化摆动
  - 显示开心表情

### 自动行为：
- 随机移动：宠物会每隔一段时间随机移动到新位置
- 情绪变化：宠物的表情会自动变化
- 弹跳动作：宠物会偶尔弹跳一下

## 自定义宠物

### 使用自定义图片

要使用自己的图片作为宠物，请按照以下步骤操作：

1. 创建一个 `animation_frames` 文件夹
2. 在文件夹中放入一系列连续的图片帧（PNG格式，支持透明背景）
3. 修改代码中的 `load_default_pet` 方法来加载你的图片

示例代码修改：

```python
def load_default_pet(self):
    # 加载自定义图片帧
    animation_dir = "animation_frames"
    self.animation_frames = []
    
    if os.path.exists(animation_dir):
        for filename in os.listdir(animation_dir):
            if filename.endswith(".png"):
                frame_path = os.path.join(animation_dir, filename)
                pixmap = QPixmap(frame_path)
                if not pixmap.isNull():
                    # 调整图片大小
                    pixmap = pixmap.scaled(100, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                    self.animation_frames.append(pixmap)
    
    # 如果有动画帧，使用第一张
    if self.animation_frames:
        self.pet_label.setPixmap(self.animation_frames[0])
    else:
        # 回退到emoji
        self.pet_label.setText("🐱")
        self.pet_label.setFont(QFont("SimHei", 48))
    
    self.pet_label.setAlignment(Qt.AlignCenter)
    self.pet_label.resize(100, 100)
```

## 注意事项

1. 确保安装了Python 3.6或更高版本
2. 图片资源建议使用PNG格式，支持透明背景
3. 图片尺寸建议控制在200x200像素以内
4. 如果程序无法运行，请检查PyQt5是否正确安装
5. 在某些环境中，系统托盘功能可能需要额外权限

## 常见问题

### 问题：程序启动但看不到宠物
- 解决方法：检查桌面是否有宠物图标，可能在屏幕边缘或被其他窗口遮挡

### 问题：无法拖动宠物
- 解决方法：确保使用左键点击并拖动，可能需要点击宠物的中心区域

### 问题：右键菜单不显示
- 解决方法：确保点击位置正确，某些版本可能只支持基础交互

## 退出程序

要退出程序，可以：
1. 在命令行中按 Ctrl+C
2. 或在任务管理器中结束Python进程

## 进阶开发

如果想进一步开发，可以考虑添加以下功能：
- 更多互动动作
- 声音效果
- 自定义设置界面
- 宠物状态系统（饥饿度、心情等）
- 多宠物支持

祝您使用愉快！