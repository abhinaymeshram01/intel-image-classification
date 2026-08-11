from io import BytesIO
from fastapi import FastAPI, File, UploadFile, HTTPException
from PIL import Image
from app.model import predict_image


app = FastAPI(
    title="Intel Image Classification API",
    description="CNN-based Intel Image Classification API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Intel Image Classification API is running"
    }


@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    allowed_types = [
        "image/jpeg",
        "image/png"
    ]

    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Only JPEG and PNG images are allowed."
        )

    image_bytes = await file.read()

    try:
        image = Image.open(
            BytesIO(image_bytes)
        ).convert("RGB")

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted image file."
        )

    predicted_class, confidence = predict_image(image)

    return {
        "filename": file.filename,
        "predicted_class": predicted_class,
        "confidence": round(confidence, 4)
    }