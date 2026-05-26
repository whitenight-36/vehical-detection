from ultralytics import YOLO
model=YOLO(r"C:\Users\USER\Desktop\vehicle recognition\best.pt")
results=model.predict(r"C:\Users\USER\Downloads\0CCFZ9DKVLND.jpg")
results[0].show()


