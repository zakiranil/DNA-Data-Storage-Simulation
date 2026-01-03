import sys

class DNAStorageSimulator:
    def __init__(self):
        self.binary_to_dna_map = {
            '00': 'A',
            '01': 'C',
            '10': 'G',
            '11': 'T'
        }
        self.dna_to_binary_map = {v: k for k, v in self.binary_to_dna_map.items()}

    def text_to_binary(self, text):
        binary_string = ""
        for char in text:
            ascii_val = ord(char)
            bin_val = format(ascii_val, '08b')
            binary_string += bin_val
        return binary_string

    def binary_to_text(self, binary_string):
        text = ""
        for i in range(0, len(binary_string), 8):
            byte = binary_string[i:i+8]
            ascii_val = int(byte, 2)
            text += chr(ascii_val)
        return text

    def encode(self, text):
        print(f"\n--- Kodlama Süreci Başladı ---")
        print(f"Girdi Metni: {text}")
        
        full_binary = self.text_to_binary(text)
        print(f"Binary Dönüşümü: {full_binary}")
        
        dna_sequence = ""
        for i in range(0, len(full_binary), 2):
            bit_pair = full_binary[i:i+2]
            if bit_pair in self.binary_to_dna_map:
                base = self.binary_to_dna_map[bit_pair]
                dna_sequence += base
            else:
                print(f"Hata: İşlenemeyen bit grubu '{bit_pair}'")
        
        print(f"DNA Çıktısı: {dna_sequence}")
        return dna_sequence

    def decode(self, dna_sequence):
        print(f"\n--- Çözme Süreci Başladı ---")
        dna_sequence = dna_sequence.upper()
        print(f"Girdi DNA: {dna_sequence}")
        
        full_binary = ""
        try:
            for base in dna_sequence:
                if base in self.dna_to_binary_map:
                    full_binary += self.dna_to_binary_map[base]
                else:
                    print(f"Hata: Geçersiz DNA bazı '{base}' tespit edildi.")
                    return None
        except Exception as e:
            print(f"Beklenmeyen bir hata: {e}")
            return None

        print(f"Binary Geri Dönüşümü: {full_binary}")
        
        try:
            decoded_text = self.binary_to_text(full_binary)
            print(f"Çözülen Metin: {decoded_text}")
            return decoded_text
        except Exception as e:
            print("Binary metne çevrilirken hata oluştu.")
            return None

def main():
    simulator = DNAStorageSimulator()
    
    while True:
        print("\n" + "="*40)
        print("🧬 DNA VERİ DEPOLAMA SİMÜLASYONU 🧬")
        print("="*40)
        print("[1] Şifrele (Metin -> DNA)")
        print("[2] Çöz (DNA -> Metin)")
        print("[3] Çıkış")
        
        secim = input("\nSeçiminiz (1/2/3): ")
        
        if secim == '1':
            user_input = input("Kodlanacak metni girin: ")
            simulator.encode(user_input)
            
        elif secim == '2':
            dna_input = input("Çözülecek DNA dizisini girin: ")
            simulator.decode(dna_input)
            
        elif secim == '3':
            print("Programdan çıkılıyor...")
            break
        else:
            print("Geçersiz seçim! Lütfen tekrar deneyin.")

if __name__ == "__main__":
    main()