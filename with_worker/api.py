from dramatiq import Message
from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel,UUID4
import asyncio
from with_worker.worker import generate_image_task
class Input(BaseModel):
    prompt:str
    negative_prompt: Optional[str] = None
    num_steps: int = 50
    callback_steps:int = 10
class Output(BaseModel):
    task_id :UUID4


app = FastAPI()
@app.post("/image",response_model=Output)
async def generate_image(input:Input)->Output:
    task:Message = generate_image_task.send(prompt=input.prompt,
    negative_prompt=input.negative_prompt,num_steps=input.num_steps,callback_steps=input.callback_steps)
    return(Output(task_id=task.message_id))



