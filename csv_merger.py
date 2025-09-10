# csv_merger.py
import pandas as pd
from typing import Dict
import logging

logger = logging.getLogger(__name__)


class CSVMerger:
    """Ana birleştirme modülü"""
    
    def __init__(self, config, file_handler, duplicate_detector):
        self.config = config
        self.file_handler = file_handler
        self.duplicate_detector = duplicate_detector
    
    def merge_csvs(self) -> Dict[str, int]:
        """CSV dosyalarını birleştirir"""
        csv_files = self.file_handler.get_csv_files()
        
        if not csv_files:
            logger.error("Input klasöründe CSV dosyası bulunamadı!")
            return {"error": "No CSV files found"}
        
        logger.info(f"{len(csv_files)} CSV dosyası bulundu.")
        
        # İlk dosyayı oku
        merged_df = self.file_handler.read_csv(csv_files[0])
        stats = {
            "files_processed": 1,
            "total_rows_before": len(merged_df),
            "duplicates_removed": 0
        }
        
        # Diğer dosyaları birleştir
        for file_path in csv_files[1:]:
            df = self.file_handler.read_csv(file_path)
            merged_df = pd.concat([merged_df, df], ignore_index=True)
            stats["files_processed"] += 1
        
        stats["total_rows_after_merge"] = len(merged_df)
        
        # Duplikasyonları temizle
        merged_df, duplicates_removed = self.duplicate_detector.detect_duplicates(merged_df)
        stats["duplicates_removed"] = duplicates_removed
        stats["final_rows"] = len(merged_df)
        
        # Sonucu kaydet
        self.file_handler.save_csv(merged_df)
        
        return stats
    
    def print_stats(self, stats: Dict[str, int]):
        """İstatistikleri yazdırır"""
        if "error" in stats:
            print(f"Hata: {stats['error']}")
            return
        
        print("\nBirleştirme İstatistikleri:")
        print(f"İşlenen dosya sayısı: {stats['files_processed']}")
        print(f"Birleştirme öncesi toplam satır: {stats['total_rows_after_merge']}")
        print(f"Kaldırılan duplikasyon: {stats['duplicates_removed']}")
        print(f"Son satır sayısı: {stats['final_rows']}")
        print(f"Çıktı dosyası: output/{self.config.get('output_filename')}")

# =============================================================================
