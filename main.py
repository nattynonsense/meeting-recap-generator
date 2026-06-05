from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class RecapRequest(BaseModel):
    meeting_id: str
    notes: str

@app.post("/recap")
def generate_recap(request: RecapRequest):
    # Simple summary logic
    summary = request.notes[:150] + "..." if len(request.notes) > 150 else request.notes
    return {
        "meeting_id": request.meeting_id,
        "summary": summary,
        "message": "Recap generated successfully"
    }