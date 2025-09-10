# file_handler.py
import pandas as pd
import os
from pathlib import Path
from typing import List
import logging

logger = logging.getLogger(__name__)


class FileHandler:
    """Dosya işlemleri yöneticisi"""
    
    def __init__(self, config):
        self.config = config
        self._ensure_directories()
    
    def _ensure_directories(self):
        """Gerekli klasörleri oluşturur"""
        input_folder = self.config.get("input_folder")
        output_folder = self.config.get("output_folder")
        
        Path(input_folder).mkdir(exist_ok=True)
        Path(output_folder).mkdir(exist_ok=True)
    
    def get_csv_files(self) -> List[str]:
        """Input klasöründeki CSV dosyalarını listeler"""
        input_folder = self.config.get("input_folder")
        file_extension = self.config.get("file_extension")
        
        csv_files = []
        for file in Path(input_folder).glob(f"*{file_extension}"):
            csv_files.append(str(file))
        
        return sorted(csv_files)
    
    def read_csv(self, file_path: str) -> pd.DataFrame:
        """CSV dosyasını okur"""
        try:
            df = pd.read_csv(
                file_path,
                encoding=self.config.get("encoding"),
                sep=self.config.get("separator")
            )
            logger.info(f"Dosya okundu: {file_path} ({len(df)} satır)")
            return df
        except Exception as e:
            logger.error(f"Dosya okunamadı {file_path}: {e}")
            raise
    
    def save_csv(self, df: pd.DataFrame, filename: str = None):
        """CSV dosyasını kaydeder"""
        if filename is None:
            filename = self.config.get("output_filename")
        
        output_path = Path(self.config.get("output_folder")) / filename
        
        try:
            df.to_csv(
                output_path,
                encoding=self.config.get("encoding"),
                sep=self.config.get("separator"),
                index=False
            )
            logger.info(f"Dosya kaydedildi: {output_path} ({len(df)} satır)")
        except Exception as e:
            logger.error(f"Dosya kaydedilemedi {output_path}: {e}")
            raise

# =============================================================================