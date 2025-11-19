import cv2
import numpy as np
from utils import VideoUtils
from effects import VideoEffects

class VideoRecorder:
    def __init__(self, output_file="output_video.mp4", logo_path="assets/logo.jpg", title_video_path="assets/title.mp4"):
        self.output_file = output_file
        self.title_video_path = title_video_path
        self.effects = VideoEffects(logo_path)
        self.cap = None
        self.out = None
        self.recording = False
        
    def initialize_camera(self):
        """初始化摄像头"""
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            raise RuntimeError("无法打开摄像头")
        
        # 获取摄像头分辨率
        self.frame_width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.frame_height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        self.fps = 30.0
        
        print(f"摄像头分辨率: {self.frame_width}x{self.frame_height}")
        
    def initialize_video_writer(self):
        """初始化视频写入器"""
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        self.out = cv2.VideoWriter(self.output_file, fourcc, self.fps, 
                                 (self.frame_width, self.frame_height))
        
    def add_title_video(self):
        """添加视频片头"""
        try:
            # 加载片头视频
            title_cap = VideoUtils.load_title_video(
                self.title_video_path, self.fps, self.frame_width, self.frame_height
            )
                        
            while True:
                ret, frame = title_cap.read()
                if not ret:
                    break  # 视频播放完毕
                
                # 处理帧大小
                processed_frame = VideoUtils.process_title_frame(frame, self.frame_width, self.frame_height)
                if processed_frame is None:
                    continue
                
                # 写入视频文件
                self.out.write(processed_frame)
            
            title_cap.release()
            print("片头视频加载完毕")
            return True
            
        except Exception as e:
            print(f"片头视频加载失败: {e}")
            # 失败时使用默认片头
            return self.add_default_title_screen()
    
    def add_default_title_screen(self):
        """备用：创建默认片头（当视频片头不可用时）"""
        title_frame = np.zeros((self.frame_height, self.frame_width, 3), dtype=np.uint8)
        cv2.putText(title_frame, "默认片头", (50, self.frame_height//2), 
                   cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 3)
        
        # 写入几秒的默认片头
        frames_count = int(3 * self.fps)
        for _ in range(frames_count):
            self.out.write(title_frame)
            cv2.imshow('Camera Recording', title_frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                return False
        return True
    
    def start_recording(self):
        """开始录制"""
        try:
            self.initialize_camera()
            self.initialize_video_writer()
            self.recording = True
            
            print("录制开始... 按 'q' 键停止录制")
            
            # 添加视频片头
            if not self.add_title_video():
                return
            
            # 主录制循环
            while self.recording:
                ret, frame = self.cap.read()
                if not ret:
                    print("无法获取帧")
                    break
                
                # 应用所有特效
                frame_with_effects = self.effects.apply_all_effects(frame.copy())
                
                # 写入视频文件
                self.out.write(frame_with_effects)
                
                # 显示实时画面
                cv2.imshow('Camera Recording', frame_with_effects)
                
                # 按q键退出
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
                    
        except Exception as e:
            print(f"录制过程中出现错误: {e}")
        finally:
            self.stop_recording()
    
    def stop_recording(self):
        """停止录制并释放资源"""
        self.recording = False
        if self.cap:
            self.cap.release()
        if self.out:
            self.out.release()
        cv2.destroyAllWindows()
        print(f"录制完成！视频已保存为: {self.output_file}")