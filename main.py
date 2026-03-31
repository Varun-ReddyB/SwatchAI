from fastapi import FastAPI, File, UploadFile
import shutil
import torch
import uvicorn

app = FastAPI()

# Load model (no need best.pt for now)
model = torch.hub.load('ultralytics/yolov5', 'yolov5s')

@app.get("/")
def home():
    return {"message": "Waste API is running"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    
    # Save image
    file_path = "temp.jpg"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Predict
    results = model(file_path)
    labels = results.pandas().xyxy[0]['name'].tolist()

    # Waste mapping
    waste = []
    for item in labels:
        if item in ["bottle", "cup"]:
            waste.append("plastic")
        elif item in ["banana", "apple", "orange"]:
            waste.append("organic")
        else:
            waste.append("unknown")

    return {"detected": labels, "waste_type": waste}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)