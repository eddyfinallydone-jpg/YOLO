from ultralytics import YOLO # type: ignore
from pathlib import Path

from .core.extractor import extractor
from .core.processor import process_frame

model_path = Path(r"D:\uvprojects\YOLO\yolo11m-pose_openvino_model")
video_file = Path(r"e:\output.mp4")


def main():
    model = YOLO(model_path)

    video_meta, generator = extractor(video_file)
    height = video_meta.height
    width = video_meta.width

    # idx and frame
    for idx, frame in generator():
        if idx % 50 == 0:
            print(f"Start processing {idx}/{video_meta.total_fs}")

        # 第一层，因为默认是列表，但是我们每次只传了一张照片，所以只需要results[0]
        results = model.track(
            frame,
            persist=True,
            imgsz=(1280, 736),
            conf=0.3,
            iou=0.3,
            tracker="bytetrack.yaml",
            verbose=False,
            device="intel:gpu"
        )
        """
        rerults[0] -> frame
        results[0].keypoints.xy -> 该frame上所有人的xy坐标
        results[0].keypoints.xy[0] -> 该 frame 上 第一个人的17 个坐标
        results[0].keypoints.xy[0].cpu().numpy() -> 将第一个人的17个坐标转换成numpy数组，方便操作
        
        """
        """
        1. boxes 包含的 5 种核心数据
        属性	    代码调用	 含义	                        数据形状
        坐标	    .xyxy	    框的左上角和右下角坐标           [x1,y1,x2,y2]	(N, 4)
        追踪 ID	    .id	        追踪模式特有，每个目标的唯一编号  (N,)
        置信度	    .conf	    模型有多大把握认为它是这个物体    (0~1)	(N,)
        类别	    .cls	    物体索引(0 是人,1 是自行车...)   (N,)
        宽高	    .xywh	    框的中心点坐标及宽度、高度	      (N, 4)

        boxes = results[0].boxes

        if boxes is not None and boxes.id is not None:
        # 1. 拿到所有的 ID (转成整数列表)
        track_ids = boxes.id.int().cpu().tolist()
    
        # 2. 拿到所有的类别 (人还是车)
        classes = boxes.cls.int().cpu().tolist()
    
        # 3. 拿到所有的坐标框
        coords = boxes.xyxy.cpu().numpy()
    
        for i in range(len(track_ids)):
            print(f"物体 ID: {track_ids[i]}, 类别: {classes[i]}, 坐标: {coords[i]}")
        """

        # 还需考虑没检测到髋部坐标中的某一个的情况
        # if results[0].keypoints is not None and len(results[0].keypoints.xy) > 0:
        #     kpts = results[0].keypoints.xy[0]
        #     l_hip = kpts[11]
        #     r_hip = kpts[12]
        #     if l_hip[0] > 0 and r_hip[0] > 0:
        #         segments = process_frame(l_hip, r_hip, height, width)

        segments = process_frame(results)
