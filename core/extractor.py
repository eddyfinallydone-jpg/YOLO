import cv2
from dataclasses import dataclass

@dataclass
class VideoMeta:
    fps: int
    height: int
    width: int
    total_fs: int

    def __repr__(self) -> str:
        return (f"FPS: {self.fps} | Size: {self.width}x{self.height} | "
                f"Total Frames: {self.total_fs}")

def extractor(video_path, stride=1):
    """
    video_path: 视频路径
    
    stride: 跳帧步长。对于60fps视频，设为2可以显著提升推理流畅度

    return: 
        obj video_meata:
            fps
            height
            width
            total_frames
        generator:
            idx, frame
            usage - > for idx, frame in generator:
                do something..  
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise ValueError("Could not open video file.")

    fps = int(cap.get(cv2.CAP_PROP_FPS))
    video_meta = VideoMeta(
        fps,
        int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
        int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
        int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    )

    def generator():
        # idx 必须在 while 外部初始化
        idx = 0 
        while True:
            suc, frame = cap.read()
            if not suc:
                break
            
            idx += 1
            
            # 跳帧逻辑：只有符合步长的帧才 yield 出去
            if idx % stride == 0:
                # 打印当前进度（可选，正式运行建议去掉以提高性能）
                print(f"Progress: {idx}/{video_meta.total_fs}", end='\r')
                yield idx, frame
                
        cap.release()
        print("\nVideo extraction finished.")

    return video_meta, generator