"""
mini-playlist SPEC test senaryolari
Ogrenci: Kamil Efe Aygör (251478093)
Proje: mini-playlist
"""
import subprocess
import os
import shutil

# --- Yardimci Fonksiyon ---
def run_cmd(args):
    """Komutu calistir, ekrana basilan yaziyi (stdout) dondur."""
    result = subprocess.run(
        ["python", "miniplaylist.py"] + args,
        capture_output=True,
        text=True
    )
    return result.stdout.strip()

def setup_function():
    """Her testten once temiz baslangic yapmak icin klasoru siler."""
    if os.path.exists(".miniplaylist"):
        shutil.rmtree(".miniplaylist")

# --- init testleri ---
def test_init_creates_directory():
    run_cmd(["init"])
    assert os.path.exists(".miniplaylist"), ".miniplaylist dizini olusturulmali"

def test_init_already_exists():
    run_cmd(["init"])
    output = run_cmd(["init"])
    assert "Already initialized" in output

# --- create testleri ---
def test_create_playlist():
    run_cmd(["init"])
    output = run_cmd(["create", "Samsun Yolculugu"])
    assert "Playlist 'Samsun Yolculugu' created." in output
    assert os.path.exists(".miniplaylist/Samsun Yolculugu.dat")

def test_create_playlist_already_exists():
    run_cmd(["init"])
    run_cmd(["create", "Yol Sarkilari"])
    output = run_cmd(["create", "Yol Sarkilari"])
    assert "Playlist already exists." in output

# --- add testleri ---
def test_add_song_to_playlist():
    run_cmd(["init"])
    run_cmd(["create", "Rock Listesi"])
    output = run_cmd(["add", "Rock Listesi", "Bohemian Rhapsody"])
    assert "Added 'Bohemian Rhapsody' to 'Rock Listesi'." in output

def test_add_song_to_missing_playlist():
    run_cmd(["init"])
    output = run_cmd(["add", "Olmayan Liste", "Sarki"])
    assert "Playlist not found." in output

def test_add_duplicate_song():
    run_cmd(["init"])
    run_cmd(["create", "Yol Sarkilari"])
    run_cmd(["add", "Yol Sarkilari", "Gurbette Sevgilim"])
    output = run_cmd(["add", "Yol Sarkilari", "Gurbette Sevgilim"])
    assert "already exists" in output

# --- show testleri ---
def test_show_empty_playlist():
    run_cmd(["init"])
    run_cmd(["create", "Bos Liste"])
    output = run_cmd(["show", "Bos Liste"])
    assert "Playlist is empty." in output

def test_show_songs_in_playlist():
    run_cmd(["init"])
    run_cmd(["create", "Pop Listesi"])
    run_cmd(["add", "Pop Listesi", "Sonsuz Ol"])
    output = run_cmd(["show", "Pop Listesi"])
    assert "Sonsuz Ol" in output

# --- delete testleri ---
def test_delete_removes_song():
    run_cmd(["init"])
    run_cmd(["create", "Karisik"])
    run_cmd(["add", "Karisik", "Silinecek Sarki"])
    output = run_cmd(["delete", "Karisik", "1"])
    assert "Deleted song #1 from 'Karisik'." in output

# --- genel hata testleri ---
def test_command_before_init():
    output = run_cmd(["create", "Yeni Liste"])
    assert "Not initialized." in output

def test_unknown_command():
    run_cmd(["init"])
    output = run_cmd(["rastgele_komut"])
    assert "Unknown command" in output