import pandas as pd
import re

def txt_to_csv_basic(txt_file_path, csv_file_path, separator=':'):
    """
    Basit TXT'den CSV'ye dönüşüm
    Format: english sentence: turkish sentence
    """
    try:
        with open(txt_file_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        
        data = []
        
        for line_num, line in enumerate(lines, 1):
            # Boş satırları atla
            line = line.strip()
            if not line:
                continue
            
            # Ayırıcıya göre böl
            if separator in line:
                parts = line.split(separator, 1)  # Sadece ilk ayırıcıya göre böl
                english = parts[0].strip()
                turkish = parts[1].strip() if len(parts) > 1 else ""
                
                # Geçerli cümleleri kontrol et
                if english and turkish:
                    data.append({
                        'english': english,
                        'turkish': turkish,
                        'score': 1.0  # Paralel çeviri olduğunu varsay
                    })
                else:
                    print(f"Uyarı: Satır {line_num} eksik veri içeriyor: {line}")
            else:
                print(f"Uyarı: Satır {line_num}'de ayırıcı bulunamadı: {line}")
        
        # DataFrame oluştur
        df = pd.DataFrame(data)
        
        # CSV'ye kaydet
        df.to_csv(csv_file_path, index=False, encoding='utf-8')
        
        print(f"Başarıyla dönüştürüldü!")
        print(f"İşlenen satır: {len(lines)}")
        print(f"Başarılı kayıt: {len(df)}")
        print(f"CSV kaydedildi: {csv_file_path}")
        
        return df
        
    except Exception as e:
        print(f"Hata oluştu: {e}")
        return None

# Kullanım
txt_to_csv_basic('dataset/game_sentences_fixed.txt', 'sentences.csv')