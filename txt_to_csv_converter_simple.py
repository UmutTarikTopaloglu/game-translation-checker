import csv

input_file = "dataset/Kısmen_hatalı_yeni_27.txt"    # Girdi TXT dosyası
output_file = "dataset.csv"      # Çıkacak CSV

with open(input_file, "r", encoding="utf-8") as f_in, \
     open(output_file, "w", encoding="utf-8", newline="") as f_out:

    writer = csv.writer(f_out)
    writer.writerow(["english", "turkish", "score"])  # Başlık

    for line in f_in:
        line = line.strip()
        if not line or ":" not in line:
            continue  # boş satırları atla

        english, turkish = line.split(":", 1)
        english = english.strip()
        turkish = turkish.strip()

        # İngilizce cümleye nokta ekle (yoksa)
        if english and english[-1].isalnum():
            english += "."

        writer.writerow([english, turkish, "0.65"])

print("CSV dosyası oluşturuldu:", output_file)
