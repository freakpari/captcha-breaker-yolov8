from ultralytics import YOLO
import os

def main():
    dataset_path = os.path.abspath("dataset")
    print(f"[+] Dataset absolute path: {dataset_path}")

    print("[+] Loading pretrained YOLOv8s-cls model...")
    model = YOLO('yolov8s-cls.pt')

    print("[+] Starting training...")
    results = model.train(
        data=dataset_path, 
        epochs=10,        
        imgsz=224,        
        batch=16,         
        device='cpu',
        lr0=0.01,         
    )

    print("[+] Evaluating model performance...")
    metrics = model.val()
    print(f"[+] Top-1 Accuracy: {metrics.top1:.4f}")
    print(f"[+] Top-5 Accuracy: {metrics.top5:.4f}")

if __name__ == "__main__":
    main()