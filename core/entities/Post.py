from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Post:
    id: int
    content: str
    file_paths: Optional[List[str]] = None 
