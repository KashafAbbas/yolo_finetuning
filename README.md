# YOLO Finetuning Report

## Documentation / Reflection

### 1. Installation and Training Commands

The following steps were taken to set up and fine-tune YOLOv8 on the traffic cone dataset:

```powershell
# Create and activate virtual environment
PS C:\Users\hp\Desktop\internship\yolo_finetuning> python -m venv venv
PS C:\Users\hp\Desktop\internship\yolo_finetuning> venv\Scripts\activate

# Install requirements
(venv) PS C:\Users\hp\Desktop\internship\yolo_finetuning> pip install -r requirements.txt


# Corrected command with proper dataset path
(venv) PS C:\Users\hp\Desktop\internship\yolo_finetuning> python train_yolo.py
```

Training was performed for **10 epochs** using `yolov8n.pt` (the nano model), CPU-only execution.  
Final weights were saved to:

```
runs\detect\train3\weights\best.pt
```

The dataset used for training was from Roboflow Universe:  
👉 [Traffic Cone Public Dataset](https://universe.roboflow.com/kay-q3rhs/traffic-cone-public-tentg)

---

### 2. Role of `data.yaml`

The `data.yaml` file defines the dataset configuration for YOLO training. It typically contains:

* **Paths** to training and validation image/label directories.
* **Class names** for the dataset.
* **Number of classes** (`nc`).

In this case, the dataset had only **one class** (`traffic cone`). The correct `data.yaml` path was crucial for successful training — incorrect paths initially caused `FileNotFoundError`.

---

### 3. Results and Training Metrics

#### Results Plot (`results.png`)

![results](runs/detect/train3/results.png)

* **Training losses (box_loss, cls_loss, dfl_loss)** consistently decreased, showing that the model was learning effectively.
* **Validation metrics** improved steadily, with final scores around:

  * Precision: \~0.95  
  * Recall: \~0.90  
  * mAP50: \~0.96  
  * mAP50-95: \~0.75  

This indicates strong performance on the small custom dataset.

---

#### Confusion Matrix (`confusion_matrix.png`)

![confusion matrix](runs/detect/train3/confusion_matrix.png)

* Shows predictions vs. true labels.  
* The majority of traffic cones were correctly classified.  
* Few background regions were misclassified as cones.  

---

#### Normalized Confusion Matrix

![confusion matrix normalized](runs/detect/train3/confusion_matrix_normalized.png)

* **93% of traffic cones** were correctly identified.  
* **100% of background** was correctly predicted as background.  
* Misclassifications are relatively low, which is promising given the short training duration.  

---

### 4. Inference Output

During inference, the trained model successfully detected traffic cones:

```powershell
0: 640x640 1 traffic cone, 204.2ms
Speed: 6.7ms preprocess, 204.2ms inference, 3.5ms postprocess per image at shape (1, 3, 640, 640)
```

Example inference screenshot:  
![infer_result](infer_res.png)

---

### 5. Reflection on Transfer Learning

This process highlights the **power of transfer learning**:

* Instead of training a detector from scratch, a pre-trained YOLOv8 model (trained on COCO) was fine-tuned on a small **traffic cone dataset**.  
* With just **10 epochs and \~268 training images**, the model achieved high performance (mAP50 \~0.96).  
* This shows how YOLO can adapt quickly to specialized tasks with limited data.  

---

### 6. Challenges and Solutions

* **Unicode escape error in Windows file paths**  
  * Cause: Using raw `\` in file paths (e.g., `"C:\Users\..."`).  
  * Solution: Fixed by either escaping backslashes (`\\`) or using raw strings (`r"path"`).  

* **Inference error: missing `best.pt`**  
  * Cause: The script pointed to the wrong run directory.  
  * Solution: Corrected path to `runs\detect\train3\weights\best.pt`.  

* **Dataset installation issue with Roboflow API key**  
  * Cause: Authentication and permission issues prevented direct dataset download with the API key.  
  * Solution: Forked the dataset inside the Roboflow workspace and project, then downloaded it manually to continue training.  

---

## Conclusion

Through this exercise, I successfully fine-tuned YOLOv8 on a custom dataset to detect traffic cones. Despite initial errors with dataset paths, API download issues, and file handling, the final model achieved strong results, demonstrating how transfer learning enables fast and effective adaptation of pre-trained models to new tasks.

---

