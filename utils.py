import cv2
import numpy as np
from datetime import datetime
import os
from PIL import Image, ImageDraw, ImageFont

class VideoUtils:
    @staticmethod
    def get_current_time():
        """获取当前时间字符串"""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    @staticmethod
    def load_title_video(title_video_path, target_fps, target_width, target_height):
        """
        加载片头视频并调整到目标参数
        """
        if not os.path.exists(title_video_path):
            raise FileNotFoundError(f"片头视频文件不存在: {title_video_path}")
        
        cap = cv2.VideoCapture(title_video_path)
        if not cap.isOpened():
            raise RuntimeError(f"无法打开片头视频: {title_video_path}")
        
        return cap
    
    @staticmethod
    def process_title_frame(frame, target_width, target_height):
        """
        处理片头视频帧，调整大小并保持宽高比
        """
        if frame is None:
            return None
        
        # 调整帧大小到目标分辨率
        frame_resized = cv2.resize(frame, (target_width, target_height))
        return frame_resized

    @staticmethod
    def load_logo(logo_path, max_width=150, max_height=100):
        """
        加载并调整logo大小
        """
        if not os.path.exists(logo_path):
            # 如果logo文件不存在，创建一个默认的
            logo = np.ones((100, 150, 3), dtype=np.uint8) * 100
            cv2.putText(logo, "LOGO", (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,0), 2)
            return logo, "Name"
        
        # 加载logo图片
        logo = cv2.imread(logo_path)
        if logo is None:
            raise ValueError(f"无法加载logo图片: {logo_path}")
        
        # 调整大小
        height, width = logo.shape[:2]
        scale = min(max_width/width, max_height/height)
        new_width = int(width * scale)
        new_height = int(height * scale)
        
        logo_resized = cv2.resize(logo, (new_width, new_height))
        return logo_resized, "Name"

    @staticmethod
    def add_text_to_frame(frame, text, position, font_scale=0.7, color=(255, 255, 255), thickness=2):
        """
        在帧上添加文字
        """
        cv2.putText(frame, text, position, cv2.FONT_HERSHEY_SIMPLEX, 
                   font_scale, color, thickness)
        return frame
    @staticmethod
    def put_chinese_text(image, text, position, font_size=20, color=(255, 255, 255)):
        """
        在图像上添加中文文字
        """
        # 将OpenCV图像转换为PIL图像
        if image is None:
            return image
            
        # 确保图像是BGR格式
        if len(image.shape) == 3:
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        else:
            image_rgb = image
        
        pil_image = Image.fromarray(image_rgb)
        draw = ImageDraw.Draw(pil_image)
        
        try:
            font_paths = [
                "C:/Windows/Fonts/simhei.ttf", 
            ]
            
            font = None
            for font_path in font_paths:
                if os.path.exists(font_path):
                    try:
                        font = ImageFont.truetype(font_path, font_size)
                        break
                    except:
                        continue
            
            # 如果找不到系统字体，使用默认字体
            if font is None:
                font = ImageFont.load_default()
                print("警告：未找到合适的字体，将使用默认字体，中文显示可能不正常")
            
            # 绘制中文文字
            draw.text(position, text, font=font, fill=color)
            
        except Exception as e:
            print(f"绘制中文文字失败: {e}")
            # 失败时使用英文
            draw.text(position, text, fill=color)
        
        # 转换回OpenCV格式
        cv_image = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)
        return cv_image
