import os
import shutil
from typing import BinaryIO
from abc import ABC, abstractmethod
from app.core.config import settings

class StorageBackend(ABC):
    @abstractmethod
    def save_file(self, file_stream: BinaryIO, destination: str) -> str:
        pass
        
    @abstractmethod
    def get_file_stream(self, path: str) -> BinaryIO:
        pass
        
    @abstractmethod
    def delete_file(self, path: str) -> bool:
        pass

class LocalStorage(StorageBackend):
    def __init__(self, root_dir: str):
        self.root_dir = root_dir
        if not os.path.exists(self.root_dir):
            os.makedirs(self.root_dir, exist_ok=True)
            
    def _full_path(self, path: str) -> str:
        return os.path.join(self.root_dir, path)

    def save_file(self, file_stream: BinaryIO, destination: str) -> str:
        """
        Saves stream to disk. 'destination' is the relative path/filename.
        Returns the relative path.
        """
        full_path = self._full_path(destination)
        # Ensure directory exists if destination has subdirs
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        
        with open(full_path, "wb") as buffer:
            shutil.copyfileobj(file_stream, buffer)
            
        return destination

    def get_file_stream(self, path: str) -> BinaryIO:
        full_path = self._full_path(path)
        if not os.path.exists(full_path):
            raise FileNotFoundError(f"File {path} not found")
        return open(full_path, "rb")

    def delete_file(self, path: str) -> bool:
        full_path = self._full_path(path)
        if os.path.exists(full_path):
            os.remove(full_path)
            return True
        return False

# Singleton instance
storage = LocalStorage(root_dir=settings.UPLOAD_DIR)
