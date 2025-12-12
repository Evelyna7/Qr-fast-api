from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import qrcode
from io import BytesIO

app = FastAPI()

@app.get("/qr")
def generar_qr():
    url_imagen = "https://www.freepik.es/fotos-vectores-gratis/sol-y-nubes-dibujo"  # Cambia esto por el link de tu imagen
    buffer = BytesIO()
    
    img = qrcode.make(url_imagen)
    img.save(buffer, format="PNG")
    buffer.seek(0)
    
    return StreamingResponse(buffer, media_type="image/png")
