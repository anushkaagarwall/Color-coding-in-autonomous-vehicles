from ultralytics import YOLO
import argparse

def run_yolov8(source='data/'):
    model = YOLO('yolov8n.pt')
    results = model(source, show=True, save=True)
    print("Detection complete. Results saved in 'runs/detect/'.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=str, default='data/', help='path to images or video')
    args = parser.parse_args()
    run_yolov8(args.source)
