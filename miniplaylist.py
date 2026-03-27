"""
mini-playlist v1 — Basitlestirilmis implementasyon
Ogrenci: Kamil Efe Aygör (251478093)

--- V1 Görev Listesi ---
1. Görev: 'show' komutunu while döngüsü ile implemente et (dosyadan satır satır okuma).
2. Görev: Dosya boşsa kullanıcıya "Playlist is empty." uyarısı ver.
3. Görev: Aranan liste dosyası yoksa "Playlist not found." hatası ver.

--- V0 -> V1 Değişiklik Özeti ---
V0 sürümünde sadece klasör ve dosya oluşturabiliyorduk (init, create).
V1 sürümünde while döngüsü ve readline() fonksiyonu kullanılarak, dosyaya kaydedilmiş
şarkıları satır satır okuma ve ekranda listeleme (show) özelliği eklendi.
"""
import sys
import os


def initialize():
    """Ana miniplaylist dizinini olusturur."""
    if os.path.exists(".miniplaylist"):
        return "Already initialized"

    os.mkdir(".miniplaylist")
    return "Initialized empty playlist manager in .miniplaylist/"


def create_playlist(playlist_name):
    """Kullanicinin belirledigi isimde yeni bir calma listesi dosyasi (.dat) olusturur."""
    if not os.path.exists(".miniplaylist"):
        return "Not initialized."

    file_path = ".miniplaylist/" + playlist_name + ".dat"

    if os.path.exists(file_path):
        return "Playlist already exists."

    f = open(file_path, "w")
    f.close()
    return "Playlist '" + playlist_name + "' created."


def show_playlist(playlist_name):
    """Belirtilen calma listesindeki sarkilari while dongusu ile okur ve gosterir."""
    if not os.path.exists(".miniplaylist"):
        return "Not initialized."

    file_path = ".miniplaylist/" + playlist_name + ".dat"

    # Eger boyle bir dosya hic yaratilmadiysa hata ver
    if not os.path.exists(file_path):
        return "Playlist not found."

    f = open(file_path, "r")
    line = f.readline()  # Dosyadan ilk satiri okuyoruz

    # Eger okudugumuz ilk satir bossa, dosyanin ici tamamen bostur
    if not line:
        f.close()
        return "Playlist is empty."

    result = ""  # Ekrana basilacak yazilari bu metinde toplayacagiz

    # Satir bos olana kadar (yani dosya bitene kadar) donguyu calistir
    while line != "":
        # Satirimiz su formatta: 1|Shape of You|2026-03-26
        # Liste ([]) kullanmamak icin string parcalama (slicing) yapiyoruz.
        # split() komutu liste urettigi icin onu kullanmadik, find() ile cizgileri bulduk:
        first_pipe = line.find("|")
        second_pipe = line.find("|", first_pipe + 1)

        if first_pipe != -1 and second_pipe != -1:
            song_id = line[:first_pipe]
            title = line[first_pipe + 1:second_pipe]
            date_str = line[second_pipe + 1:].strip()  # Sondaki gizli alt satira gecme karakterini (\n) siler

            # Buldugumuz verileri birlestirip sonuc metnine ekliyoruz
            result = result + "[" + song_id + "] " + title + " (" + date_str + ")\n"

        line = f.readline()  # Dongunun donmesi icin bir sonraki satiri oku

    f.close()
    return result.strip()  # En sondaki fazladan boslugu silip metni geri dondur


def show_not_implemented(command_name):
    """Henuz hazir olmayan komutlar cagirildiginda gosterilecek standart uyari mesaji."""
    return "Command '" + command_name + "' will be implemented in future weeks."


# --- Ana Program ---
if len(sys.argv) < 2:
    print("Usage: python miniplaylist.py <command> [args]")
elif sys.argv[1] == "init":
    print(initialize())
elif sys.argv[1] == "create":
    if len(sys.argv) < 3:
        print("Usage: python miniplaylist.py create <playlist_name>")
    else:
        print(create_playlist(sys.argv[2]))
elif sys.argv[1] == "add":
    print(show_not_implemented("add"))
elif sys.argv[1] == "show":
    if len(sys.argv) < 3:
        print("Usage: python miniplaylist.py show <playlist_name>")
    else:
        print(show_playlist(sys.argv[2]))
elif sys.argv[1] == "delete":
    print(show_not_implemented("delete"))
else:
    print("Unknown command: " + sys.argv[1])