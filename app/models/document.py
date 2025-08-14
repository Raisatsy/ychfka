from pydantic import BaseModel

class WebDocument(BaseModel):
    content: str
    metadata: dict[str, str]