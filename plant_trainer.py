from ultralytics import YOLO

# These should be constant
DEVICE = 0 # GPU
DATASET_LOCATION = "/home/jumeys/AngiospermClassificationAI/Angiosperms"
MODEL_LOCATION = "/home/jumeys/AngiospermClassificationAI/models"
NAME = "classy_angiosperms"

# Tweakable Parameters
IMAGE_SIZES = 416
EPOCHS = 10
PATIENCE = 5 # controls early stopping
BATCH_SIZE = 4

# added tweakable parameters
DROPOUT = 0.2




model = YOLO("yolo26n-cls.pt")

results = model.train(data=DATASET_LOCATION, epochs=EPOCHS, imgsz=IMAGE_SIZES, batch=BATCH_SIZE, patience=PATIENCE, device=DEVICE, project=MODEL_LOCATION, name=NAME, dropout=DROPOUT, degrees=15, translate=0.1, scale=0.1)

print("!!!!!!!!!!!!!!!!!!!\nModel Trained\n!!!!!!!!!!!!!!!!!!")