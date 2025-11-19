import os
from video_recorder import VideoRecorder

def main():
    # 创建assets目录（如果不存在）
    os.makedirs('assets', exist_ok=True)
    
    # 配置参数
    output_filename = "my_short_video.mp4"
    logo_path = "assets/self.jpg"  # 个人照片路径
    title_video_path = "assets/intro_video.mp4"  # 片头视频路径
    
    print("=== 小短片视频录制程序 ===")
    print("\n操作说明:")
    print("- 程序启动后会自动播放片头视频")
    print("- 按任意键可跳过片头视频")
    print("- 按 'q' 键停止录制")
    print("=" * 40)
    
    # 检查片头视频是否存在
    if not os.path.exists(title_video_path):
        print(f"警告: 片头视频文件不存在: {title_video_path}")
        print("请将你的片头视频文件放置在该路径")
    
    try:
        # 创建录制器实例
        recorder = VideoRecorder(output_filename, logo_path, title_video_path)
        
        # 开始录制
        input("按回车键开始录制...")
        recorder.start_recording()
        
    except KeyboardInterrupt:
        print("\n程序被用户中断")
    except Exception as e:
        print(f"程序运行出错: {e}")

if __name__ == "__main__":
    main()