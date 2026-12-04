from ultralytics import YOLO

model = YOLO("models/classy_angiosperms/weights/best.pt")

metrics = model.val(data="Angiosperms", split="test")

print(metrics)