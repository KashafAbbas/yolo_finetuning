from ultralytics import YOLO
import supervision as sv
import cv2

# Load the trained model (best weights from training)
model = YOLO("runs/detect/train3/weights/best.pt")

# Load an image for inference
image_path = r"C:\Users\hp\Desktop\internship\yolo_finetuning\traffic-cone-public-1\valid\images\4_z8126b7d060d92d74599e0618_f105c0cb2d6021cd0_d20161222_m171115_c001_v0001031_t0010_png-jpg-50fr5uqb-ingestion-565fc7d87f-xqfxs_jpg.rf.b471178ea2b2138b6fb248c5e51139f3.jpg"
image = cv2.imread(image_path)

# Run inference
results = model(image)

# Convert YOLO results to supervision format
detections = sv.Detections.from_ultralytics(results[0])

# Annotate the image with bounding boxes + labels
box_annotator = sv.BoxAnnotator()
annotated_image = box_annotator.annotate(
    scene=image.copy(), 
    detections=detections
)

# Display the image
cv2.imshow("Traffic Cone Detection", annotated_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
