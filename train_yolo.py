from ultralytics import YOLO

# load pretrained YOLOv8n model
model = YOLO("yolov8n.pt")

# train on your dataset
model.train(
    data=r"C:\Users\hp\Desktop\internship\yolo_finetuning\traffic-cone-public-1\data.yaml",  
    epochs=10,                 
    imgsz=640
)
