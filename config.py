# config.py
import json
import os
import logging

logger = logging.getLogger(__name__)


class Config:
    """Konfigürasyon yöneticisi"""
    
    def __init__(self, config_file: str = "config.json"):
        self.config_file = config_file
        self.config = self._load_config()
    
    def _load_config(self) -> dict:
        """Config dosyasını yükler, yoksa varsayılan oluşturur"""
        default_config = {
            "columns_to_compare": ["a", "b"],  # Karşılaştırılacak sütunlar
            "input_folder": "input",
            "output_folder": "output", 
            "output_filename": "merged_data.csv",
            "encoding": "utf-8",
            "separator": ",",
            "file_extension": ".csv"
        }
        
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    # Eksik anahtarları varsayılanlarla doldur
                    for key, value in default_config.items():
                        if key not in config:
                            config[key] = value
                    return config
            except (json.JSONDecodeError, IOError) as e:
                logger.warning(f"Config dosyası okunamadı: {e}. Varsayılan ayarlar kullanılıyor.")
                return default_config
        else:
            # Config dosyası oluştur
            self._save_config(default_config)
            logger.info(f"Config dosyası oluşturuldu: {self.config_file}")
            return default_config
    
    def _save_config(self, config: dict):
        """Config dosyasını kaydeder"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
    
    def get(self, key: str, default=None):
        """Config değerini getirir"""
        return self.config.get(key, default)
    
    def update(self, key: str, value):
        """Config değerini günceller"""
        self.config[key] = value
        self._save_config(self.config)

# =============================================================================