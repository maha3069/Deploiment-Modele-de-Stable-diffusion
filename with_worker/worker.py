from typing import Optional
import uuid

import dramatiq
from dramatiq.brokers.redis import RedisBroker
from dramatiq.middleware.middleware import Middleware
from with_worker.text_to_image import TextToImage

#Middelware Definition
class TextToImageMidllware(Middleware):
    def __init__(self)->None:
        super().__init__()
        self.text_to_image = TextToImage()
    
    def after_process_boot(self,broker):
        self.text_to_image.load_model()
        return super().after_process_boot(broker)

#Worker Congiguration
text_to_image_middleware = TextToImageMidllware()
redis_broker = RedisBroker(host="localhost") #we definie the broker technology here we use redis and sepecify the url
redis_broker.add_middleware(text_to_image_middleware)
dramatiq.set_broker(redis_broker) 

#task configuration 
@dramatiq.actor()
def generate_image_task(
    prompt:str,
    *,
    negative_prompt:Optional[str]=None,
    num_steps:int =50,
    callback_steps:int=10
):
    image = text_to_image_middleware.text_to_image.generate(
        prompt=prompt,
        negative_prompt=negative_prompt,
        num_steps=num_steps,
        callback_steps=callback_steps
    )
    image.save(f"{uuid.uuid4()}.png")


