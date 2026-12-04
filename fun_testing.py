import cv2
from ultralytics import YOLO


images = [cv2.imread("interesting_images/legume.jpg"), cv2.imread("interesting_images/dandelion.jpg"), cv2.imread("interesting_images/madder.jpg")]

model = YOLO("models/classy_angiosperms/weights/best.pt")


results = model.predict(images)

print(results[0])

for result in results:
    result.show()  
