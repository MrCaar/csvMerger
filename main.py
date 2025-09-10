# main.py
import logging
from config import Config
from file_handler import FileHandler
from duplicate_detector import DuplicateDetector
from csv_merger import CSVMerger

# Logging konfigürasyonu
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


def main():
    """Ana fonksiyon"""
    print("CSV Birleştirme Programı başlatılıyor...")
    
    # Modülleri yükle
    config = Config()
    file_handler = FileHandler(config)
    duplicate_detector = DuplicateDetector(config.get("columns_to_compare"))
    merger = CSVMerger(config, file_handler, duplicate_detector)
    
    # Birleştirme işlemini çalıştır
    stats = merger.merge_csvs()
    merger.print_stats(stats)
    
    print("Program tamamlandı.")


if __name__ == "__main__":
    main()