from fastapi import APIRouter, BackgroundTasks
import time

router = APIRouter()

def write_log(message: str):
    time.sleep(3)
    with open("log.txt", "a") as f:
        f.write(message + "\n")

@router.post("/notify")
def notify(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(
        write_log,
        f"Notification sent to {email}"
    )
    return {"message": "Request received, background task started"}
