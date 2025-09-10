# duplicate_detector.py
import pandas as pd
import hashlib
from typing import List, Tuple
import logging

logger = logging.getLogger(__name__)


class DuplicateDetector:
    """Duplikasyon tespit modülü"""
    
    def __init__(self, columns_to_compare: List[str]):
        self.columns_to_compare = columns_to_compare
    
    def _create_hash(self, row: pd.Series) -> str:
        """Karşılaştırma sütunları için hash oluşturur"""
        combined_text = ""
        for col in self.columns_to_compare:
            if col in row.index and pd.notna(row[col]):
                combined_text += str(row[col]).strip()
        
        return hashlib.md5(combined_text.encode('utf-8')).hexdigest()
    
    def detect_duplicates(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, int]:
        """Duplikasyonları tespit eder ve temizler"""
        original_count = len(df)
        
        # Boş değerleri kontrol et
        for col in self.columns_to_compare:
            if col not in df.columns:
                logger.warning(f"Sütun bulunamadı: {col}")
                continue
        
        # Hash değerlerini oluştur
        df['_hash'] = df.apply(self._create_hash, axis=1)
        
        # Duplikasyonları tespit et ve ilk kaydı tut
        df_unique = df.drop_duplicates(subset=['_hash'], keep='first')
        
        # Hash sütununu kaldır
        df_unique = df_unique.drop(columns=['_hash'])
        
        removed_count = original_count - len(df_unique)
        
        logger.info(f"Duplikasyon tespiti tamamlandı. {removed_count} duplikasyon kaldırıldı.")
        
        return df_unique, removed_count

# =============================================================================
