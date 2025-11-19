import cv2
import numpy as np
from datetime import datetime
from utils import VideoUtils

class VideoEffects:
    def __init__(self, logo_path="assets/logo.jpg"):
        self.logo, self.name = VideoUtils.load_logo(logo_path)
        self.logo_height, self.logo_width = self.logo.shape[:2]
    
    def add_logo_and_name(self, frame):
        """
        在左上角添加logo和姓名
        """
        # 添加logo
        frame[10:10+self.logo_height, 10:10+self.logo_width] = self.logo
        
        # 添加姓名
        name_position = (10, 10 + self.logo_height + 30)
        frame = VideoUtils.put_chinese_text(
            frame, self.name, name_position, 
            font_size=16, color=(0,0,0)
        )
        return frame
    
    def add_timestamp(self, frame):
        """
        在右上角添加时间戳
        """
        current_time = VideoUtils.get_current_time()
        text_size = cv2.getTextSize(current_time, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)[0]
        
        # 右上角位置
        position = (frame.shape[1] - text_size[0] - 10, 30)
        frame = VideoUtils.add_text_to_frame(frame, current_time, position, 
                                           color=(0, 255, 255))
        return frame
    
    def add_subtitle(self, frame, subtitle_text="欢迎观看我的小短片！"):
        """
        在底部添加字幕
        """
        # 使用中文文字
        frame = VideoUtils.put_chinese_text(
            frame, subtitle_text,
            position=((frame.shape[1] - 400) // 2, frame.shape[0] - 40),  # 居中位置
            font_size=20,
            color=(255, 255, 255) 
        )
        return frame
    
    def apply_all_effects(self, frame, subtitle_text="欢迎观看我的小短片！"):
        """
        应用所有特效
        """
        frame = self.add_logo_and_name(frame)
        frame = self.add_timestamp(frame)
        frame = self.add_subtitle(frame, subtitle_text)
        return frame