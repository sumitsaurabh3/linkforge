from pydantic import BaseModel
from typing import Optional
from datetime import datetime
class URLRequest(BaseModel):
    url: str
    expires_at: Optional[datetime] = None