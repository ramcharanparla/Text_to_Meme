from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from src.pipeline.prediction_pipeline import MemeGenerationPipeline
from src.entity.config_entity import MemeGeneratorConfig
import io

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Initialize configuration
config = MemeGeneratorConfig()

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})  # Fixed: Use relative template name

@app.post("/generate_meme")
async def generate_meme(request: Request):
    data = await request.json()
    topic = data.get("topic", "Tenglish memes")
    
    # Initialize pipeline
    pipeline = MemeGenerationPipeline(config)
    result = pipeline.run(topic)
    
    return {
        "emotion": result["emotion"],
        "upper_text": result["upper_text"],
        "lower_text": result["lower_text"],
        "image": result["image"]
    }

@app.post("/generate_meme")
async def generate_meme(request: Request):
    data = await request.json()
    topic = data.get("topic", "Tenglish memes")
    
    # Initialize pipeline
    pipeline = MemeGenerationPipeline(config)
    result = pipeline.run(topic)
    
    return {
        "emotion": result["emotion"],
        "upper_text": result["upper_text"],
        "lower_text": result["lower_text"],
        "image": result["image"]
    }
if __name__ == "__main__":
    import uvicorn
    print("Starting Tenglish Meme Generator...")
    uvicorn.run(app, host="0.0.0.0", port=8000)