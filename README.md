# SmartVision Agent 🚗

A real-time multimodal perception system combining **MobileNet-SSD** and **YOLOv8** for detecting critical color-coded cues such as traffic lights, brake signals, and construction zones. 
The project integrates **RGB/HSV/LAB color-space fusion** and **TensorRT optimization** for efficient deployment on **Jetson Nano** and other embedded platforms.

## 📦 Features
- Real-time object and signal detection using MobileNet-SSD and YOLOv8  
- Dynamic color-space fusion (RGB/HSV/LAB) for enhanced recognition  
- Optimized inference with TensorRT for low-latency edge deployment  
- Modular structure for model and color-processing components  

## ⚙️ Setup
```bash
git clone https://github.com/<your-username>/SmartVision_Agent.git
cd SmartVision_Agent
pip install -r requirements.txt
```

## 🚀 Usage
Run YOLOv8 detection:
```bash
python model/yolov8_detect.py --source data/
```

Run MobileNet-SSD detection:
```bash
python model/mobilenet_ssd.py --source data/
```

## 🧠 Directory Structure
```
SmartVision_Agent/
├── README.md
├── requirements.txt
├── model/
│   ├── mobilenet_ssd.py
│   ├── yolov8_detect.py
├── utils/
│   └── color_fusion.py
├── data/
└── output/
```

## 🧩 Future Work
- Integrate object tracking (DeepSORT / ByteTrack)  
- Add multi-camera support for 360° perception  
- Extend dataset for environmental condition adaptation  
- Implement cloud-based telemetry and performance logging  

---
**Tools:** Python, PyTorch, OpenCV, Ultralytics YOLOv8, TensorRT, NumPy
