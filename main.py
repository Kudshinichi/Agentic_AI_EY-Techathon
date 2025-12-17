from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from agents.orchestrator import run_orchestration
import uvicorn
import tempfile
import os

app = FastAPI()

# Allow frontend HTML to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/run-pipeline")
async def run_pipeline(
    file: UploadFile = File(...),
    due_date: str = Form(...),
    contract_value: float = Form(0)
):
    # Save uploaded PDF temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(await file.read())
        rfp_path = tmp.name

    # Run multi-agent orchestration
    result = run_orchestration(
        pdf_path=rfp_path,
        due_date=due_date,
        contract_value=contract_value
    )

    # Remove temp file
    os.remove(rfp_path)

    return result


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
