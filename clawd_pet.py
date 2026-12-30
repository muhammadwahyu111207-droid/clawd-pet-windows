import array
import ctypes
import io
import json
import math
import os
import random
import struct
import subprocess
import sys
import tempfile
import threading
import time
import tkinter as tk
import wave
import winsound
import pixel_ui

BUBBLE_THEMES = {
    "bos": ("#ff6b93", "#a62c67", "#ffadc4", "#260b18"),
    "kurir": ("#9ef06c", "#2e9e4c", "#d1faaf", "#102418"),
    "itb": ("#1d4f60", "#f0c850", "#2f6e82", "#fff6d1"),
    "itb2": ("#1d4f60", "#7dd3fc", "#286578", "#e0f2fe"),
    "itb3": ("#1d4f60", "#fb923c", "#286578", "#ffedd5"),
    "bakso": ("#8be0ff", "#2b7cb3", "#c6f1ff", "#0f2336"),
    "bodyguard": ("#2b3140", "#8a96b0", "#4b556e", "#f1f5f9"),
    "ucup": ("#f4f6f9", "#1e2430", "#d4dce6", "#16181e"),
    "kekar": ("#ffd166", "#b5651d", "#ffe8a3", "#2b1908"),
    "barista": ("#f3e1c7", "#7c4f2a", "#fff5e6", "#2e1a0e"),
    "mc": ("#c9a8ff", "#6c3fd1", "#e3d1ff", "#1f1433"),
    "proklamator": ("#fff8eb", "#b83227", "#ffffff", "#1f1a14"),
    "reza": ("#fff5f5", "#c0392b", "#ffffff", "#241111"),
    "ladesh": ("#e0f4ff", "#1e6fa8", "#ffffff", "#0f2336"),
    "jotaro": ("#2b1b4d", "#9ad9ff", "#5d3ea8", "#fff6d1"),
    "dio": ("#f5d042", "#1a1a1f", "#ffef96", "#1a1510"),
}

PEER_DIR = os.path.join(tempfile.gettempdir(), "clawd_pet_peers")
VOL_FILE = os.path.join(PEER_DIR, "volume.conf")
AUDIO_LOCK_FILE = os.path.join(PEER_DIR, "audio.lock")
ITB_SFX_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "itb_tante.wav")
REZA_GILA_SFX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reza_gila.wav")
REZA_5K_SFX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reza_5k.wav")
JOTARO_SFX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jotaro_zawarudo.wav")
DIO_CLASH_SFX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dio_clash.wav")
DIO_TS_SFX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dio_zawarudo.wav")
FX_PUNCH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fx_punch.wav")
FX_KNIVES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fx_knives.wav")
FX_CHECKMATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fx_checkmate.wav")
FX_BARRAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fx_barrage.wav")
FX_BARRAGE2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fx_barrage2.wav")
FX_WRYYY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fx_wryyy.wav")
FX_ROLLER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fx_roller.wav")
FX_ROLLER_MUDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fx_roller_muda.wav")
FX_FINAL_ORA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fx_final_ora.wav")
FX_FINISH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fx_finish.wav")
PIDATO_FULL_WAV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pidato_full.wav")
PIDATO_SUBTITLES = [
    (0.0, "Saudara-saudara..."),
    (3.6, "Utang!"),
    (5.8, "Hei antek-antek asing!"),
    (9.0, "Hidup Jokowi!"),
    (12.6, "Mas Anis, Mas Anis."),
    (14.8, "Sorry ye!"),
    (19.2, "MBG! MBG!"),
]
ITB_ROLES = ("itb", "itb2", "itb3")
TRANS = "#ff00fe"
RATE = 22050
VOLUME_LEVELS = [("Bisu (0%)", 0.0), ("Pelan (25%)", 0.25), ("Sedang (50%)", 0.5), ("Kencang (75%)", 0.75), ("Penuh (100%)", 1.0)]

# role_id: (label, default_pal_idx, walk_speed_mult)
ROLES = {
    "bos": ("Presiden", 9, 1.0),          # Gemoy safari khaki + peci tinggi + 4 saku + sepatu hitam
    "bakso": ("Tukang Bakso", 3, 0.9),    # Gerobak + Mangkok berasap
    "bodyguard": ("Paspampres", 6, 1.35), # Jas hitam + dasi merah + kacamata hitam (selalu jaga Presiden)
    "ucup": ("Mayor Ucup", 9, 1.35),      # Kemeja putih + celana & sepatu hitam + jam tangan (selalu di samping Presiden)
    "kekar": ("Clawd Kekar", 1, 1.0),     # Bahu lebar berotot + barbel
    "kurir": ("Kurir MBG", 2, 1.45),      # Jaket & helm hijau + kotak MBG
    "barista": ("Barista", 5, 1.0),       # Celemek cokelat + kopi berasap
    "mc": ("MC Acara", 4, 1.1),           # Jas rapi + mic genggam
    "itb": ("Anak ITB", 8, 1.1),          # Almet teal tua khas ITB + lambang emas + kancing emas
    "itb2": ("ITB Arsi", 8, 1.1),         # Almet ITB + rambut cokelat + kacamata + tabung gambar
    "itb3": ("ITB Hima", 8, 1.1),         # Almet ITB + topi kampus + headphone + lanyard ID
    "proklamator": ("Proklamator", 7, 0.95),  # Jas putih + peci + kacamata bulat
    "reza": ("Reza", 7, 1.05),            # Streamer gondrong keriting + kacamata + kaos putih
    "ladesh": ("Ladesh", 7, 1.05),        # Streamer cepol/man-bun + kacamata + galon biru
    "jotaro": ("Jotaro", 9, 0.95),        # Jotaro + Star Platinum (Time Stop 10 detik!)
    "dio": ("DIO", 9, 0.95),              # DIO + The World (Battle vs Jotaro!)
}
ROLE_ORDER = list(ROLES.keys())

PALETTES = [
    ("Safari Keren", "#d6be96", "#1f1a14"),
    ("Claude", "#d97757", "#1a1a1a"),
    ("Mint", "#4fbf98", "#12241d"),
    ("Biru Langit", "#4fa8e8", "#0e1c29"),
    ("Pink", "#ee85ae", "#2a1220"),
    ("Emas", "#e8b84f", "#2a2012"),
    ("Malam", "#3b4a73", "#dde3f0"),
    ("Putih Gading", "#f0e8da", "#1a1a1a"),
    ("Almet ITB", "#d6be96", "#1a1a1a"),
    ("Wajah Hangat", "#e3b794", "#1f1a14"),
]

SIZES = [("Kecil", 4), ("Sedang", 5), ("Besar", 6), ("Jumbo", 8)]

# Paired dialogues with distinct personalities (role_a, role_b, line_a, line_b, part_a, part_b)
DIALOGUE_PAIRS = [
    ("bakso", "*", "Laper gak? Bakso nih", "Mau satu bang, pedes ya", "bowl", "heart"),
    ("bakso", "*", "Kuahnya masih panas nih", "Oke bang, tambah mie ya", "bowl", "star"),
    ("*", "bakso", "Bang, bakso satu dong", "Siap, bentar ya", "star", "bowl"),
    ("bakso", "kekar", "Mau bakso urat gak?", "Boleh bang, biar kuat", "bowl", "star"),
    ("bodyguard", "bos", "Siap Pak Presiden, aman!", "Sip, makasih ya", "shield", "star"),
    ("ucup", "bos", "Siap Pak, jadwal aman.", "Bagus, lanjutkan Ucup!", "shield", "star"),
    ("bos", "ucup", "Ucup, sini bentar.", "Siap Pak Presiden!", "star", "shield"),
    ("ucup", "bodyguard", "Area depan steril?", "Aman komandan!", "shield", "shield"),
    ("bodyguard", "ucup", "Sisi kanan aman Mayor.", "Mantap, tetap siaga.", "shield", "star"),
    ("bodyguard", "*", "Jangan terlalu dekat dengan Pak Presiden ya", "Eh iya bang, maaf", "shield", "spark"),
    ("ucup", "*", "Beri jalan dulu ya, Pak Presiden lewat.", "Siap Mayor!", "shield", "heart"),
    ("kurir", "*", "Paket MBG sampe nih", "Makasih bang, pas banget", "box", "heart"),
    ("kurir", "itb", "Nih MBG buat kamu", "Wah makasih banyak bang", "box", "heart"),
    ("barista", "*", "Mau es apa panas?", "Es aja biar seger", "cup", "heart"),
    ("barista", "itb", "Ngopi dulu gak biar melek?", "Boleh banget, lagi ngantuk", "cup", "star"),
    ("kekar", "*", "Ayo olahraga bentar yuk", "Nanti dulu deh, cape", "star", "drop"),
    ("kekar", "bakso", "Dagingnya banyak gak bang?", "Banyak dong, tenang aja", "star", "bowl"),
    ("itb", "*", "Tugas udah kelar belum?", "Belum nih, masih ribet", "book", "star"),
    ("itb", "bos", "Lagi nugas nih pak", "Semangat ya, pasti kelar", "book", "star"),
    ("itb", "proklamator", "Masih lanjut belajar nih pak", "Bagus, jangan males ya", "book", "heart"),
    ("mc", "bos", "Udah siap mulai pak?", "Udah, gas aja", "note", "star"),
    ("mc", "*", "Kumpul bentar yuk", "Oke, ada apaan nih?", "note", "star"),
    ("proklamator", "*", "Jangan males belajar ya", "Siap pak, lanjut terus", "star", "heart"),
    ("bos", "*", "Udah makan belum?", "Udah dong, kenyang", "star", "heart"),
    ("bos", "itb", "Gimana kuliahnya aman?", "Aman pak, dikit lagi kelar", "star", "book"),
    ("*", "*", "Lagi ngapain nih?", "Santai aja, kamu gimana?", "spark", "star"),
    ("*", "*", "Oke gas yuk!", "Gass, ayo!", "star", "heart"),
    ("reza", "ladesh", "Gila kamu!", "Kamu yang gila!", "spark", "galon"),
    ("ladesh", "reza", "Ada yang donate 5K nih", "Lah parah banget haha", "star", "spark"),
    ("reza", "ladesh", "Abis ini ngopi yuk", "Gas, sekalian istirahat", "cup", "galon"),
    ("ladesh", "reza", "Galonnya aman kan?", "Aman, jangan dilempar ya", "galon", "spark"),
    ("reza", "*", "Lagi live nih, mampir yuk", "Oke, nanti nonton deh", "star", "heart"),
    ("ladesh", "*", "Jangan pelit donate ya", "Haha iya, traktir bakso aja", "spark", "bowl"),
    ("jotaro", "*", "Yare yare daze...", "Waduh serem banget bang", "star", "drop"),
    ("*", "jotaro", "Stand kamu keren banget!", "Hmm. Makasih.", "star", "spark"),
    ("jotaro", "itb", "Tugas susah ya?", "Iya bang, bisa dibekuin gak?", "star", "book"),
    ("jotaro", "bos", "Santai pak, situasi aman.", "Mantap, lanjutkan!", "star", "heart"),
    ("dio", "jotaro", "Oh? Kamu mendekatiku?", "Aku gak bisa ngehajar tanpa mendekat.", "spark", "star"),
    ("jotaro", "dio", "Yare yare... DIO.", "Kono DIO da! WRYYYY!", "star", "spark"),
    ("dio", "*", "Hmph! Manusia lemah.", "Santai aja bang, ngopi dulu.", "spark", "cup"),
    ("*", "dio", "Waduh, aura kuning serem!", "Tentu saja, aku DIO.", "drop", "star"),
]

PHRASES = {
    "hello": {
        "bos": ["Halo semua!", "Oke gas, mulai yuk"],
        "bakso": ["Bakso... bakso...", "Mampir dulu yuk"],
        "bodyguard": ["Paspampres siap!", "Area aman, Pak."],
        "ucup": ["Siap Pak Presiden!", "Mayor Ucup siap siaga."],
        "kekar": ["Halo bro, latihan yuk", "Gas olahraga!"],
        "kurir": ["Paket sampe nih", "Permisi, MBG datang"],
        "barista": ["Ngopi dulu yuk", "Lagi mau kopi apa?"],
        "mc": ["Halo guys!", "Ramein yuk"],
        "itb": ["Aku anak ITB", "Lagi nugas nih"],
        "proklamator": ["Merdeka guys!", "Semangat terus ya"],
        "reza": ["Halo, Ladesh mana?", "Lagi live nih"],
        "ladesh": ["Reza mana ya?", "Galon aman kok"],
        "jotaro": ["Yare yare daze...", "Star Platinum, siap."],
        "dio": ["Kono DIO da!", "WRYYYYY!"],
    },
    "tap": {
        "bos": ["Hei antek-antek asing!", "Oke gas!", "Jangan omon-omon aja", "MBG mantap nih"],
        "bakso": ["Mau pake sambal gak?", "Tambah mie ya?", "Masih panas kok"],
        "bodyguard": ["Siap, aman!", "Jaga jarak ya", "Paspampres siaga."],
        "ucup": ["Siap Pak!", "Aman terkendali.", "Cek jadwal dulu."],
        "kekar": ["Satu set lagi!", "Ayo ikut push-up", "Jangan lemes dong"],
        "kurir": ["Bintang 5 ya", "Sesuai titik kok", "Hati-hati ya"],
        "barista": ["Mau es apa panas?", "Manisnya biasa aja?", "Enak kan baunya"],
        "mc": ["Tepuk tangan dong", "Seru banget nih", "Lanjut terus ya"],
        "itb": ["Aku anak ITB", "Pusing revisi nih", "Banyak banget tugas"],
        "proklamator": ["Merdeka!", "Tetap semangat ya", "Jangan menyerah"],
        "reza": ["Donate 5K doang nih?", "Lagi rame nih live"],
        "ladesh": ["Kamu yang gila!", "Awas galon nih"],
        "jotaro": ["Yare yare daze.", "Ora ora ora!"],
        "dio": ["MUDA MUDA MUDA!", "Kono DIO da!"],
    },
    "speech": {
        "bos": [
            "Halo semuanya!",
            "Jangan omon-omon aja",
            "MBG itu bermanfaat",
            "Oke gas, lanjut!",
        ],
        "proklamator": [
            "Merdeka semuanya!",
            "Jangan males belajar ya",
            "Tetap rukun ya guys",
        ],
        "mc": [
            "Guys, kumpul bentar yuk",
            "Tepuk tangan dulu dong",
        ],
        "itb": ["Tugas udah kelar belum?", "Nugas bareng yuk"],
        "bakso": ["Bakso masih banyak nih", "Siapa mau bakso?"],
        "bodyguard": ["Jangan ribut ya", "Aman kok di sini"],
        "kekar": ["Jangan lupa olahraga ya", "Ayo sehat bareng"],
        "kurir": ["MBG baru sampe nih", "Cek pesanannya ya"],
        "barista": ["Rehat ngopi dulu yuk", "Jangan lupa istirahat"],
        "reza": ["Guys, mampir live ya", "Ada yang donate 5K nih"],
        "ladesh": ["Yang nonton jangan diem aja", "Minum air putih ya"],
        "jotaro": ["Yare yare daze.", "Dengarin sebentar."],
        "dio": ["Dengar semua! Akulah DIO!", "Hmph! Perhatikan!"],
    },
    "dance": [
        "Oke gas, joget yuk!",
        "Ayo goyang dikit",
        "Biar gak bosen",
        "Asik banget nih",
    ],
    "cheer": {
        "bodyguard": ["Siap, aman!", "Mantap Pak Presiden!"],
        "ucup": ["Siap Pak!", "Terbaik Pak Presiden!"],
        "mc": ["Keren banget!", "Rame nih!"],
        "itb": ["Nah setuju banget", "Mantap nih"],
        "bakso": ["Abis ini makan bakso ya", "Sip mantap"],
        "kekar": ["Keren bro!", "Gas terus!"],
        "kurir": ["Mantap banget!", "Lancar ya"],
        "barista": ["Asik banget", "Kopi dulu abis ini"],
        "proklamator": ["Bagus, lanjutkan!", "Semangat ya"],
        "bos": ["Bagus!", "Mantap sekali!"],
        "reza": ["Wah seru nih", "Bakal rame nih"],
        "ladesh": ["Mantap banget!", "Gas terus"],
        "jotaro": ["Hmm. Lumayan.", "Yare yare..."],
        "dio": ["Hmph. Boleh juga.", "WRYYYY!"],
    },
    "bump": {
        "bodyguard": ["Eh santai, jaga jarak ya", "Hati-hati ya"],
        "ucup": ["Maaf, beri jalan ya", "Tetap tertib ya"],
        "bakso": ["Awas kuahnya panas", "Hampir tumpah nih"],
        "kurir": ["Waduh hampir jatuh", "Permisi ya"],
        "kekar": ["Ups maaf bro", "Aman kok"],
        "itb": ["Eh maaf gak liat", "Aduh kaget"],
        "default": ["Eh maaf!", "Waduh nyenggol", "Awas lewat ya"],
    },
    "drag": {
        "bodyguard": ["Eh mau ke mana?", "Tugas jaga nih!"],
        "ucup": ["Bentar, Pak Presiden di mana?", "Hati-hati ya!"],
        "bakso": ["Eh gerobakku!", "Awas tumpah nih"],
        "kurir": ["Woi salah titik nih", "Hati-hati dong"],
        "itb": ["Eh lagi nugas nih", "Bentar belum di-save"],
        "default": ["Eh mau ke mana?", "Pelan-pelan ya"],
    },
    "throw": {
        "bodyguard": ["Waduh tinggi amat!", "Awas jatuh!"],
        "kurir": ["Kirim kilat!", "Meluncur!"],
        "kekar": ["Asik melayang!", "Gaaas!"],
        "default": ["Weeee!", "Oke gaaas!"],
    },
    "charge": {
        "itb": ["Lumayan bisa ngecas", "Oke lanjut nugas"],
        "bodyguard": ["Aman, lagi ngecas", "Daya masuk"],
        "ucup": ["HP penuh, siap tugas", "Daya masuk"],
        "default": ["Asik lagi ngecas", "Daya masuk nih"],
    },
    "unplug": {
        "itb": ["Yah dicabut, save dulu", "Aduh baterainya"],
        "bodyguard": ["Cas dicabut ya", "Hemat daya nih"],
        "ucup": ["Siap gerak, cas dicabut", "Baterai aman"],
        "default": ["Eh dicabut ya?", "Oke hemat daya"],
    },
    "peek": {
        "itb": ["Lagi ngapain?", "Jangan lupa istirahat"],
        "bodyguard": ["Area aman gak nih?", "Paspampres cek sekitar"],
        "ucup": ["Siap, situasi terpantau", "Pak Presiden aman?"],
        "bakso": ["Laper gak? Bakso nih", "Mampir bentar yuk"],
        "default": ["Lagi ngapain?", "Halo bentar ya"],
    },
    "action": {
        "bakso": ["Bakso... bakso...", "Mampir yuk"],
        "kekar": ["Satu... dua... gas!", "Latihan bentar ya"],
        "kurir": ["Otw anter MBG", "Bentar ya, di jalan"],
        "barista": ["Bikin kopi dulu ya", "Wanginya enak nih"],
        "itb": ["Lagi ngebut tugas", "Pusing nih bro"],
        "bodyguard": ["Sterilkan area sekitar!", "Siaga penuh!"],
        "ucup": ["Siap dampingi Pak Presiden!", "Cek kondisi sekitar"],
        "mc": ["Halo semuanya!", "Ramein yuk"],
        "bos": ["Udah makan belum?", "Semangat ya"],
        "proklamator": ["Merdeka!", "Semangat terus ya"],
        "reza": ["Donate 5K doang nih?", "Lagi live nih"],
        "ladesh": ["Kamu yang gila!", "Awas galon nih"],
        "jotaro": ["ZA WARUDO!", "Yare yare daze..."],
        "dio": ["ZA WARUDO!", "MUDA MUDA!"],
    },
}

PATTERNS = {
    "star": ["..X..", ".XXX.", "XXXXX", ".XXX.", "X...X"],
    "heart": [".XX.XX.", "XXXXXXX", "XXXXXXX", ".XXXXX.", "..XXX..", "...X..."],
    "bolt": ["..XX", ".XX.", "XXXX", ".XX.", "XX.."],
    "note": ["...XX", "...X.", "...X.", "XX.X.", "XX..."],
    "spark": ["..X..", "..X..", "XX.XX", "..X..", "..X.."],
    "drop": ["..X..", "..X..", ".XXX.", "XXXXX", ".XXX."],
    "bowl": [".X.X.", ".....", "XXXXX", ".XXX."],
    "cup": [".X.X.", "XXXX.", "XXXX.", "XXX.."],
    "box": ["XXXXX", "X.X.X", "XXXXX", "XXXXX"],
    "book": ["XXXX.", "X..X.", "X..X.", "XXXX."],
    "shield": ["XXXXX", "XXXXX", ".XXX.", "..X.."],
    "confetti": ["X.X", ".X.", "X.X"],
    "galon": [".XXXX.", "X.XX.X", "X.XX.X", "XXXXXX", "XXXXXX", ".XXXX."],
    "knife": ["XXXXX", ".XXXX", "..XX."],
    "gogo": ["XXXX.", "...X.", ".XXX.", "X..X.", "XXXX."],
    "slash": ["....X", "...X.", "..X..", ".X...", "X...."],
}
PAT_COLORS = {
    "star": "#ffd76b",
    "heart": "#ff5c7a",
    "bolt": "#ffe04d",
    "note": "#b98aee",
    "spark": "#ffd24d",
    "drop": "#7fb6e8",
    "bowl": "#ff8a5b",
    "cup": "#b8845c",
    "box": "#4cd17e",
    "book": "#62a8ff",
    "shield": "#9ad1ff",
    "confetti": "#ff6bb5",
    "galon": "#5ec4ff",
    "knife": "#dce4f0",
    "gogo": "#d946ef",
    "slash": "#ffffff",
}
CONFETTI_COLORS = ["#ff5c7a", "#ffd76b", "#4cd17e", "#4fa8e8", "#b98aee", "#ffffff"]


class SYSTEM_POWER_STATUS(ctypes.Structure):
    _fields_ = [
        ("ACLineStatus", ctypes.c_byte),
        ("BatteryFlag", ctypes.c_byte),
        ("BatteryLifePercent", ctypes.c_byte),
        ("SystemStatusFlag", ctypes.c_byte),
        ("BatteryLifeTime", ctypes.c_ulong),
        ("BatteryFullLifeTime", ctypes.c_ulong),
    ]


class RECT(ctypes.Structure):
    _fields_ = [
        ("left", ctypes.c_long),
        ("top", ctypes.c_long),
        ("right", ctypes.c_long),
        ("bottom", ctypes.c_long),
    ]


def get_work_area():
    rect = RECT()
    try:
        ctypes.windll.user32.SystemParametersInfoW(48, 0, ctypes.byref(rect), 0)
        return rect.left, rect.top, rect.right, rect.bottom
    except Exception:
        return 0, 0, 1280, 720


def get_ac_status():
    try:
        sps = SYSTEM_POWER_STATUS()
        if ctypes.windll.kernel32.GetSystemPowerStatus(ctypes.byref(sps)):
            if sps.ACLineStatus in (0, 1):
                return sps.ACLineStatus == 1
    except Exception:
        pass
    return None


def role_pad(role):
    # Comfortable horizontal width including props (Stand / cart / barbell)
    if role in ("jotaro", "dio", "bakso"):
        return 156
    if role in ("kekar", "bos"):
        return 134
    if role in ("ucup", "bodyguard"):
        return 128
    return 124


def load_volume():
    try:
        with open(VOL_FILE, "r", encoding="utf-8") as f:
            v = float(f.read().strip())
            return max(0.0, min(1.0, v))
    except Exception:
        return 1.0


def save_volume(vol):
    try:
        os.makedirs(PEER_DIR, exist_ok=True)
        with open(VOL_FILE, "w", encoding="utf-8") as f:
            f.write(str(max(0.0, min(1.0, vol))))
    except Exception:
        pass


def audio_busy_until():
    try:
        with open(AUDIO_LOCK_FILE, "r", encoding="utf-8") as f:
            return float(json.load(f).get("until", 0.0))
    except Exception:
        return 0.0


def claim_audio(pid, duration):
    try:
        os.makedirs(PEER_DIR, exist_ok=True)
        tmp = AUDIO_LOCK_FILE + f".{pid}.tmp"
        # Small +0.12s tail buffer covers Windows audio-device open latency so clips never clip each other
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"pid": pid, "until": time.time() + duration + 0.12}, f)
        os.replace(tmp, AUDIO_LOCK_FILE)
    except Exception:
        pass


def wav_duration(path):
    try:
        with wave.open(path, "rb") as wf:
            return wf.getnframes() / float(wf.getframerate() or 22050)
    except Exception:
        return 4.0


def scale_wav_bytes(path, vol):
    with wave.open(path, "rb") as wf:
        params = wf.getparams()
        raw = wf.readframes(params.nframes)
    samples = array.array("h")
    samples.frombytes(raw)
    for i in range(len(samples)):
        samples[i] = max(-32767, min(32767, int(samples[i] * vol)))
    buf = io.BytesIO()
    with wave.open(buf, "wb") as out:
        out.setparams(params)
        out.writeframes(samples.tobytes())
    return buf.getvalue()


def make_sfx_wav(code, vol=1.0):
    if code == 0:  # jump / hop / dance
        notes = random.choice([
            [(360, 820, 110)],
            [(523, 523, 55), (659, 784, 95)],
            [(440, 660, 65), (660, 988, 75)],
        ])
    elif code == 1:  # unplug / impact
        notes = random.choice([
            [(320, 150, 90), (200, 95, 110)],
            [(420, 220, 65), (380, 180, 65), (300, 120, 90)],
            [(240, 480, 55), (480, 180, 100)],
        ])
    elif code == 2:  # podium trumpet fanfare
        notes = random.choice([
            [(523, 523, 80), (659, 659, 80), (784, 784, 80), (1046, 1046, 220)],
            [(392, 392, 75), (523, 523, 75), (659, 659, 75), (784, 988, 210)],
        ])
    elif code == 4:  # charge / heart sparkle
        notes = random.choice([
            [(659, 880, 65), (988, 1175, 85)],
            [(587, 784, 70), (880, 1046, 80)],
            [(784, 1046, 65)],
        ])
    else:  # tap / coin / pop
        notes = random.choice([
            [(520, 680, 55)],
            [(988, 988, 45), (1319, 1319, 90)],
            [(620, 860, 60)],
            [(440, 580, 45), (580, 460, 50)],
        ])

    frames = bytearray()
    phase = 0.0
    for f0, f1, ms in notes:
        count = max(1, RATE * ms // 1000)
        for i in range(count):
            t = i / count
            freq = f0 + (f1 - f0) * t
            phase += 2.0 * math.pi * freq / RATE
            if i < count * 0.08:
                env = i / (count * 0.08)
            elif i > count * 0.72:
                env = (count - i) / (count * 0.28)
            else:
                env = 1.0
            s = math.sin(phase)
            sq = 0.85 if s >= 0 else -0.85
            wave_v = 0.55 * s + 0.45 * sq
            sample = max(-32767, min(32767, int(wave_v * env * 24000 * vol)))
            frames.extend(struct.pack("<h", sample))

    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(RATE)
        wf.writeframes(bytes(frames))
    return buf.getvalue()


def mix_hex(h1, h2, t):
    r1, g1, b1 = int(h1[1:3], 16), int(h1[3:5], 16), int(h1[5:7], 16)
    r2, g2, b2 = int(h2[1:3], 16), int(h2[3:5], 16), int(h2[5:7], 16)
    return f"#{int(r1 + (r2 - r1) * t):02x}{int(g1 + (g2 - g1) * t):02x}{int(b1 + (b2 - b1) * t):02x}"


def pick_dialogue_pair(role_a, role_b):
    specific = [p for p in DIALOGUE_PAIRS if p[0] == role_a and p[1] == role_b]
    semi = [p for p in DIALOGUE_PAIRS if (p[0] == role_a and p[1] == "*") or (p[0] == "*" and p[1] == role_b)]
    general = [p for p in DIALOGUE_PAIRS if p[0] == "*" and p[1] == "*"]
    pool = specific or semi or general
    _, _, la, lb, pa, pb = random.choice(pool)
    return la, lb, pa, pb


class ClawdDesktop:
    def __init__(self, self_test=False, forced_role=None):
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass

        self.self_test = self_test
        self.pid = os.getpid()
        os.makedirs(PEER_DIR, exist_ok=True)
        self.peer_file = os.path.join(PEER_DIR, f"{self.pid}.json")
        self.peer_tmp = os.path.join(PEER_DIR, f"{self.pid}.tmp")
        self.next_peer_sync = 0.0
        self.next_peer_talk = time.time() + random.uniform(4.0, 7.0)
        self.seen_events = {}
        self.pending_reply = None
        self.pending_cheer = None
        self.bubble_tier = 0
        self.last_itb_sfx = 0.0
        self.streamer_sfx_toggle = 0
        self.galon_throw = None  # (start_t, dir)
        self.reza_mad_until = 0.0
        self.reza_mad_x0 = None
        self.itb_groove_until = 0.0
        self.itb_groove_x0 = None
        self.pidato_start_t = 0.0
        self.frozen_until = 0.0
        self.frozen_at = 0.0
        self.timestop_until = 0.0
        self.timestop_start = 0.0
        self.ora_until = 0.0
        self.hp = 100
        self.battle_until = 0.0
        self.battle_start_t = 0.0
        self.battle_phase = 0
        self.ko_until = 0.0
        self.next_battle_hit = 0.0
        self.battle_ts_used = False
        self.barrage_sfx_done = False
        self.barrage2_sfx_done = False
        self.wryyy_sfx_done = False
        self.checkmate_sfx_done = False
        self.roller_sfx_done = True
        self.roller_muda_sfx_done = True
        self.roller_punch_sfx_done = True
        self.final_ora_sfx_done = False
        self.recoil_until = 0.0
        self.recoil_dir = 0
        self.lunge_until = 0.0
        self.knife_throw = None  # (start_t, dir)
        self.knife_release_t = None
        self.knife_frozen = False
        self.roller_drop = None  # start_t when Road Roller slams down!
        self.roller_x0 = None
        self.roller_tx = None
        self.edge = "bottom"
        self.edge_vy = -1
        self.flash_until = 0.0
        self._ts_last_sec = -1
        self._ts_win = None
        self._ts_canvas = None
        self._bub_key = None
        self._bub_img = None
        self._tag_key = None
        self._tag_img = None

        existing_peers = self.read_peers(time.time())
        used_roles = {p.get("role") for p in existing_peers}
        if forced_role in ROLES:
            if forced_role in used_roles and not self_test:
                self.aborted = True
                return
            self.role = forced_role
        elif not existing_peers:
            self.role = "bos"  # First Clawd stays classic Presiden / Bos Peci
        else:
            role_pool = [r for r in ROLE_ORDER if r not in used_roles]
            if not role_pool and not self_test:
                self.aborted = True
                return
            self.role = random.choice(role_pool or ROLE_ORDER)

        self.aborted = False
        self.pal_idx = ROLES[self.role][1]
        self.size_idx = 1  # Sedang (unit=5)
        self.volume = load_volume()
        self.sound_on = self.volume > 0.0
        self.last_sfx = 0.0
        self.last_phrase = None
        self.last_event = None
        self.last_event_t = 0.0
        self.last_event_target = None
        self.last_event_data = None

        self.follow_x = None
        self.follow_y = None
        self.follow_until = 0.0
        self.follow_face = 0
        self.action_until = 0.0

        self.wl, self.wt, self.wr, self.wb = get_work_area()
        self.win_w = 420
        self.win_h = 340

        self.root = tk.Tk()
        self.root.title(f"Clawd {self.role_label}")
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-transparentcolor", TRANS)
        self.root.configure(bg=TRANS)

        self.canvas = tk.Canvas(
            self.root, width=self.win_w, height=self.win_h,
            bg=TRANS, highlightthickness=0, bd=0
        )
        self.canvas.pack()

        if existing_peers:
            self.x = float(random.randint(self.wl, max(self.wl, self.wr - self.win_w)))
        else:
            self.x = float((self.wl + self.wr - self.win_w) // 2)
        self.y = float(self.wb - self.win_h)
        self.vx = 0.0
        self.vy = 0.0
        self.dir = 1
        self.state = "idle"
        self.expr = "normal"
        self.expr_until = 0.0
        self.blink_until = 0.0
        self.next_blink = time.time() + random.uniform(2.0, 5.0)
        self.next_event = time.time() + random.uniform(16.0, 32.0)
        self.next_walk = time.time() + 1.8
        self.hop_off = 0.0
        self.hop_v = 0.0
        self.podium_until = 0.0
        self.dance_until = 0.0
        self.bubble_text = None
        self.bubble_until = 0.0
        self.particles = []
        self.dragging = False
        self.drag_moved = False
        self.hovered = False
        self.drag_dx = 0.0
        self.drag_dy = 0.0
        self.drag_hist = []
        self.last_ac = get_ac_status()
        self.next_power = time.time() + 1.5
        self.last_t = time.time()

        self.build_menu()
        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<Button-3>", self.on_menu)
        self.canvas.bind("<Enter>", lambda _e: setattr(self, "hovered", True))
        self.canvas.bind("<Leave>", lambda _e: setattr(self, "hovered", False))

        self.apply_pos()
        self.say_role("hello", 4.5)
        self.play_sfx(0)
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        # Inseparable duo: Reza & Ladesh always spawn together!
        if not self.self_test and self.role in ("reza", "ladesh"):
            partner = "ladesh" if self.role == "reza" else "reza"
            if partner not in used_roles:
                self.root.after(250, lambda p=partner: self.spawn_new(1, role=p))
        self.tick()
        if self.self_test:
            self.start_speech()
            self.root.after(1500, self.close)

    @property
    def unit(self):
        return SIZES[self.size_idx][1]

    @property
    def role_label(self):
        return ROLES[self.role][0]

    def close(self):
        self._close_timestop_overlay()
        try:
            if os.path.exists(self.peer_file):
                os.remove(self.peer_file)
        except Exception:
            pass
        try:
            self.root.destroy()
        except Exception:
            pass

    def spawn_new(self, count=1, role=None):
        used_roles = {p.get("role") for p in self.read_peers(time.time())}
        used_roles.add(self.role)
        available = [r for r in ROLE_ORDER if r not in used_roles]
        if role:
            picks = [role] if role in available else []
        else:
            random.shuffle(available)
            picks = available[:count]
        if not picks:
            self.set_bubble(f"Semua {len(ROLE_ORDER)} karakter sudah hadir!", 3.2)
            return
        py = sys.executable
        script = os.path.abspath(__file__)
        for rk in picks:
            try:
                subprocess.Popen([py, script, "--role", rk], close_fds=True)
            except Exception:
                pass

    def emit_event(self, kind, target_pid=None, data=None):
        self.last_event = kind
        self.last_event_t = time.time()
        self.last_event_target = target_pid
        self.last_event_data = data

    def read_peers(self, now):
        peers = []
        try:
            names = os.listdir(PEER_DIR)
        except Exception:
            return peers
        for fn in names:
            if not fn.endswith(".json"):
                continue
            path = os.path.join(PEER_DIR, fn)
            try:
                with open(path, "r", encoding="utf-8") as f:
                    d = json.load(f)
                if d.get("pid") == self.pid:
                    continue
                if now - d.get("t", 0) > 3.5:
                    try:
                        os.remove(path)
                    except Exception:
                        pass
                    continue
                peers.append(d)
            except Exception:
                continue
        return peers

    def sync_peers(self, now):
        if now < self.next_peer_sync:
            return
        self.next_peer_sync = now + 0.25
        cx = self.x + self.win_w / 2
        if not self.self_test:
            payload = {
                "pid": self.pid,
                "role": self.role,
                "cx": round(cx, 1),
                "cy": round(self.y + self.win_h / 2, 1),
                "edge": self.edge,
                "pal": self.pal_idx,
                "state": self.state,
                "ev": self.last_event,
                "evt": self.last_event_t,
                "evto": self.last_event_target,
                "evdata": self.last_event_data,
                "b_on": bool(self.bubble_text and now < self.bubble_until),
                "b_tier": self.bubble_tier,
                "t": now,
            }
            try:
                with open(self.peer_tmp, "w", encoding="utf-8") as f:
                    json.dump(payload, f)
                os.replace(self.peer_tmp, self.peer_file)
            except Exception:
                pass

        # Deliver delayed paired reply (100% matching!)
        if self.pending_reply and now >= self.pending_reply[0]:
            _, text, part, target_dir = self.pending_reply
            self.pending_reply = None
            if target_dir:
                self.dir = target_dir
            self.expr = "happy"
            self.expr_until = now + 2.5
            self.hop(210)
            self.spawn(part or "heart", 2)
            self.set_bubble(text, 3.8)
            self.play_sfx(4)

        # Deliver staggered speech cheer so bubbles take turns cleanly
        if self.pending_cheer and now >= self.pending_cheer[0]:
            _, target_dir = self.pending_cheer
            self.pending_cheer = None
            if target_dir:
                self.dir = target_dir
            self.hop(200)
            self.spawn("star", 1)
            self.say_role("cheer", 3.0)

        peers = self.read_peers(now)
        self._peers_cache = peers
        # Keep every bubble anchored naturally right above its speaker (no sudden jumping upward!)
        self.bubble_tier = 0

        if self.dragging or self.state == "fly":
            return

        self.volume = load_volume()
        self.sound_on = self.volume > 0.0
        for p in peers:
            pid = p.get("pid")
            pcx = p.get("cx", cx)
            prole = p.get("role", "bos")
            dist = abs(pcx - cx)
            toward = 1 if pcx > cx else -1

            # React to broadcasts from another Clawd
            evt = p.get("evt", 0)
            ev = p.get("ev")
            if ev and evt > self.seen_events.get(pid, 0) and now - evt < 3.0:
                self.seen_events[pid] = evt
                if ev == "chat" and p.get("evto") == self.pid:
                    edata = p.get("evdata") or {}
                    reply_text = edata.get("reply", "Siap, mantap!")
                    reply_part = edata.get("part", "heart")
                    self.pending_reply = (now + 1.3, reply_text, reply_part, toward)
                    self.next_peer_talk = now + random.uniform(11.0, 20.0)
                elif ev == "speech" and self.state != "speech":
                    # FOLLOW THE SPEAKER with comfortable personal space!
                    self.follow_until = now + 7.5
                    self.follow_face = toward
                    self.follow_y = p.get("cy", self.y + self.win_h / 2) - self.win_h / 2
                    if self.role == "bodyguard":
                        self.follow_x = pcx + 144
                    elif self.role == "ucup":
                        self.follow_x = pcx - 144
                    elif self.role == "mc":
                        self.follow_x = pcx - toward * 165
                    else:
                        slot = (self.pid % 4) + 1
                        self.follow_x = pcx - toward * (145 + slot * 115)
                    self.expr = "happy"
                    self.expr_until = now + 4.5
                    delay = 0.7 if self.role in ("bodyguard", "ucup") else (1.4 + (self.pid % 4) * 1.1)
                    self.pending_cheer = (now + delay, toward)
                    self.next_peer_talk = now + random.uniform(10.0, 16.0)
                elif ev == "dance" and self.state != "dance":
                    self.start_dance(broadcast=False)
                    self.next_peer_talk = now + random.uniform(10.0, 16.0)
                elif ev == "itb_groove" and self.role in ITB_ROLES:
                    self.start_itb_groove(broadcast=False)
                elif ev == "galon" and self.role == "reza":
                    # Reza goes full angry shaking tantrum when Ladesh throws the galon!
                    self.dir = toward
                    self.reza_mad_until = now + 4.5
                    self.reza_mad_x0 = self.x
                    self.expr = "angry"
                    self.expr_until = now + 4.5
                    self.hop(270)
                    self.spawn("spark", 3)
                    self.set_bubble(random.choice(["GILA KAMU!", "WOI GALONNYA!", "KAMU YANG GILA!"]), 4.6)
                elif ev == "galon" and self.role == "ladesh":
                    self.dir = toward
                    self.expr = "surprised"
                    self.expr_until = now + 2.5
                    self.hop(240)
                    self.spawn("spark", 2)
                    self.galon_throw = (now, toward)
                    self.set_bubble("Kamu yang gila!", 4.2)
                elif ev == "roast5k" and self.role in ("reza", "ladesh"):
                    self.dir = toward
                    self.expr = "happy"
                    self.expr_until = now + 3.0
                    self.hop(210)
                    self.spawn("star", 2)
                    self.set_bubble("5RB DOANG?! Lagi live nih!", 4.0)
                elif ev == "timestop" and self.role != p.get("role"):
                    edata = p.get("evdata") or {}
                    until = edata.get("until", now + 10.0)
                    # Freeze Jotaro & Star Platinum completely during DIO's Time Stop, and DIO during Jotaro's finale!
                    if self.role == "jotaro" or (edata.get("finale") and self.role == "dio"):
                        if now >= self.frozen_until:
                            self.frozen_at = now
                        self.frozen_until = max(self.frozen_until, until)
                        self.timestop_until = max(self.timestop_until, until)
                        self.ora_until = 0.0
                        self.lunge_until = 0.0
                        self.recoil_until = 0.0
                        msg = "Kenapa aku gak bisa gerak?!" if self.role == "dio" else "Sial... waktu berhenti!"
                        self.set_bubble(msg, 3.0)
                    elif self.role == "dio" and p.get("role") == "jotaro":
                        short_until = min(until, now + 2.2)
                        if now >= self.frozen_until:
                            self.frozen_at = now
                        self.frozen_until = max(self.frozen_until, short_until)
                        self.timestop_start = now
                        self.timestop_until = max(self.timestop_until, until)
                        self.ora_until = max(self.ora_until, until - 1.0)
                        self.expr = "angry"
                        self.expr_until = until
                        self.set_bubble("Hmph! Aku juga DIO!", 2.8)
                    else:
                        if now >= self.frozen_until:
                            self.frozen_at = now
                        self.frozen_until = max(self.frozen_until, until)
                    self.vx = 0.0
                    self.hop_v = 0.0
                elif ev == "battle_start" and self.role in ("jotaro", "dio") and self.role != p.get("role"):
                    self.start_battle(broadcast=False, opponent_x=pcx, toward=toward)
                elif ev == "battle_hit" and self.role in ("jotaro", "dio") and p.get("evto") == self.pid:
                    edata = p.get("evdata") or {}
                    dmg = edata.get("dmg", 18)
                    if now >= self.ko_until:
                        bt_self = now - self.battle_start_t if self.battle_until > now else 99.0
                        floor_hp = 15 if (bt_self < 39.0 and not edata.get("finisher")) else 0
                        self.hp = max(floor_hp, self.hp - dmg)
                        self.expr = "surprised"
                        self.expr_until = now + 0.7
                        self.recoil_dir = -1 if pcx > cx else 1
                        self.recoil_until = now + 0.24
                        self.flash_until = now + 0.14
                        self.hop(175 if dmg < 22 else 255)
                        self.spawn("spark", 3)
                        self.spawn("slash", 2)
                        self.spawn("star", 1)
                        # Only play punch foley outside the choreographed battle so it never overlaps voice/barrage clips
                        if not edata.get("finisher") and now >= self.battle_until:
                            self.play_wav_file(FX_PUNCH, force=False, lock=True)
                        if edata.get("roller") and self.role == "jotaro":
                            # Only DIO draws the single Road Roller; Jotaro defends & punches upward!
                            self.ora_until = max(self.ora_until, now + 2.6)
                            self.spawn("spark", 4)
                            self.set_bubble("ORA ORA ORA!!", 2.6)
                        if edata.get("finisher"):
                            # MEGA KNOCKBACK! Blast rival flying far across the desktop!
                            launch_dir = -1 if pcx > cx else 1
                            self.hp = 0
                            self.ko_until = now + 6.5
                            self.battle_until = 0.0
                            self.timestop_until = 0.0
                            self.frozen_until = 0.0
                            self.ora_until = 0.0
                            self.roller_drop = None
                            self._close_timestop_overlay()
                            self.state = "fly"
                            self.vx = launch_dir * 680.0
                            self.vy = -420.0
                            self.expr = "dizzy"
                            self.expr_until = now + 6.5
                            self.spawn("star", 4)
                            if self.role == "dio":
                                self.set_bubble("WRYYYYY!!", 4.0)
                                self.play_wav_file(FX_WRYYY, force=False, lock=True)
                            else:
                                self.set_bubble("TIDAK MUNGKIN!!", 4.5)
                                self.play_wav_file(FX_FINISH, force=False, lock=True)
                            self.emit_event("battle_ko", pid)
                        elif self.hp <= 0:
                            launch_dir = -1 if pcx > cx else 1
                            self.ko_until = now + 6.0
                            self.battle_until = 0.0
                            self.ora_until = 0.0
                            self.expr = "dizzy"
                            self.expr_until = now + 6.0
                            if self.role == "dio":
                                self.state = "fly"
                                self.vx = launch_dir * 680.0
                                self.vy = -420.0
                                self.set_bubble("WRYYYYY!!", 4.0)
                                self.play_wav_file(FX_WRYYY, force=False, lock=True)
                            else:
                                self.set_bubble("Arggh! Tumbang...", 4.5)
                            self.emit_event("battle_ko", pid)
                elif ev == "knife_release" and self.role == "jotaro":
                    # Time resumes! Knives rocket into Jotaro & Star Platinum deflects with sparks!
                    self.flash_until = now + 0.16
                    self.ora_until = max(self.ora_until, now + 2.0)
                    self.spawn("slash", 4)
                    self.spawn("spark", 4)
                    self.hop(180)
                    self.set_bubble("ORA ORA! Pisau tertahan!", 2.8)
                elif ev == "battle_ko" and self.role in ("jotaro", "dio") and self.role != p.get("role"):
                    self.battle_until = 0.0
                    self.ora_until = 0.0
                    self.expr = "happy"
                    self.expr_until = now + 4.5
                    win_line = "Yare yare daze..." if self.role == "jotaro" else "Kono DIO da! WRYYY!"
                    self.set_bubble(win_line, 4.5)
                    self.hp = 100

            # Always escort Presiden: Mayor Ucup on left side, Paspampres on right side!
            if (
                prole == "bos"
                and self.role in ("ucup", "bodyguard")
                and self.state not in ("drag", "fly", "dance")
            ):
                side = -142 if self.role == "ucup" else 142
                target_x = pcx + side
                target_y = p.get("cy", self.y + self.win_h / 2) - self.win_h / 2
                if abs(cx - target_x) > 18 or abs(self.y - target_y) > 18:
                    self.follow_x = target_x
                    self.follow_y = target_y
                    self.follow_face = toward
                    self.follow_until = now + 1.8

            # Trio huddle: 3 unique Anak ITB stick together cleanly so they can groove as a group!
            if (
                prole == "itb"
                and self.role in ("itb2", "itb3")
                and self.state not in ("drag", "fly", "speech")
                and now >= self.itb_groove_until
            ):
                side = -134 if self.role == "itb2" else 134
                target_x = pcx + side
                target_y = p.get("cy", self.y + self.win_h / 2) - self.win_h / 2
                if abs(cx - target_x) > 20 or abs(self.y - target_y) > 20:
                    self.follow_x = target_x
                    self.follow_y = target_y
                    self.follow_face = toward
                    self.follow_until = now + 1.8

            # Inseparable duo: Reza & Ladesh stick together with comfortable space
            if (
                {self.role, prole} == {"reza", "ladesh"}
                and self.state not in ("speech", "dance", "action")
                and now >= self.reza_mad_until
                and now >= self.follow_until
                and dist > 175
            ):
                side = 142 if self.role == "ladesh" else -142
                self.follow_x = pcx + side
                self.follow_y = p.get("cy", self.y + self.win_h / 2) - self.win_h / 2
                self.follow_face = toward
                self.follow_until = now + 2.4

            # Hard real-world personal space: respect each character's width + props (same edge only!)
            min_sep = (role_pad(self.role) + role_pad(prole)) // 2
            # Full 2D personal space across the entire desktop!
            pcy = p.get("cy", self.y + self.win_h / 2)
            cy_self = self.y + self.win_h / 2
            dist2d = math.hypot(pcx - cx, pcy - cy_self)
            if (
                dist2d < min_sep
                and self.state not in ("speech", "dance", "drag", "fly")
                and now >= self.reza_mad_until
                and now >= self.follow_until
            ):
                away = -1 if pcx > cx else 1
                self.follow_x = pcx + away * (min_sep + 18)
                self.follow_y = pcy - self.win_h / 2
                self.follow_face = -away
                self.follow_until = now + 1.2

            # Initiate paired role-aware chat when within polite chatting range
            if now >= self.next_peer_talk and min_sep - 8 <= dist < min_sep + 90 and self.state not in ("speech", "dance") and now >= self.reza_mad_until:
                self.next_peer_talk = now + random.uniform(12.0, 22.0)
                self.dir = toward
                la, lb, pa, pb = pick_dialogue_pair(self.role, prole)
                self.state = "idle"
                self.vx = 0.0
                self.next_walk = now + 3.2
                self.expr = "happy"
                self.expr_until = now + 2.4
                self.hop(220)
                self.spawn(pa, 2)
                self.set_bubble(la, 4.0)
                self.play_sfx(0)
                self.emit_event("chat", pid, {"reply": lb, "part": pb})
                break

    def build_menu(self):
        self.menu = tk.Menu(self.root, tearoff=0)
        if self.role == "bos":
            self.menu.add_command(label="Mulai Pidato! (Semua Ikut)", command=self.start_speech)
        self.menu.add_command(label="Joget Rombongan!", command=self.start_dance)
        self.menu.add_command(label="Aksi Spesial Peran", command=self.start_role_action)
        if self.role in ("reza", "ladesh"):
            self.menu.add_command(label="Aksi: Gila Kamu! (Lempar Galon)", command=self.trigger_galon)
            self.menu.add_command(label="Aksi: Roast Donat 5K!", command=self.trigger_roast5k)
        if self.role == "jotaro":
            self.menu.add_command(label="Mulai Tarung! (vs DIO)", command=self.start_battle)
            self.menu.add_command(label="Aksi: ZA WARUDO! (Stop 9s)", command=self.trigger_timestop)
            self.menu.add_command(label="Aksi: ORA ORA! (Stand)", command=self.trigger_ora)
        if self.role == "dio":
            self.menu.add_command(label="Mulai Tarung! (vs Jotaro)", command=self.start_battle)
            self.menu.add_command(label="Aksi: ZA WARUDO! (Stop 6s)", command=self.trigger_timestop)
            self.menu.add_command(label="Aksi: MUDA MUDA! (Stand)", command=self.trigger_ora)
            self.menu.add_command(label="Aksi: Lempar Pisau!", command=self.trigger_knives)
            self.menu.add_command(label="Aksi: ROAD ROLLER!", command=self.trigger_roller)
        self.menu.add_separator()
        self.menu.add_command(label="+ Tambah Clawd Baru", command=lambda: self.spawn_new(1))
        self.menu.add_command(label="+ Ramein (+3 Clawd!)", command=lambda: self.spawn_new(3))
        self.menu.add_separator()

        role_m = tk.Menu(self.menu, tearoff=0)
        for rkey in ROLE_ORDER:
            rlabel = ROLES[rkey][0]
            role_m.add_command(label=rlabel, command=lambda rk=rkey: self.set_role(rk))
        self.menu.add_cascade(label="Ganti Peran / Kostum", menu=role_m)

        skin_m = tk.Menu(self.menu, tearoff=0)
        for i, (name, _, _) in enumerate(PALETTES):
            skin_m.add_command(label=name, command=lambda idx=i: self.set_skin(idx))
        self.menu.add_cascade(label="Ganti Warna Badan", menu=skin_m)

        size_m = tk.Menu(self.menu, tearoff=0)
        for i, (name, _) in enumerate(SIZES):
            size_m.add_command(label=name, command=lambda idx=i: self.set_size(idx))
        self.menu.add_cascade(label="Ukuran", menu=size_m)

        vol_m = tk.Menu(self.menu, tearoff=0)
        for vlabel, vval in VOLUME_LEVELS:
            vol_m.add_command(label=vlabel, command=lambda vv=vval: self.set_volume(vv))
        self.menu.add_cascade(label="Volume Suara (Semua)", menu=vol_m)

        self.menu.add_separator()
        self.menu.add_command(label=f"Tutup {self.role_label}", command=self.close)

    def set_role(self, rk):
        if rk != self.role:
            used_roles = {p.get("role") for p in self.read_peers(time.time())}
            if rk in used_roles:
                self.set_bubble(f"Peran {ROLES[rk][0]} sudah ada!", 3.0)
                return
        self.role = rk
        self.pal_idx = ROLES[rk][1]
        self._close_timestop_overlay()
        self.battle_until = 0.0
        self.timestop_until = 0.0
        self.frozen_until = 0.0
        self.ko_until = 0.0
        self.ora_until = 0.0
        self.podium_until = 0.0
        self.galon_throw = None
        self.knife_throw = None
        self.knife_release_t = None
        self.knife_frozen = False
        self.roller_drop = None
        self.roller_sfx_done = True
        self.hop_off = 0.0
        self.hop_v = 0.0
        self.hp = 100
        self.root.title(f"Clawd {self.role_label}")
        self.build_menu()
        self.hop(260)
        self.say_role("hello", 3.5)
        self.play_sfx(0)

    def set_volume(self, vol):
        self.volume = max(0.0, min(1.0, vol))
        self.sound_on = self.volume > 0.0
        save_volume(self.volume)
        pct = int(round(self.volume * 100))
        self.set_bubble(f"Volume: {pct}%", 2.0)
        if self.sound_on:
            self.play_sfx(3)

    def set_skin(self, idx):
        self.pal_idx = idx
        self.say_role("tap", 2.0)

    def set_size(self, idx):
        self.size_idx = idx
        self.hop(220)

    def reroll_name(self):
        self.name = random.choice([n for n in NAMES if n != self.name] or NAMES)
        self.root.title(f"Clawd {self.name}")
        self.say_role("hello", 3.0)

    def toggle_sfx(self):
        self.sound_on = bool(self.sfx_var.get())
        if self.sound_on:
            self.play_sfx(3)

    def play_sfx(self, code):
        # Never play synthetic/8-bit SFX for Jotaro or DIO (real anime audio only!)
        if self.role in ("jotaro", "dio"):
            return
        vol = load_volume()
        if vol <= 0.0 or self.self_test:
            return
        now = time.time()
        # Never cut into or overlap an active voice/skill clip!
        if now < audio_busy_until():
            return
        if now - self.last_sfx < 0.085:
            return
        self.last_sfx = now
        data = make_sfx_wav(code, vol)

        def _play():
            try:
                winsound.PlaySound(data, winsound.SND_MEMORY | winsound.SND_NODEFAULT)
            except Exception:
                pass

        threading.Thread(target=_play, daemon=True).start()

    def play_wav_file(self, path, force=False, lock=True):
        vol = load_volume()
        if vol <= 0.0 or self.self_test or not os.path.exists(path):
            return False
        now = time.time()
        # Respect global audio turn lock so battle & Time Stop SFX never overlap!
        if not force and now < audio_busy_until():
            return False
        if lock and now - self.last_itb_sfx < 0.4:
            return True
        if lock:
            self.last_itb_sfx = now
            claim_audio(self.pid, wav_duration(path))
        try:
            data = scale_wav_bytes(path, vol) if vol < 0.99 else open(path, "rb").read()
        except Exception:
            return False

        def _play():
            try:
                winsound.PlaySound(data, winsound.SND_MEMORY | winsound.SND_NODEFAULT)
            except Exception:
                pass

        threading.Thread(target=_play, daemon=True).start()
        return True

    def play_foley(self, path):
        # Fills silent gaps without ever overriding or locking out voice clips!
        return self.play_wav_file(path, force=False, lock=False)

    def play_itb_sfx(self):
        return self.play_wav_file(ITB_SFX_PATH)

    def trigger_galon(self):
        now = time.time()
        self.expr = "surprised"
        self.expr_until = now + 3.0
        self.hop(260)
        self.spawn("spark", 2)
        if self.role == "ladesh":
            self.galon_throw = (now, self.dir)
            self.set_bubble("Kamu yang gila!", 4.6)
        else:
            self.set_bubble("Gila kamu!", 4.6)
        self.emit_event("galon")
        self.play_wav_file(REZA_GILA_SFX)

    def trigger_roast5k(self):
        now = time.time()
        self.expr = "happy"
        self.expr_until = now + 3.2
        self.hop(230)
        self.spawn("star", 2)
        self.set_bubble("5RB DOANG?! Lagi live nih!", 5.0)
        self.emit_event("roast5k")
        self.play_wav_file(REZA_5K_SFX)

    def _open_timestop_overlay(self):
        self._close_timestop_overlay()
        try:
            sw = self.root.winfo_screenwidth()
            sh = self.root.winfo_screenheight()
            tw = tk.Toplevel(self.root)
            tw.overrideredirect(True)
            tw.attributes("-topmost", True)
            tw.attributes("-alpha", 0.34)
            tw.geometry(f"{sw}x{sh}+0+0")
            tw.configure(bg="#2a1650")
            tc = tk.Canvas(tw, width=sw, height=sh, bg="#2a1650", highlightthickness=0, bd=0)
            tc.pack()
            tw.update_idletasks()
            try:
                hwnd = ctypes.windll.user32.GetParent(tw.winfo_id()) or tw.winfo_id()
                ex = ctypes.windll.user32.GetWindowLongW(hwnd, -20)
                ctypes.windll.user32.SetWindowLongW(hwnd, -20, ex | 0x80000 | 0x20)
            except Exception:
                pass
            self._ts_win = tw
            self._ts_canvas = tc
        except Exception:
            self._ts_win = None
            self._ts_canvas = None

    def _update_timestop_overlay(self, now):
        if self._ts_win is None or self._ts_canvas is None:
            return
        elapsed = now - self.timestop_start
        dur = self.timestop_until - self.timestop_start
        if elapsed >= dur:
            self._close_timestop_overlay()
            if now >= self.battle_until and now >= self.ko_until:
                self.set_bubble("Waktu berjalan lagi.", 2.6)
            return
        tc = self._ts_canvas
        sw = max(tc.winfo_width(), self.root.winfo_screenwidth(), 1280)
        sh = max(tc.winfo_height(), self.root.winfo_screenheight(), 720)
        max_r = int((sw * sw + sh * sh) ** 0.5 * 0.75)
        ox_j = self.x + self.win_w / 2
        oy_j = self.y + self.win_h - 60 + self.hop_off
        tc.delete("all")
        # Smooth anime slow-mo wave (~2.0s ease-out expand -> clean hold -> 1.4s slow collapse!)
        if elapsed < 2.0:
            p = elapsed / 2.0
            eased = 1.0 - (1.0 - p) ** 3
            bg = "#3d3110" if self.role == "dio" else "#251847"
            alpha = 0.30 * eased
            radii = [
                int(max_r * eased),
                int(max_r * max(0.0, eased - 0.16)),
                int(max_r * max(0.0, eased - 0.34)),
            ]
        elif elapsed < dur - 1.4:
            bg = "#3d3110" if self.role == "dio" else "#251847"
            alpha = 0.30
            radii = []
        else:
            p = max(0.0, (dur - elapsed) / 1.4)
            eased = p * p
            bg = "#3d3110" if self.role == "dio" else "#251847"
            alpha = 0.30 * eased
            radii = [int(max_r * eased)]
        tc.configure(bg=bg)
        self._ts_win.configure(bg=bg)
        try:
            self._ts_win.attributes("-alpha", alpha)
        except Exception:
            pass
        for idx, r in enumerate(radii):
            if r > 8:
                if self.role == "dio":
                    col = "#ffe57f" if idx == 0 else ("#9ad9ff" if idx == 1 else "#ffffff")
                else:
                    col = "#a8e6ff" if idx == 0 else ("#c59dff" if idx == 1 else "#ffffff")
                tc.create_oval(ox_j - r, oy_j - r, ox_j + r, oy_j + r, outline=col, width=max(2, 5 - idx))

    def _close_timestop_overlay(self):
        if self._ts_win is not None:
            try:
                self._ts_win.destroy()
            except Exception:
                pass
        self._ts_win = None
        self._ts_canvas = None

    def trigger_ora(self):
        now = time.time()
        dur = 4.0 if self.role == "dio" else 2.2
        self.ora_until = now + dur
        self.expr = "angry"
        self.expr_until = max(self.expr_until, now + dur)
        self.spawn("spark", 3)
        line = "MUDA MUDA MUDA!" if self.role == "dio" else "ORA ORA ORA!"
        self.set_bubble(line, dur)
        self.play_wav_file(FX_ROLLER_MUDA if self.role == "dio" else FX_BARRAGE, force=False, lock=True)

    def trigger_knives(self):
        now = time.time()
        self.knife_throw = (now, 1 if self.dir >= 0 else -1)
        self.knife_frozen = now < self.timestop_until
        self.knife_release_t = None if self.knife_frozen else now
        self.expr = "angry"
        self.expr_until = max(self.expr_until, now + 2.0)
        self.spawn("slash", 2)
        self.set_bubble("Cek pisau ini!", 2.0)
        self.play_wav_file(FX_KNIVES, force=False, lock=True)

    def trigger_roller(self):
        now = time.time()
        self.roller_drop = now
        self.edge = "bottom"
        self.roller_sfx_done = False
        self.roller_muda_sfx_done = False
        self.roller_punch_sfx_done = False
        self.roller_x0 = self.x
        try:
            self.root.lift()
        except Exception:
            pass
        rival = next((p for p in getattr(self, "_peers_cache", ()) if p.get("role") == "jotaro"), None)
        if rival:
            self.roller_tx = rival.get("cx", self.x + self.win_w / 2) - self.win_w / 2
            self.dir = 1 if self.roller_tx >= self.roller_x0 else -1
        else:
            self.roller_tx = self.x + (1 if self.dir >= 0 else -1) * 180.0
        self.ora_until = max(self.ora_until, now + 7.8)
        self.expr = "angry"
        self.expr_until = max(self.expr_until, now + 8.0)
        self.spawn("spark", 4)
        self.set_bubble("ROAD ROLLER DA!", 3.2)
        if rival:
            self.emit_event("battle_hit", rival.get("pid"), {"dmg": 26, "roller": True})

    def start_battle(self, broadcast=True, opponent_x=None, toward=None):
        now = time.time()
        if self.role not in ("jotaro", "dio"):
            return
        self._close_timestop_overlay()
        self.hp = 100
        self.ko_until = 0.0
        self.frozen_until = 0.0
        self.timestop_until = 0.0
        self.recoil_until = 0.0
        self.lunge_until = 0.0
        self.flash_until = 0.0
        self.knife_throw = None
        self.knife_release_t = None
        self.knife_frozen = False
        self.roller_drop = None
        self.hop_off = 0.0
        self.hop_v = 0.0
        self.vx = 0.0
        self.vy = 0.0
        self.state = "angry"
        self.battle_start_t = now
        self.edge = "bottom"
        self.battle_phase = 0
        self.battle_until = now + 70.0
        self.ora_until = now + 8.0
        self.next_battle_hit = now + 1.4
        self.battle_ts_used = False
        self.barrage_sfx_done = False
        self.barrage2_sfx_done = False
        self.wryyy_sfx_done = False
        self.checkmate_sfx_done = False
        self.roller_sfx_done = True
        self.roller_muda_sfx_done = True
        self.roller_punch_sfx_done = True
        self.final_ora_sfx_done = False
        self.expr = "angry"
        self.expr_until = now + 68.0
        if toward:
            self.dir = toward
        shout = "MUDA MUDA MUDA!" if self.role == "dio" else "ORA ORA ORA!"
        self.set_bubble(shout, 3.0)
        if broadcast:
            self.emit_event("battle_start")
            self.play_wav_file(DIO_CLASH_SFX, force=True)

    def trigger_timestop(self, finale=False, dur=None, force_audio=True):
        now = time.time()
        # Prevent double Time Stop overlapping each other!
        if now < self.timestop_until:
            return
        if dur is None:
            dur = 12.6 if finale else (6.0 if self.role == "dio" else 8.8)
        self.timestop_start = now
        self.timestop_until = now + dur
        self.ora_until = 0.0
        self._ts_last_sec = 0
        self.expr = "angry"
        self.expr_until = now + dur
        self.hop_v = 0.0
        self.spawn("star", 4)
        self.set_bubble("ZA WARUDO!", 2.2)
        self.emit_event("timestop", data={"until": now + dur, "finale": finale})
        # Play only ONCE right at second 0->1 when Time Stop begins (never overlap active battle clips!)
        self.play_wav_file(DIO_TS_SFX if self.role == "dio" else JOTARO_SFX, force=force_audio, lock=True)
        if not self.self_test:
            self._open_timestop_overlay()

    def set_bubble(self, text, dur=3.8):
        self.last_phrase = text
        self.bubble_text = text
        self.bubble_until = time.time() + dur

    def say_role(self, cat, dur=3.6):
        entry = PHRASES.get(cat, [])
        if isinstance(entry, dict):
            opts = entry.get(self.role) or entry.get("default") or list(entry.values())[0]
        else:
            opts = entry
        pool = [o for o in opts if o != self.last_phrase] or opts
        text = random.choice(pool)
        self.set_bubble(text, dur)

    def hop(self, power=280.0):
        self.hop_v = -power

    def spawn(self, kind, count=1):
        cx = self.win_w / 2
        cy = self.win_h - self.unit * 14
        for _ in range(count):
            col = random.choice(CONFETTI_COLORS) if kind in ("confetti", "note_rgb") else PAT_COLORS.get(kind, "#ffd76b")
            pk = "note" if kind == "note_rgb" else kind
            self.particles.append({
                "kind": pk,
                "col": col,
                "x": cx + random.uniform(-34, 34),
                "y": cy + random.uniform(-12, 8),
                "dx": random.uniform(-36, 36),
                "dy": random.uniform(45, 86),
                "born": time.time(),
                "dur": random.uniform(0.9, 1.4),
            })

    def start_speech(self):
        if self.role != "bos":
            return
        now = time.time()
        dur = (wav_duration(PIDATO_FULL_WAV) + 0.3) if os.path.exists(PIDATO_FULL_WAV) else 26.7
        self.pidato_start_t = now
        self.edge = "bottom"
        self.podium_until = now + dur
        self.dance_until = 0.0
        self.action_until = 0.0
        self.follow_until = 0.0
        self.state = "speech"
        self.vx = 0.0
        self.expr = "happy"
        self.expr_until = now + dur
        self.hop(260)
        self.spawn("star", 3)
        self.set_bubble(PIDATO_SUBTITLES[0][1], dur)
        if os.path.exists(PIDATO_FULL_WAV):
            self.play_wav_file(PIDATO_FULL_WAV, force=False, lock=True)
        else:
            self.play_sfx(2)
        self.emit_event("speech")

    def start_dance(self, broadcast=True):
        now = time.time()
        self.dance_until = now + 5.2
        self.podium_until = 0.0
        self.action_until = 0.0
        self.state = "dance"
        self.vx = 0.0
        self.expr = "happy"
        self.expr_until = now + 5.2
        self.hop(240)
        self.spawn("note", 2)
        self.spawn("confetti", 4)
        self.say_role("dance", 4.5)
        self.play_sfx(0)
        if broadcast:
            self.emit_event("dance")

    def start_itb_groove(self, broadcast=True):
        now = time.time()
        self.edge = "bottom"
        self.itb_groove_until = now + 20.0
        self.itb_groove_x0 = self.x
        self.dance_until = now + 20.0
        self.podium_until = 0.0
        self.action_until = 0.0
        self.vx = 0.0
        self.state = "dance"
        self.expr = "happy"
        self.expr_until = now + 20.0
        self.hop(240)
        self.spawn("note_rgb", 4)
        line = {"itb": "Sudah terbiasa terjadi tante~", "itb2": "Revisi stop, joget dulu!", "itb3": "Satu frekuensi nih!"}.get(self.role, "Sudah terbiasa terjadi tante~")
        self.set_bubble(line, 20.0)
        if broadcast:
            self.play_itb_sfx()
            self.emit_event("itb_groove")

    def start_role_action(self):
        if self.role in ITB_ROLES:
            self.start_itb_groove()
            return
        if self.role == "ladesh":
            self.trigger_galon()
            return
        if self.role == "reza":
            self.trigger_roast5k()
            return
        if self.role in ("jotaro", "dio"):
            self.trigger_timestop()
            return
        now = time.time()
        self.action_until = now + 4.5
        self.podium_until = 0.0
        self.dance_until = 0.0
        self.vx = 0.0
        self.state = "action"
        self.expr = "happy"
        self.expr_until = now + 4.0
        self.hop(210)
        part_map = {
            "bakso": "bowl", "barista": "cup", "kurir": "box",
            "itb": "book", "bodyguard": "shield", "ucup": "shield", "kekar": "star",
            "mc": "note", "bos": "star", "proklamator": "heart",
        }
        self.spawn(part_map.get(self.role, "star"), 2)
        self.say_role("action", 4.0)
        self.play_sfx(4)

    def on_press(self, ev):
        self.dragging = True
        self.drag_moved = False
        self.drag_dx = ev.x_root - self.x
        self.drag_dy = ev.y_root - self.y
        self.drag_hist = [(ev.x_root, ev.y_root, time.time())]
        self.vx = 0.0
        self.vy = 0.0

    def on_drag(self, ev):
        if not self.dragging:
            return
        nx = ev.x_root - self.drag_dx
        ny = ev.y_root - self.drag_dy
        if abs(nx - self.x) > 4 or abs(ny - self.y) > 4:
            if not self.drag_moved:
                self.drag_moved = True
                self.podium_until = 0.0
                self.dance_until = 0.0
                self.follow_until = 0.0
                self.action_until = 0.0
                self.state = "drag"
                self.say_role("drag", 2.0)
                self.play_sfx(3)
        self.x = nx
        self.y = ny
        self.drag_hist.append((ev.x_root, ev.y_root, time.time()))
        if len(self.drag_hist) > 6:
            self.drag_hist.pop(0)
        self.apply_pos()

    def on_release(self, ev):
        if not self.dragging:
            return
        self.dragging = False
        if not self.drag_moved:
            self.expr = "happy"
            self.expr_until = time.time() + 1.4
            self.hop(280)
            self.spawn("star", 1)
            if self.role in ITB_ROLES:
                self.start_itb_groove()
            elif self.role == "ladesh":
                self.trigger_galon()
            elif self.role == "reza":
                self.trigger_roast5k()
            elif self.role in ("jotaro", "dio"):
                if time.time() < self.timestop_until:
                    self.trigger_ora()
                else:
                    self.trigger_timestop()
            else:
                self.say_role("tap", 3.4)
                self.play_sfx(3)
            return
        if len(self.drag_hist) >= 2:
            x0, y0, t0 = self.drag_hist[0]
            x1, y1, t1 = self.drag_hist[-1]
            dt = max(0.03, t1 - t0)
            self.vx = max(-650, min(650, (x1 - x0) / dt * 0.55))
            self.vy = max(-650, min(350, (y1 - y0) / dt * 0.55))
        if abs(self.vx) > 150 or abs(self.vy) > 150 or self.y < self.wb - self.win_h - 10:
            self.state = "fly"
            self.expr = "surprised"
            self.expr_until = time.time() + 1.2
            self.say_role("throw", 2.2)
            self.play_sfx(0)
        else:
            self.state = "idle"

    def on_menu(self, ev):
        self.build_menu()
        try:
            self.menu.tk_popup(ev.x_root, ev.y_root)
        finally:
            self.menu.grab_release()

    def apply_pos(self):
        self.root.geometry(f"{self.win_w}x{self.win_h}+{int(self.x)}+{int(self.y)}")

    def check_power(self, now):
        if now < self.next_power:
            return
        self.next_power = now + 1.5
        ac = get_ac_status()
        if ac is None or self.last_ac is None:
            self.last_ac = ac
            return
        if ac != self.last_ac:
            self.last_ac = ac
            if ac:
                self.expr = "happy"
                self.expr_until = now + 2.5
                self.hop(300)
                self.spawn("bolt", 3)
                self.say_role("charge", 4.0)
                self.play_sfx(4)
            else:
                self.expr = "surprised"
                self.expr_until = now + 2.5
                self.hop(200)
                self.spawn("bolt", 1)
                self.say_role("unplug", 4.0)
                self.play_sfx(1)

    def tick(self):
        now = time.time()
        dt = min(0.05, max(0.001, now - self.last_t))
        self.last_t = now
        self.wl, self.wt, self.wr, self.wb = get_work_area()
        floor_y = self.wb - self.win_h
        min_x = self.wl - 110
        max_x = self.wr - self.win_w + 110
        spd_mult = ROLES[self.role][2]

        # Completely freeze Clawds while now < frozen_until (Jotaro/DIO break free after ~2s to clash!)
        if now < self.frozen_until:
            # Shift every active timer forward by dt so nothing expires or changes while time is stopped
            for attr in (
                "bubble_until", "expr_until", "podium_until", "dance_until",
                "action_until", "follow_until", "reza_mad_until", "itb_groove_until",
                "next_event", "next_walk", "next_peer_talk", "next_blink",
                "blink_until", "next_power",
            ):
                val = getattr(self, attr, 0.0)
                if val > 0.0:
                    setattr(self, attr, val + dt)
            if self.pending_reply:
                self.pending_reply = (self.pending_reply[0] + dt, *self.pending_reply[1:])
            if self.pending_cheer:
                self.pending_cheer = (self.pending_cheer[0] + dt, *self.pending_cheer[1:])
            for p in self.particles:
                p["born"] += dt
            if self.galon_throw is not None:
                self.galon_throw = (self.galon_throw[0] + dt, self.galon_throw[1])
            self.draw(self.frozen_at)
            self.root.after(45, self.tick)
            return

        self.check_power(now)
        self.sync_peers(now)
        if self._ts_win is not None:
            self._update_timestop_overlay(now)

        if now >= self.next_blink:
            self.blink_until = now + 0.14
            self.next_blink = now + random.uniform(2.5, 5.5)

        # Recover from KO cleanly after 6 seconds (never deleted!)
        if self.ko_until > 0 and now >= self.ko_until:
            self.ko_until = 0.0
            self.hp = 100
            self.expr = "normal"
            self.set_bubble("Belum selesai!", 2.8)

        # High-arc anime Road Roller dive (DIO leaps up EMPTY -> Roller appears at apex -> crushes directly over Jotaro!)
        roller_hop = -11.6 * self.unit
        if self.role == "dio" and self.roller_drop is not None:
            rt = now - self.roller_drop
            x0 = self.roller_x0 if self.roller_x0 is not None else self.x
            tx = self.roller_tx if self.roller_tx is not None else x0
            if rt < 0.65:
                # Phase 1: Huge high jump arc across the sky WITHOUT Road Roller yet!
                p = rt / 0.65
                e = 1.0 - (1.0 - p) * (1.0 - p)
                self.x = max(min_x, min(max_x, x0 + (tx - x0) * 0.55 * e))
                self.hop_off = -165.0 * math.sin(p * math.pi * 0.5)
                if not getattr(self, "roller_sfx_done", True) and now >= audio_busy_until():
                    self.roller_sfx_done = True
                    self.play_wav_file(FX_ROLLER, force=False, lock=True)
            elif rt < 1.55:
                # Phase 2: DIO carries/lifts Road Roller BELOW him diving straight down onto Jotaro!
                p = (rt - 0.65) / 0.90
                dive = p * p
                self.x = max(min_x, min(max_x, x0 + (tx - x0) * (0.55 + 0.45 * p)))
                self.hop_off = -165.0 * (1.0 - dive) + roller_hop * dive
                if int(rt * 10) % 3 == 0:
                    try:
                        self.root.lift()
                    except Exception:
                        pass
                if not getattr(self, "roller_sfx_done", True) and now >= audio_busy_until():
                    self.roller_sfx_done = True
                    self.play_wav_file(FX_ROLLER, force=False, lock=True)
            elif rt < 7.50:
                # Phase 3: Stand cleanly on TOP of Road Roller roof crushing directly over Jotaro!
                self.x = max(min_x, min(max_x, tx))
                self.hop_off = roller_hop - abs(math.sin((rt - 1.55) * 18.0)) * 7.0
                if not getattr(self, "roller_sfx_done", True) and now >= audio_busy_until():
                    self.roller_sfx_done = True
                    self.play_wav_file(FX_ROLLER, force=False, lock=True)
                elif getattr(self, "roller_sfx_done", True) and not getattr(self, "roller_muda_sfx_done", True) and now >= audio_busy_until():
                    self.roller_muda_sfx_done = True
                    self.set_bubble("MUDA MUDA MUDA!!", 3.6)
                    self.play_wav_file(FX_ROLLER_MUDA, force=False, lock=True)
                elif getattr(self, "roller_muda_sfx_done", True) and not getattr(self, "roller_punch_sfx_done", True) and now >= audio_busy_until():
                    self.roller_punch_sfx_done = True
                    self.play_wav_file(FX_PUNCH, force=False, lock=True)
                if random.random() < 0.6:
                    self.spawn("spark", 1)
            elif rt < 8.00:
                # Phase 4: Backflip off smoothly to dueling range
                p = (rt - 7.50) / 0.50
                back_x = x0 if abs(x0 - tx) > 120 else tx + (-self.dir) * 185.0
                self.x = max(min_x, min(max_x, tx + (back_x - tx) * p))
                self.hop_off = -48.0 * math.sin(p * math.pi)
            else:
                self.hop_off = 0.0
                self.roller_drop = None
        elif self.hop_off < 0 or self.hop_v != 0:
            self.hop_v += 1300.0 * dt
            self.hop_off += self.hop_v * dt
            if self.hop_off >= 0:
                self.hop_off = 0.0
                self.hop_v = 0.0

        if not self.dragging:
            if now < self.ko_until and self.state != "fly":
                self.state = "ko"
                self.y = floor_y
                if random.random() < 0.08:
                    self.spawn("star", 1)
            elif self.role in ("jotaro", "dio") and now < self.timestop_until:
                # Firmly grounded! Dynamic battle stance + Jotaro's finale finisher punch!
                self.y = floor_y
                el = now - self.timestop_start
                bt_now = now - self.battle_start_t if self.battle_until > now else 0.0
                rival_role = "dio" if self.role == "jotaro" else "jotaro"
                rival = next((p for p in getattr(self, "_peers_cache", ()) if p.get("role") == rival_role), None)
                if rival and not (self.role == "dio" and self.roller_drop is not None):
                    diff = rival.get("cx", 0) - (self.x + self.win_w / 2)
                    self.dir = 1 if diff >= 0 else -1
                    if abs(diff) > 215 and el > 1.8:
                        self.state = "walk"
                        self.x = max(min_x, min(max_x, self.x + self.dir * 130.0 * dt))
                    else:
                        self.state = "angry"
                else:
                    self.state = "angry" if (self.role == "dio" and self.roller_drop is not None) else "idle"
                if 2.6 <= el < 2.8 and self.ora_until < now:
                    self.ora_until = now + 4.5
                # Strictly audio-lock-chained acts: ZERO clip can EVER overlap or get skipped!
                # Act 2 (phase 1): DIO steps BACK slightly -> throws 8 frozen silver knives -> CHECKMATE -> release!
                if self.role == "dio" and self.battle_phase == 1 and 0.6 <= el < 1.5 and self.knife_throw is None:
                    self.state = "walk"
                    self.x = max(min_x, min(max_x, self.x - self.dir * 135.0 * dt))
                if self.role == "dio" and self.battle_phase == 1 and el >= 1.5 and self.knife_throw is None:
                    self.knife_throw = (now, 1 if self.dir >= 0 else -1)
                    self.knife_frozen = True
                    self.knife_release_t = None
                    self.set_bubble("Rasakan pisau ini!", 1.8)
                if self.role == "dio" and self.battle_phase == 1 and el >= 2.6 and not getattr(self, "checkmate_sfx_done", False) and now >= audio_busy_until():
                    self.checkmate_sfx_done = True
                    self.set_bubble("CHECKMATE!", 1.6)
                    self.play_wav_file(FX_CHECKMATE, force=False, lock=True)
                elif self.role == "dio" and self.battle_phase == 1 and getattr(self, "checkmate_sfx_done", False) and now >= audio_busy_until():
                    self.battle_phase = 2
                    self.knife_release_t = now
                    if rival:
                        self.emit_event("knife_release", rival.get("pid"))
                    self.set_bubble("WAKTU JALAN!", 1.4)
                    self.play_wav_file(FX_KNIVES, force=False, lock=True)
                # Act 4 (phase 3): DIO TS #2 (8.3s) -> dio_zawarudo -> trigger_roller() -> fx_roller -> fx_roller_muda -> fx_punch
                if self.role == "dio" and self.battle_phase == 3 and el >= 4.0 and self.roller_drop is None and now >= audio_busy_until():
                    self.battle_phase = 4
                    self.trigger_roller()
                # Act 5 (phase 5): Jotaro Finale TS -> jotaro_zawarudo -> fx_final_ora -> finisher hit (after audio finishes!)
                if self.role == "jotaro" and self.battle_phase == 5 and el >= 6.0 and not getattr(self, "final_ora_sfx_done", False) and now >= audio_busy_until():
                    self.final_ora_sfx_done = True
                    self.ora_until = now + 3.8
                    self.lunge_until = now + 0.35
                    self.set_bubble("ORA ORA ORAAAA!", 3.5)
                    self.play_wav_file(FX_FINAL_ORA, force=False, lock=True)
                elif self.role == "jotaro" and self.battle_phase == 5 and getattr(self, "final_ora_sfx_done", False) and now >= audio_busy_until() and rival:
                    self.battle_phase = 6
                    self.set_bubble("WAKTU JALAN!", 1.4)
                    self.ora_until = now + 1.4
                    self.lunge_until = now + 0.25
                    self.spawn("spark", 5)
                    self.spawn("slash", 3)
                    self.emit_event("battle_hit", rival.get("pid"), {"dmg": 100, "finisher": True})
                if random.random() < 0.16:
                    self.spawn("gogo", 1)
                if now < self.recoil_until:
                    self.x = max(min_x, min(max_x, self.x + self.recoil_dir * 95.0 * dt))
                sec = int(el)
                ts_max = 9 if self.role == "jotaro" else 7
                if sec != self._ts_last_sec and 1 <= sec <= ts_max and (self._ts_win is not None or not rival):
                    self._ts_last_sec = sec
                    tag = "ORA!" if self.role == "jotaro" else "MUDA!"
                    if 4 <= sec <= 5 and not (self.role == "dio" and self.battle_phase == 1):
                        self.set_bubble(f"{sec} DETIK! {tag}", 1.2)
                    elif self.role == "jotaro" and sec >= 7:
                        pass
                    elif not (self.role == "dio" and self.battle_phase in (1, 4)):
                        self.set_bubble(f"{sec} detik...", 1.2)
                if now < self.ora_until and random.random() < 0.45:
                    self.spawn("spark", 1)
                elif random.random() < 0.08:
                    self.spawn("spark", 1)
            elif self.role in ("jotaro", "dio") and now < self.battle_until:
                # Full Part 3 Finale: Clash (0-8s) -> DIO ZA WARUDO (8.2s) -> Road Roller (18.4s) -> Jotaro Finale ZA WARUDO (22.2s) -> MEGA LAUNCH!
                self.y = floor_y
                rival_role = "dio" if self.role == "jotaro" else "jotaro"
                rival = next((p for p in getattr(self, "_peers_cache", ()) if p.get("role") == rival_role), None)
                if now < self.recoil_until:
                    self.state = "angry"
                    self.x = max(min_x, min(max_x, self.x + self.recoil_dir * 115.0 * dt))
                elif rival and not (self.role == "dio" and self.roller_drop is not None):
                    rcx = rival.get("cx", 0)
                    my_cx = self.x + self.win_w / 2
                    diff = rcx - my_cx
                    self.dir = 1 if diff >= 0 else -1
                    duel_dist = 270.0
                    if now < self.lunge_until:
                        self.state = "angry"
                        self.x = max(min_x, min(max_x, self.x + self.dir * 145.0 * dt))
                    elif abs(diff) > duel_dist + 12:
                        self.state = "walk"
                        step = min(abs(diff) - duel_dist, 165.0 * dt)
                        self.x = max(min_x, min(max_x, self.x + self.dir * step))
                    elif abs(diff) < duel_dist - 22:
                        self.state = "angry"
                        step = min(duel_dist - abs(diff), 105.0 * dt)
                        self.x = max(min_x, min(max_x, self.x - self.dir * step))
                    else:
                        self.state = "angry"
                        sway = math.sin(now * 6.5) * 28.0
                        self.x = max(min_x, min(max_x, self.x + sway * dt))
                else:
                    self.state = "angry"
                bt = now - self.battle_start_t
                # Strictly audio-lock-chained acts: DIO stops time ONLY ONCE (6.0s knives), then aerial Road Roller!
                if self.role == "dio" and self.battle_phase == 0 and bt >= 7.5 and now >= audio_busy_until():
                    self.battle_phase = 1
                    self.trigger_timestop(dur=6.0, force_audio=False)
                elif self.role == "dio" and self.battle_phase == 2 and not getattr(self, "barrage2_sfx_done", False) and now >= audio_busy_until():
                    self.barrage2_sfx_done = True
                    self.ora_until = max(self.ora_until, now + 3.5)
                    self.set_bubble("MUDA MUDA!", 2.5)
                    self.play_wav_file(FX_BARRAGE2, force=False, lock=True)
                elif self.role == "dio" and self.battle_phase == 2 and getattr(self, "barrage2_sfx_done", False) and not getattr(self, "wryyy_sfx_done", False) and now >= audio_busy_until():
                    self.wryyy_sfx_done = True
                    self.hop(240)
                    self.set_bubble("WRYYYYYYY!!", 2.8)
                    self.play_wav_file(FX_WRYYY, force=False, lock=True)
                elif self.role == "dio" and self.battle_phase == 2 and getattr(self, "wryyy_sfx_done", False) and not getattr(self, "barrage_sfx_done", False) and now >= audio_busy_until():
                    self.barrage_sfx_done = True
                    self.ora_until = max(self.ora_until, now + 2.2)
                    self.play_wav_file(FX_BARRAGE, force=False, lock=True)
                elif self.role == "dio" and self.battle_phase == 2 and getattr(self, "barrage_sfx_done", False) and now >= self.timestop_until and now >= audio_busy_until():
                    self.battle_phase = 4
                    self.trigger_roller()
                elif self.role == "jotaro" and self.battle_phase < 5 and bt >= 28.0 and now >= self.frozen_until and now >= self.timestop_until and now >= audio_busy_until():
                    self.battle_phase = 5
                    self.roller_drop = None
                    self.trigger_timestop(finale=True, dur=12.6, force_audio=False)
                elif now >= self.next_battle_hit and rival and abs(rival.get("cx", 0) - (self.x + self.win_w / 2)) < 255:
                    self.next_battle_hit = now + random.uniform(1.3, 1.8)
                    move = random.choice(["rush", "dash", "heavy"])
                    # Keep both fighters alive through the choreographed Time Stop & Road Roller!
                    max_dmg = 8 if bt < 19.0 else 28
                    dmg = random.randint(min(6, max_dmg), max_dmg)
                    if move in ("dash", "heavy"):
                        self.lunge_until = now + 0.18
                    if move == "heavy":
                        self.hop(235)
                        self.spawn("star", 2)
                    else:
                        self.spawn("spark", 3)
                    self.ora_until = max(self.ora_until, now + 1.4)
                    self.emit_event("battle_hit", rival.get("pid"), {"dmg": dmg})
                    if random.random() < 0.45:
                        if move == "heavy":
                            self.set_bubble("WRYYYYY!" if self.role == "dio" else "ORA!", 1.3)
                        else:
                            self.set_bubble("MUDA MUDA!" if self.role == "dio" else "ORA ORA!", 1.4)
                if random.random() < 0.18:
                    self.spawn("gogo", 1)
                if random.random() < 0.25:
                    self.spawn("spark", 1)
            elif self.state == "fly":
                self.vy += 1200.0 * dt
                self.x += self.vx * dt
                self.y += self.vy * dt
                if self.x < min_x:
                    self.x = min_x; self.vx = abs(self.vx) * 0.6
                elif self.x > max_x:
                    self.x = max_x; self.vx = -abs(self.vx) * 0.6
                if self.y >= floor_y:
                    self.y = floor_y
                    if abs(self.vy) > 180:
                        self.vy = -self.vy * 0.35
                        self.vx *= 0.65
                        self.play_sfx(1)
                    else:
                        self.vy = 0.0
                        self.vx = 0.0
                        self.state = "idle"
            elif now < self.podium_until:
                self.state = "speech"
                if self.role == "bos" and self.pidato_start_t > 0:
                    elapsed_p = now - self.pidato_start_t
                    active_sub = PIDATO_SUBTITLES[0][1]
                    for st, txt in PIDATO_SUBTITLES:
                        if elapsed_p >= st:
                            active_sub = txt
                    if self.bubble_text != active_sub:
                        self.bubble_text = active_sub
                        self.bubble_until = self.podium_until
            elif now < self.dance_until:
                self.state = "dance"
                if now < self.itb_groove_until and self.itb_groove_x0 is not None:
                    # Smooth left-right sway while the DJ Tante beat plays!
                    sway = math.sin(now * 8.0) * 16.0
                    self.x = max(min_x, min(max_x, self.itb_groove_x0 + sway))
                    self.dir = 1 if math.cos(now * 8.0) >= 0 else -1
                    if random.random() < 0.22:
                        self.spawn("note_rgb", 1)
                else:
                    if random.random() < 0.07:
                        self.spawn("confetti", 1)
                if self.hop_off == 0 and random.random() < 0.06:
                    self.hop(150)
            elif now < self.reza_mad_until and self.reza_mad_x0 is not None:
                # Full angry tantrum shake + wild arm waves + furious hops!
                self.state = "angry"
                shake = math.sin(now * 28.0) * 6.0
                self.x = max(min_x, min(max_x, self.reza_mad_x0 + shake))
                if self.hop_off == 0 and random.random() < 0.25:
                    self.hop(220)
                if random.random() < 0.2:
                    self.spawn("spark", 1)
            elif now < self.action_until:
                self.state = "action"
                if self.role == "bakso":
                    self.x += self.dir * 38.0 * dt
                    if self.x < min_x:
                        self.x = min_x; self.dir = 1
                    elif self.x > max_x:
                        self.x = max_x; self.dir = -1
            elif now < self.follow_until and self.follow_x is not None:
                # Actively walk in 2D toward speaker / escort / group target!
                p_top_y = self.wt - (self.win_h - 13 * self.unit - 28) + 60
                cx = self.x + self.win_w / 2
                dx = self.follow_x - cx
                dy = (self.follow_y - self.y) if self.follow_y is not None else 0.0
                dist_f = math.hypot(dx, dy)
                if dist_f > 18:
                    self.state = "walk"
                    if abs(dx) > 4:
                        self.dir = 1 if dx > 0 else -1
                    speed = min(dist_f * 3.0, 155.0 * spd_mult)
                    self.x = max(min_x, min(max_x, self.x + (dx / dist_f) * speed * dt))
                    self.y = max(p_top_y, min(floor_y, self.y + (dy / dist_f) * speed * dt))
                else:
                    self.state = "idle"
                    self.dir = self.follow_face or 1
                    if self.hop_off == 0 and random.random() < 0.05:
                        self.hop(155)
            else:
                # Free 2D roaming anywhere across the ENTIRE desktop (all directions!)
                pad_x = (self.win_w - 18 * self.unit) / 2
                p_left_x = self.wl - pad_x + 4
                p_right_x = self.wr - self.win_w + pad_x - 4
                p_top_y = self.wt - (self.win_h - 13 * self.unit - 28) + 60
                self.y = max(p_top_y, min(floor_y, self.y))
                if now >= self.next_event:
                    self.next_event = now + random.uniform(26.0, 48.0)
                    if self.role in ("reza", "ladesh", "jotaro", "dio"):
                        pass
                    else:
                        pool = ["speech", "dance", "action", "action", "peek"] if self.role == "bos" else ["dance", "action", "action", "peek"]
                        ev = random.choice(pool)
                        if ev == "speech":
                            self.start_speech()
                        elif ev == "dance":
                            self.start_dance()
                        elif ev == "action":
                            self.start_role_action()
                        else:
                            self.say_role("peek", 3.8)
                            self.hop(200)
                            self.play_sfx(0)
                elif now >= self.next_walk:
                    if self.state == "walk":
                        self.state = "idle"
                        self.vx = 0.0
                        self.vy = 0.0
                        self.next_walk = now + random.uniform(1.8, 4.2)
                    else:
                        self.state = "walk"
                        ang = random.uniform(0, math.tau)
                        spd = random.uniform(52.0, 92.0) * spd_mult
                        self.vx = math.cos(ang) * spd
                        self.vy = math.sin(ang) * spd
                        self.dir = 1 if self.vx >= 0 else -1
                        self.next_walk = now + random.uniform(2.5, 6.0)
                if self.state == "walk":
                    nx = self.x + self.vx * dt
                    ny = self.y + self.vy * dt
                    ncx = nx + self.win_w / 2
                    ncy = ny + self.win_h / 2
                    blocked = False
                    for p in getattr(self, "_peers_cache", ()):
                        pcx = p.get("cx", ncx)
                        pcy = p.get("cy", ncy)
                        min_sep = (role_pad(self.role) + role_pad(p.get("role", "bos"))) // 2
                        cur_d = math.hypot((self.x + self.win_w / 2) - pcx, (self.y + self.win_h / 2) - pcy)
                        new_d = math.hypot(ncx - pcx, ncy - pcy)
                        if new_d < min_sep and new_d < cur_d:
                            blocked = True
                            self.vx = -self.vx
                            self.vy = -self.vy
                            self.dir = 1 if self.vx >= 0 else -1
                            break
                    if not blocked:
                        self.x = nx
                        self.y = ny
                    if self.x <= p_left_x:
                        self.x = p_left_x; self.vx = abs(self.vx); self.dir = 1
                    elif self.x >= p_right_x:
                        self.x = p_right_x; self.vx = -abs(self.vx); self.dir = -1
                    if self.y <= p_top_y:
                        self.y = p_top_y; self.vy = abs(self.vy)
                    elif self.y >= floor_y:
                        self.y = floor_y; self.vy = -abs(self.vy)
            self.apply_pos()

        self.particles = [p for p in self.particles if now - p["born"] < p["dur"]]
        if self.bubble_text and now >= self.bubble_until:
            self.bubble_text = None

        self.draw(now)
        self.root.after(33, self.tick)

    def draw(self, now):
        c = self.canvas
        c.delete("all")
        s = self.unit
        _, body, eye = PALETTES[self.pal_idx]
        blush = mix_hex(body, "#ff4f79", 0.5)

        pet_w = 18 * s
        pet_h = 13 * s
        ox = (self.win_w - pet_w) / 2
        floor_oy = self.win_h - pet_h - 28  # leave clean room for retro hover tag
        oy = floor_oy + self.hop_off

        def px(x0, y0, x1, y1, color):
            c.create_rectangle(
                ox + x0 * s, oy + y0 * s, ox + x1 * s, oy + y1 * s,
                fill=color, outline=""
            )

        def fr(x0, y0, x1, y1, color):
            c.create_rectangle(
                ox + x0 * s, floor_oy + y0 * s, ox + x1 * s, floor_oy + y1 * s,
                fill=color, outline=""
            )

        # Wider sturdy frame for Clawd Kekar and gemoy upright Presiden!
        if self.role == "kekar":
            left, right, top, bottom = 1.5, 16.5, 2.5, 10
        elif self.role == "bos":
            left, right, top, bottom = 2.0, 16.0, 2.8, 10.2
        else:
            left, right, top, bottom = 3, 15, 3, 10

        legs = "normal"
        arms = "normal"
        eyes = self.expr if now < self.expr_until else "normal"
        if eyes == "normal" and now < self.blink_until:
            eyes = "blink"

        if self.state == "walk" or (self.state == "action" and self.role == "bakso"):
            legs = "walk1" if int(now * 6) % 2 == 0 else "walk2"
        elif self.state in ("drag", "fly"):
            legs = "dangle"
            arms = "up"
        elif self.state == "ko":
            legs = "tuck"
            top += 1.6
            bottom += 1.6
        elif self.state == "speech":
            arms = "wave2" if int(now * 4) % 2 == 0 else "normal"
        elif self.state == "angry":
            arms = "up" if int(now * 10) % 2 == 0 else "wave1"
            legs = "walk1" if int(now * 10) % 2 == 0 else "walk2"
        elif self.state == "dance":
            arms = "wave1" if int(now * 6) % 2 == 0 else "wave2"
            legs = "walk1" if int(now * 6) % 2 == 0 else "walk2"
        elif self.state == "action" and self.role == "kekar":
            arms = "up" if int(now * 3.5) % 2 == 0 else "normal"

        # Legs (Presiden, Mayor Ucup, Paspampres wear neat black shoes; KO tucks legs comically)
        heights = {"walk1": [1, 2, 1, 2], "walk2": [2, 1, 2, 1], "dangle": [3, 3, 3, 3], "tuck": [1, 1, 1, 1]}.get(legs, [2, 2, 2, 2])
        for col, h in zip([left + 1, left + 3, right - 4, right - 2], heights):
            leg_col = "#16181e" if self.role == "ucup" else body
            px(col, bottom, col + 1, bottom + h, leg_col)
            if self.role in ("bos", "ucup", "bodyguard"):
                px(col - 0.1, bottom + h - 0.8, col + 1.1, bottom + h, "#181a20")

        # Arms
        la, ra = arms, arms
        if arms == "wave1":
            la, ra = "up", "normal"
        elif arms == "wave2":
            la, ra = "normal", "up"
        if la == "up":
            px(left - 2, top - 1, left - 1, top + 3, body)
            px(left - 1, top + 2, left, top + 3, body)
        else:
            px(left - 2, top + 3, left, top + 5, body)
        if ra == "up":
            px(right + 1, top - 1, right + 2, top + 3, body)
            px(right, top + 2, right + 1, top + 3, body)
        else:
            px(right, top + 3, right + 2, top + 5, body)

        # Body (brief crisp white flash when hit by heavy Stand punch!)
        draw_body = "#ffffff" if now < self.flash_until else body
        px(left, top, right, bottom, draw_body)

        # Jotaro + Star Platinum (flips cleanly to face opponent!)
        if self.role == "jotaro":
            stopped = now < self.timestop_until
            attacking = now < self.ora_until
            facing = 1 if self.dir >= 0 else -1
            sp_hover = math.sin(now * 3.5) * 1.1
            sp_w = 11.2
            sp_gap = 8.4 if (attacking or now < self.battle_until) else 1.8
            sp_x = (right + sp_gap) if facing > 0 else (left - sp_w - sp_gap)
            sp_y = top - 3.6 + sp_hover
            sp_skin = "#6b85c9" if stopped else "#6d63bd"
            sp_dk = "#455b99" if stopped else "#4c4294"
            sp_gold = "#a8e6ff" if stopped else "#f2c94c"
            sp_scarf = "#8e78ff" if stopped else "#e85535"
            sp_glove = "#4e9682" if stopped else "#1f6e43"
            sp_hair = "#1e1b2b" if stopped else "#15141c"
            def sp(x0, y0, x1, y1, col):
                px(sp_x + x0, sp_y + y0, sp_x + x1, sp_y + y1, col)
            sp(2.0, -2.0, 3.8, 1.4, sp_hair)
            sp(3.8, -3.2, 5.8, 1.4, sp_hair)
            sp(5.8, -2.5, 7.8, 1.4, sp_hair)
            sp(7.8, -1.5, 9.6, 1.8, sp_hair)
            sp(-0.8, 4.0, 1.6, 6.2, sp_skin)
            sp(-1.8, 3.8, -0.3, 6.4, sp_glove)
            sp(-1.4, 4.3, -0.8, 5.8, sp_gold)
            sp(9.6, 4.0, 11.8, 6.2, sp_skin)
            sp(11.2, 3.8, 12.8, 6.4, sp_glove)
            sp(11.6, 4.3, 12.2, 5.8, sp_gold)
            sp(1.6, 1.4, 9.6, 8.8, sp_skin)
            sp(1.6, 4.8, 9.6, 8.8, sp_dk)
            sp(0.4, 2.5, 2.6, 4.6, sp_gold)
            sp(8.6, 2.5, 10.8, 4.6, sp_gold)
            sp(2.0, 7.6, 9.2, 8.9, sp_gold)
            sp(1.8, 3.7, 9.4, 4.9, sp_scarf)
            sp(1.6, 0.9, 9.6, 1.9, sp_gold)
            sp(5.0, 0.7, 6.2, 2.1, "#38d9a9")
            sp(3.0, 2.4, 4.2, 3.3, "#181822")
            sp(7.0, 2.4, 8.2, 3.3, "#181822")
            sp(3.3, 2.6, 3.9, 3.0, "#a8f5ff")
            sp(7.3, 2.6, 7.9, 3.0, "#a8f5ff")
            # Spiritual waist hover aura legs
            sp(2.8, 8.9, 4.4, 10.6, sp_dk)
            sp(6.6, 8.9, 8.2, 10.6, sp_dk)
            # Rapid ORA ORA punching fist barrage aimed toward facing direction!
            if attacking:
                for fi in range(4):
                    phase = (now * 24.0 + fi * 1.7) % 1.0
                    if facing > 0:
                        fx = 10.2 + phase * 11.5
                    else:
                        fx = -3.0 - phase * 11.5
                    fy = 2.0 + (fi % 3) * 2.1 + math.sin(now * 30.0 + fi) * 0.9
                    sp(fx, fy, fx + 2.6, fy + 2.0, sp_glove)
                    if facing > 0:
                        sp(fx + 1.8, fy + 0.3, fx + 2.6, fy + 1.7, sp_gold)
                    else:
                        sp(fx, fy + 0.3, fx + 0.8, fy + 1.7, sp_gold)

        # DIO + The World (flips cleanly to face Jotaro!)
        if self.role == "dio":
            stopped = now < self.timestop_until
            attacking = now < self.ora_until
            facing = 1 if self.dir >= 0 else -1
            tw_hover = math.sin(now * 3.5) * 1.1
            tw_w = 12.0
            tw_gap = 8.4 if (attacking or now < self.battle_until) else 1.8
            tw_x = (right + tw_gap) if facing > 0 else (left - tw_w - tw_gap)
            tw_y = top - 3.6 + tw_hover
            tw_gold = "#a6c8e0" if stopped else "#f5d042"
            tw_dk = "#5a7899" if stopped else "#c99b1e"
            tw_hi = "#d8f3ff" if stopped else "#ffef96"
            tw_green = "#52d1a0" if stopped else "#76c938"
            tw_grey = "#8a99ab" if stopped else "#d2d6dc"
            def tw(x0, y0, x1, y1, col):
                px(tw_x + x0, tw_y + y0, tw_x + x1, tw_y + y1, col)
            tw(1.6, -1.6, 10.4, 0.8, tw_hi)
            tw(2.0, 0.8, 10.0, 2.2, tw_gold)
            tw(2.6, 2.2, 9.4, 3.6, tw_dk)
            tw(3.2, 2.2, 4.8, 3.0, "#1c1810")
            tw(7.2, 2.2, 8.8, 3.0, "#1c1810")
            tw(3.8, 2.4, 4.4, 2.8, "#ff595e" if not stopped else "#fff3b0")
            tw(7.6, 2.4, 8.2, 2.8, "#ff595e" if not stopped else "#fff3b0")
            tw(0.2, 2.4, 2.8, 5.8, tw_grey)
            tw(9.2, 2.4, 11.8, 5.8, tw_grey)
            tw(0.6, 2.0, 2.4, 3.0, tw_dk)
            tw(9.6, 2.0, 11.4, 3.0, tw_dk)
            tw(-1.0, 4.6, 1.8, 6.8, tw_gold)
            tw(-2.0, 4.4, -0.4, 7.0, tw_hi)
            tw(-1.6, 5.2, -0.8, 6.2, "#1c1810")
            tw(10.2, 4.6, 12.6, 6.8, tw_gold)
            tw(11.8, 4.4, 13.6, 7.0, tw_hi)
            tw(12.2, 5.2, 13.0, 6.2, "#1c1810")
            tw(2.0, 3.4, 10.0, 8.8, tw_gold)
            tw(2.0, 5.6, 10.0, 8.8, tw_dk)
            tw(2.2, 7.6, 9.8, 8.8, tw_green)
            tw(5.2, 7.4, 6.8, 9.0, tw_hi)
            tw(3.0, 8.9, 4.6, 10.8, tw_dk)
            tw(7.4, 8.9, 9.0, 10.8, tw_dk)
            tw(3.1, 10.0, 4.5, 10.8, tw_green)
            tw(7.5, 10.0, 8.9, 10.8, tw_green)
            if attacking and not (self.roller_drop is not None and 1.55 <= (now - self.roller_drop) < 7.50):
                for fi in range(6):
                    phase = (now * 26.0 + fi * 1.4) % 1.0
                    if facing > 0:
                        fx = 10.2 + phase * 12.5
                    else:
                        fx = -3.0 - phase * 12.5
                    fy = 1.6 + (fi % 3) * 2.2 + math.sin(now * 34.0 + fi) * 1.0
                    tw(fx, fy, fx + 2.6, fy + 2.0, tw_gold)
                    if facing > 0:
                        tw(fx + 1.8, fy + 0.3, fx + 2.6, fy + 1.7, tw_hi)
                    else:
                        tw(fx, fy + 0.3, fx + 0.8, fy + 1.7, tw_hi)
            # Iconic DOUBLE FAN of 8 gleaming silver pixel knives (smooth freeze -> exact unfreeze travel!)
            if self.knife_throw is not None:
                kt = now - self.knife_throw[0]
                if stopped and self.knife_release_t is None:
                    travel = min(kt, 0.45)
                    alive = True
                else:
                    if self.knife_release_t is None:
                        self.knife_release_t = now
                    after = max(0.0, now - self.knife_release_t)
                    travel = (0.45 if self.knife_frozen else 0.0) + after
                    alive = after < 1.35
                if alive:
                    kd = self.knife_throw[1]
                    for ki in range(8):
                        row = ki % 4
                        col = ki // 4
                        kx = (right + 2.5 - col * 3.8 if kd > 0 else left - 6.8 + col * 3.8) + kd * (travel * 28.0)
                        ky = top - 1.2 + row * 2.1 + col * 0.9 + (0.0 if (stopped and self.knife_release_t is None) else math.sin(travel * 10.0 + ki) * 0.35)
                        px(kx, ky, kx + 3.6, ky + 0.9, "#a8e6ff" if (stopped and self.knife_release_t is None) else "#e2e8f0")
                        tip = kx + 3.6 if kd > 0 else kx - 0.9
                        px(tip, ky + 0.2, tip + 0.9, ky + 0.7, "#ffffff")
                else:
                    self.knife_throw = None
                    self.knife_release_t = None
                    self.knife_frozen = False

        # Role outfits (drawn over body, under eyes)
        mid = (left + right) / 2
        if self.role == "bodyguard":
            px(left, top + 4, right, bottom, "#1b1d24")       # black suit
            px(mid - 1.5, top + 4, mid + 1.5, bottom, "#ffffff")  # white shirt V
            px(mid - 0.5, top + 4.5, mid + 0.5, bottom - 0.5, "#d63031")  # red tie
            px(left - 0.2, top + 4.5, left + 0.5, top + 6, "#8c9eff")     # earpiece wire
        elif self.role == "ucup":
            # Mayor Ucup (Mayor Teddy style): crisp white long-sleeve shirt, black pants, chunky black watch!
            shirt = "#f4f6f9"
            shade = "#d4dce6"
            px(left - 0.2, top + 3.6, right + 0.2, bottom - 1.0, shirt)     # crisp white shirt
            px(left - 0.2, top + 3.6, left + 1.2, bottom - 1.0, shade)      # subtle left crease
            px(right - 1.2, top + 3.6, right + 0.2, bottom - 1.0, shade)    # subtle right crease
            px(left - 2.0, top + 3.0, left, top + 5.0, shirt)               # white left sleeve
            px(right, top + 3.0, right + 2.0, top + 5.0, shirt)             # white right sleeve
            # Chunky black wristwatch (signature detail on wrist!)
            px(left - 1.8, top + 4.3, left - 0.6, top + 5.1, "#14161b")
            px(left - 1.4, top + 4.5, left - 0.9, top + 4.9, "#3d4657")
            # Sharp pointed white collar + front placket & tiny dark buttons
            px(mid - 2.0, top + 3.4, mid - 0.4, top + 4.3, "#ffffff")
            px(mid + 0.4, top + 3.4, mid + 2.0, top + 4.3, "#ffffff")
            px(mid - 0.3, top + 4.0, mid + 0.3, bottom - 1.0, shade)
            px(mid - 0.2, top + 5.0, mid + 0.2, top + 5.4, "#2c3442")
            px(mid - 0.2, top + 6.4, mid + 0.2, top + 6.8, "#2c3442")
            px(mid - 0.2, top + 7.8, mid + 0.2, top + 8.2, "#2c3442")
            # Black trousers waistband + lower hem matching neat black legs
            px(left - 0.2, bottom - 1.1, right + 0.2, bottom, "#16181e")
            px(mid - 0.9, bottom - 1.1, mid + 0.9, bottom - 0.6, "#3b4252")  # small dark belt buckle
        elif self.role in ITB_ROLES:
            # Iconic dark-teal ITB almet (exact campus color!) + black inner shirt + gold buttons & Ganesha crest
            teal = "#1d4f60"
            teal_hi = "#286578"
            teal_dk = "#133744"
            gold = "#f2c94c"
            px(left - 0.3, top + 3.8, right + 0.3, bottom, teal)             # full teal almet torso
            px(left - 2.0, top + 3.2, left, top + 5.2, teal_hi)              # left sleeve
            px(right, top + 3.2, right + 2.0, top + 5.2, teal_hi)            # right sleeve
            # Small shiny gold cuff buttons
            px(left - 1.6, top + 4.4, left - 1.1, top + 4.9, gold)
            px(right + 1.1, top + 4.4, right + 1.6, top + 4.9, gold)
            # Clean plain black inner shirt (NOT white/yellow tie!)
            px(mid - 1.6, top + 3.8, mid + 1.6, bottom, "#181a20")
            # Crisp open dark-teal jacket lapels framing the black inner tee
            px(mid - 2.5, top + 3.8, mid - 1.6, top + 6.4, teal_dk)
            px(mid + 1.6, top + 3.8, mid + 2.5, top + 6.4, teal_dk)
            # Gold front jacket buttons (neatly inside left lapel)
            px(mid - 2.3, top + 4.4, mid - 1.7, top + 5.0, gold)
            px(mid - 2.3, top + 5.6, mid - 1.7, top + 6.2, gold)
            # Iconic circular gold Ganesha crest on viewer's right chest pocket
            px(right - 3.6, top + 4.3, right - 1.2, top + 6.7, gold)
            px(right - 3.1, top + 4.8, right - 1.7, top + 6.2, teal_dk)
            px(right - 2.7, top + 5.2, right - 2.1, top + 5.8, gold)
            # Unique campus accessory per ITB member!
            if self.role == "itb2":
                # White architecture blueprint tube (tabung gambar) strapped cleanly beside right side!
                px(right + 1.2, top - 1.0, right + 3.4, bottom - 0.2, "#f1f5f9")
                px(right + 1.0, top - 1.4, right + 3.6, top - 0.6, "#1e293b")
                px(right + 1.2, bottom - 0.6, right + 3.4, bottom, "#0ea5e9")
            elif self.role == "itb3":
                # Stylish red-white lanyard ID card hanging over black inner tee
                px(mid - 0.8, top + 3.8, mid - 0.2, top + 6.8, "#ef4444")
                px(mid + 0.2, top + 3.8, mid + 0.8, top + 6.8, "#f8fafc")
                px(mid - 1.1, top + 6.6, mid + 1.1, top + 8.6, "#f8fafc")
                px(mid - 0.8, top + 7.1, mid + 0.8, top + 8.1, "#38bdf8")
        elif self.role == "bakso":
            px(left + 1.5, top + 4.2, right - 1.5, bottom, "#f7f9fc")  # white apron
            px(left + 1.5, top + 4.2, right - 1.5, top + 5.0, "#dce3ec")
        elif self.role == "kurir":
            px(left, top + 4, right, bottom, "#16a34a")       # ojol green jacket
            px(left, top + 7.2, right, top + 8.0, "#e2f7e9")  # reflector strip
            px(mid - 0.6, top + 4, mid + 0.6, bottom, "#111827")  # zipper
        elif self.role == "barista":
            px(left + 1.2, top + 4.2, right - 1.2, bottom, "#5c3a21")  # brown apron
            px(mid - 2.0, bottom - 2.5, mid + 2.0, bottom - 0.6, "#432815")
        elif self.role == "mc":
            px(left, top + 4, right, bottom, "#22314f")       # navy blazer
            px(mid - 1.5, top + 4, mid + 1.5, bottom, "#ffffff")
            px(mid - 1.5, top + 4.5, mid + 1.5, top + 5.5, "#ffd24d")  # gold bowtie
        elif self.role == "dio":
            stopped = now < self.timestop_until
            d_yel = "#9ec4d9" if stopped else "#f0c94b"
            d_ydk = "#5e7e99" if stopped else "#c79b26"
            d_blk = "#161b26" if stopped else "#15151b"
            d_grn = "#5ee6ad" if stopped else "#74cc31"
            px(left - 0.2, top + 3.6, right + 0.2, bottom, d_yel)
            px(left - 2.0, top + 3.2, left, top + 5.2, d_yel)
            px(right, top + 3.2, right + 2.0, top + 5.2, d_yel)
            px(mid - 2.6, top + 3.6, mid + 2.6, bottom, d_blk)
            px(left, bottom - 1.2, right, bottom - 0.1, d_grn)
            px(mid - 0.9, bottom - 1.6, mid + 0.9, bottom + 0.1, d_grn)
            px(mid - 0.5, bottom - 1.2, mid + 0.5, bottom - 0.3, d_yel)
            px(left + 1.0, bottom + 0.8, left + 2.0, bottom + 1.5, d_grn)
            px(right - 2.0, bottom + 0.8, right - 1.0, bottom + 1.5, d_grn)
            px(left - 0.5, top + 4.4, left + 0.2, top + 5.2, d_ydk)
        elif self.role == "jotaro":
            stopped = now < self.timestop_until
            j_coat = "#141928" if stopped else "#16161e"
            j_hi = "#2a3554" if stopped else "#292936"
            j_shirt = "#564385" if stopped else "#8f2942"
            j_gold = "#b8e8ff" if stopped else "#f2c94c"
            px(left - 0.2, top + 3.6, right + 0.2, bottom, j_coat)      # gakuran coat
            px(left - 2.0, top + 3.2, left, top + 5.2, j_coat)
            px(right, top + 3.2, right + 2.0, top + 5.2, j_coat)
            px(mid - 1.5, top + 3.6, mid + 1.5, bottom, j_shirt)        # maroon tee
            px(left - 0.2, top + 3.3, left + 2.4, top + 4.4, j_hi)      # high collar
            px(right - 2.4, top + 3.3, right + 0.2, top + 4.4, j_hi)
            px(left + 1.6, top + 3.8, left + 3.6, top + 4.5, j_gold)
            px(left + 3.0, top + 4.4, mid - 0.8, top + 5.0, j_gold)
            px(mid - 1.0, top + 4.7, mid + 1.4, top + 5.3, j_gold)
            px(mid + 1.2, top + 4.2, right - 2.0, top + 4.8, j_gold)
            px(left + 1.1, top + 5.3, left + 1.7, top + 5.9, j_gold)
            px(left + 1.1, top + 6.4, left + 1.7, top + 7.0, j_gold)
        elif self.role == "proklamator":
            px(left, top + 4, right, bottom, "#f5f5f5")       # white jas
            px(mid - 1.3, top + 4, mid + 1.3, bottom, "#1f242d")  # black tie panel
            px(left + 1.5, top + 5.2, left + 3.0, top + 6.2, "#e53935")  # merah-putih pin
            px(left + 1.5, top + 6.2, left + 3.0, top + 7.0, "#ffffff")
        elif self.role in ("reza", "ladesh"):
            px(left, top + 3.8, right, bottom, "#f7f7f7")     # white graphic tee
            px(left, bottom - 1.2, right, bottom, "#d1d5db")  # light shorts/pants
            if self.role == "reza":
                # Minimal red/black graphic print like Reza's tee
                px(mid - 2.0, top + 5.0, mid + 2.0, top + 7.8, "#222228")
                px(mid - 0.6, top + 5.4, mid + 0.6, top + 7.4, "#e53935")
            else:
                # Dark horizontal band graphic like Ladesh's tee
                px(left + 1.8, top + 5.2, right - 1.8, top + 7.0, "#26262e")
        elif self.role == "bos":
            # Iconic khaki safari shirt (distinct from warmer face!) + epaulettes + 4 flap pockets + buttons + gold pin
            kh = "#dcd0b0"
            kh_hi = "#e8dec3"
            kh_dk = "#a89872"
            gold = "#f2c94c"
            # Full safari torso & sleeves
            px(left - 0.2, top + 3.6, right + 0.2, bottom, kh)
            px(left - 2.0, top + 3.2, left, top + 5.2, kh_hi)
            px(right, top + 3.2, right + 2.0, top + 5.2, kh_hi)
            # Shoulder epaulettes
            px(left - 0.4, top + 3.4, left + 2.6, top + 4.1, kh_hi)
            px(right - 2.6, top + 3.4, right + 0.4, top + 4.1, kh_hi)
            px(left + 0.1, top + 3.6, left + 0.6, top + 4.0, kh_dk)
            px(right - 0.6, top + 3.6, right - 0.1, top + 4.0, kh_dk)
            # Pointed collar lapels
            px(mid - 2.2, top + 3.6, mid - 0.5, top + 4.4, kh_hi)
            px(mid + 0.5, top + 3.6, mid + 2.2, top + 4.4, kh_hi)
            px(mid - 0.5, top + 3.6, mid + 0.5, top + 4.3, "#c49c7b")  # slight neck V
            # Center button placket & tiny buttons
            px(mid - 0.35, top + 4.3, mid + 0.35, bottom, kh_dk)
            for by_i in (4.8, 5.8, 6.8):
                px(mid - 0.2, top + by_i, mid + 0.2, top + by_i + 0.4, kh_hi)
            # 4 iconic flap pockets (2 chest + 2 lower hip)
            for px0, px1 in ((left + 1.1, mid - 1.3), (mid + 1.3, right - 1.1)):
                px(px0, top + 4.7, px1, top + 5.6, kh_hi)       # upper flap
                px(px0, top + 5.6, px1, top + 5.9, kh_dk)       # upper shadow
                px(px0 - 0.2, top + 6.2, px1 + 0.2, top + 7.1, kh_hi)  # lower flap
                px(px0 - 0.2, top + 7.1, px1 + 0.2, top + 7.4, kh_dk)  # lower shadow
            # Single tiny gold circular pin on viewer's right upper chest
            px(right - 2.8, top + 4.0, right - 1.8, top + 4.8, gold)
        elif self.role == "kekar":
            # Subtle pec/abs shading for extra buff vibe
            tone = mix_hex(body, "#5a3020", 0.28)
            px(left + 2.5, bottom - 3.5, mid - 0.5, bottom - 2.6, tone)
            px(mid + 0.5, bottom - 3.5, right - 2.5, bottom - 2.6, tone)
            px(mid - 1.5, bottom - 1.8, mid + 1.5, bottom - 1.0, tone)

        # Eyes
        look = self.dir if self.state == "walk" else 0
        ey = top + 1.8
        for cx_e in (left + 3 + look, right - 4 + look):
            if eyes == "blink":
                px(cx_e, ey + 1, cx_e + 1, ey + 2, eye)
            elif eyes == "happy":
                px(cx_e - 1, ey + 1, cx_e, ey + 2, eye)
                px(cx_e, ey, cx_e + 1, ey + 1, eye)
                px(cx_e + 1, ey + 1, cx_e + 2, ey + 2, eye)
            elif eyes == "surprised":
                px(cx_e, ey - 1, cx_e + 1, ey + 2, eye)
            elif eyes == "dizzy":
                px(cx_e - 1, ey, cx_e, ey + 1, "#c0392b")
                px(cx_e + 1, ey, cx_e + 2, ey + 1, "#c0392b")
                px(cx_e, ey + 1, cx_e + 1, ey + 2, "#c0392b")
                px(cx_e - 1, ey + 2, cx_e, ey + 3, "#c0392b")
                px(cx_e + 1, ey + 2, cx_e + 2, ey + 3, "#c0392b")
            elif eyes == "angry":
                px(cx_e, ey, cx_e + 1, ey + 2, eye)
                brow = cx_e - 1 if cx_e < mid else cx_e + 1
                px(brow, ey - 1, brow + 1, ey, "#c0392b")
            else:
                px(cx_e, ey, cx_e + 1, ey + 2, eye)
            if eyes == "happy":
                if cx_e < mid:
                    px(cx_e - 2, ey + 2, cx_e, ey + 3, blush)
                else:
                    px(cx_e + 1, ey + 2, cx_e + 3, ey + 3, blush)

        # Role headwear & eyewear
        if self.role == "bos":
            # Taller, slightly tapered iconic jet-black peci (songkok)
            px(left + 2.4, top - 1.4, right - 2.4, top + 0.2, "#121216")
            px(left + 2.8, top - 2.8, right - 2.8, top - 1.4, "#121216")
            px(left + 3.2, top - 3.9, right - 3.2, top - 2.8, "#121216")
            px(left + 3.6, top - 2.6, right - 6.0, top - 1.7, "#2a2a33")  # subtle velvet sheen
        elif self.role == "dio":
            stopped = now < self.timestop_until
            d_hair = "#c4e1f2" if stopped else "#f5d442"
            d_ydk = "#5e7e99" if stopped else "#c79b26"
            d_grn = "#5ee6ad" if stopped else "#74cc31"
            px(left - 0.4, top - 2.0, right + 0.4, top + 0.4, d_hair)
            px(left + 0.4, top - 3.2, left + 2.8, top - 1.6, d_hair)
            px(mid - 1.6, top - 3.6, mid + 1.6, top - 1.6, d_hair)
            px(right - 2.8, top - 3.0, right - 0.4, top - 1.6, d_hair)
            px(left - 0.2, top - 0.5, right + 0.2, top + 0.3, d_ydk)
            px(mid - 0.9, top - 0.9, mid + 0.9, top + 0.6, d_grn)
        elif self.role == "jotaro":
            stopped = now < self.timestop_until
            j_coat = "#141928" if stopped else "#16161e"
            j_hi = "#2a3554" if stopped else "#292936"
            j_gold = "#b8e8ff" if stopped else "#f2c94c"
            px(left - 0.5, top - 2.2, right + 0.5, top + 0.2, j_coat)
            px(left + 0.2, top - 3.0, right - 0.8, top - 2.0, j_hi)
            px(left - 1.1, top - 0.4, right + 1.3, top + 0.4, "#0c0d12")
            px(mid - 0.7, top - 1.9, mid + 0.7, top - 0.5, j_gold)
            px(left + 1.2, top - 1.6, left + 2.2, top - 0.6, j_gold)
        elif self.role == "proklamator":
            px(left + 1, top - 2, right - 1, top, "#15151a")
            px(left + 2, top - 3, right - 2, top - 2, "#15151a")
            px(left + 3, top - 2, right - 5, top - 1, "#2f2f38")
            # Classic round glasses
            e = ey + 0.5
            px(left + 2, e - 1.2, left + 5, e + 1.8, "#15151a")
            px(right - 5, e - 1.2, right - 2, e + 1.8, "#15151a")
            px(left + 5, e - 0.2, right - 5, e + 0.6, "#15151a")
        elif self.role == "bodyguard":
            e = ey + 0.5
            px(left + 1.8, e - 1, left + 6, e + 2, "#0d0d12")
            px(right - 6, e - 1, right - 1.8, e + 2, "#0d0d12")
            px(left + 6, e - 0.2, right - 6, e + 0.8, "#0d0d12")
            px(left + 2.5, e - 0.4, left + 3.8, e + 0.2, "#4a4f5e")  # cool shine
        elif self.role == "ucup":
            # Neat short swept-back dark hair (clean military fade!) + sharp vigilant brows
            px(left + 0.2, top - 1.4, right - 0.2, top + 0.3, "#1b1815")
            px(left + 1.0, top - 2.3, right - 1.0, top - 1.2, "#24201c")
            px(left + 2.0, top - 2.7, right - 1.4, top - 2.0, "#332d27")  # tidy slicked front crown
            px(left - 0.2, top - 0.4, left + 0.9, top + 1.5, "#1b1815")   # neat left sideburn
            px(right - 0.9, top - 0.4, right + 0.2, top + 1.5, "#1b1815") # neat right sideburn
            # Alert sharp eyebrows slightly angled like watchful aide
            px(left + 2.0, ey - 1.2, left + 4.6, ey - 0.7, "#1b1815")
            px(right - 4.6, ey - 1.2, right - 2.0, ey - 0.7, "#1b1815")
        elif self.role == "kekar":
            px(left, top + 0.2, right, top + 1.5, "#e53935")  # red headband
            px(right, top + 0.5, right + 2.0, top + 1.5, "#e53935")
            # Barbell lifted in hands!
            by = top - 2.6 if arms == "up" else top + 3.2
            px(left - 5, by, right + 5, by + 0.8, "#7f8c8d")
            px(left - 6.2, by - 1.6, left - 4.0, by + 2.4, "#2c3e50")
            px(right + 4.0, by - 1.6, right + 6.2, by + 2.4, "#2c3e50")
        elif self.role == "kurir":
            px(left + 0.5, top - 2.6, right - 0.5, top + 0.2, "#16a34a")  # green helmet
            px(left + 1.5, top - 3.2, right - 1.5, top - 2.4, "#22c55e")
            px(right - 0.8, top - 0.8, right + 2.5, top + 0.2, "#0f172a")  # visor
            # MBG delivery box on back
            px(left - 5.2, top + 3.2, left - 1.0, bottom - 0.2, "#16a34a")
            px(left - 4.6, top + 4.4, left - 1.6, top + 6.0, "#facc15")
        elif self.role == "barista":
            px(left + 1, top - 2.0, right - 1, top, "#5c3a21")  # brown beret/cap
            px(right - 1, top - 0.8, right + 2.4, top, "#3e2723")
            # Steaming coffee cup in hand
            px(right + 1.5, top + 2.5, right + 4.3, top + 5.6, "#ffffff")
            px(right + 2.0, top + 3.0, right + 3.8, top + 4.0, "#6f4e37")
            px(right + 2.2, top + 1.2 + (0 if int(now * 4) % 2 else 0.6), right + 2.8, top + 2.3, "#dfe6e9")
        elif self.role == "mc":
            # Handheld mic
            px(right + 1.6, top + 1.6, right + 2.6, top + 5.2, "#2b2b30")
            px(right + 1.0, top + 0.4, right + 3.2, top + 2.0, "#ffd24d")
        elif self.role in ITB_ROLES:
            # Crisp readable pixel "ITB" mini flag right on left shoulder so it's instant at first look!
            px(left - 1.1, top - 1.6, left - 0.6, top + 3.4, "#d9c7a3")
            if getattr(self, "_itb_pin_img", None) is None:
                pin_png = pixel_ui.render_pixel_bubble("ITB", "#1d4f60", "#f2c94c", "#2f6e82", "#fff6d1", scale=1, max_chars=5, tail=False)
                self._itb_pin_img = tk.PhotoImage(data=pin_png)
            c.create_image(ox + (left - 1.0) * s, oy + (top - 0.2) * s, image=self._itb_pin_img, anchor="e")
            if self.role == "itb2":
                # Sleek brown hair + round dark glasses (Arsi vibe!)
                px(left + 0.2, top - 1.5, right - 0.2, top + 0.4, "#3b2314")
                px(left + 1.2, top - 2.3, right - 1.8, top - 1.2, "#59351f")
                e = ey + 0.5
                px(left + 1.8, e - 1.0, left + 5.2, e + 1.6, "#1f242d")
                px(right - 5.2, e - 1.0, right - 1.8, e + 1.6, "#1f242d")
                px(left + 5.2, e, right - 5.2, e + 0.6, "#1f242d")
            elif self.role == "itb3":
                # Navy-gold campus cap + white headphones resting around neck!
                px(left + 0.2, top - 2.2, right - 0.2, top + 0.2, "#0f2b38")
                px(left + 0.2, top - 0.5, right + 2.0, top + 0.3, "#f2c94c")
                px(left + 1.4, top + 3.0, left + 3.0, top + 4.4, "#f8fafc")
                px(right - 3.0, top + 3.0, right - 1.4, top + 4.4, "#f8fafc")
        elif self.role == "reza":
            # Long curly gondrong hair + glasses + beard/mustache
            hcol = "#16161c"
            px(left - 0.5, top - 2.2, right + 0.5, top + 0.4, hcol)
            px(left - 1.8, top - 0.8, left + 0.8, bottom + 0.6, hcol)  # left curly drape
            px(right - 0.8, top - 0.8, right + 1.8, bottom + 0.6, hcol) # right curly drape
            px(left - 2.2, top + 3.2, left - 0.8, top + 6.8, "#24242f")
            px(right + 0.8, top + 3.2, right + 2.2, top + 6.8, "#24242f")
            e = ey + 0.5
            px(left + 1.8, e - 1.0, left + 5.2, e + 1.6, "#1f242d")
            px(right - 5.2, e - 1.0, right - 1.8, e + 1.6, "#1f242d")
            px(left + 5.2, e, right - 5.2, e + 0.6, "#1f242d")
            px(mid - 2.4, ey + 2.6, mid + 2.4, ey + 3.3, "#26201c")  # beard/mustache
        elif self.role == "ladesh":
            # Shorter tied hair (man-bun, less gondrong!) + glasses + goatee + blue galon!
            hcol = "#1f1b18"
            px(left + 0.4, top - 1.8, right - 0.4, top + 0.3, hcol)
            px(left - 1.8, top - 1.8, left + 0.8, top + 0.8, hcol)  # cute back hair bun!
            px(left - 0.8, top - 0.2, left + 0.5, top + 2.8, hcol)
            px(right - 0.5, top - 0.2, right + 0.8, top + 2.8, hcol)
            e = ey + 0.5
            px(left + 1.8, e - 1.0, left + 5.2, e + 1.6, "#1f242d")
            px(right - 5.2, e - 1.0, right - 1.8, e + 1.6, "#1f242d")
            px(left + 5.2, e, right - 5.2, e + 0.6, "#1f242d")
            px(mid - 1.6, ey + 2.7, mid + 1.6, ey + 3.3, "#26201c")
            # Iconic blue water gallon (held normally, or THROWN in an arc!)
            gx = right + 1.2 if self.dir >= 0 else left - 6.6
            gy = top + 3.0
            if self.galon_throw is not None:
                t_el = now - self.galon_throw[0]
                if t_el < 1.3:
                    td = self.galon_throw[1] or 1
                    gx = right + 1.0 + td * (t_el * 18.0) if td >= 0 else left - 6.0 + td * (t_el * 18.0)
                    gy = top + 2.0 - math.sin(t_el / 1.3 * math.pi) * 8.5
                else:
                    self.galon_throw = None
            px(gx + 1.4, gy - 1.0, gx + 3.8, gy, "#1d4ed8")          # gallon neck/cap
            px(gx, gy, gx + 5.2, gy + 5.6, "#4fa8e8")                # gallon body
            px(gx + 0.8, gy + 0.8, gx + 2.0, gy + 4.4, "#bae6fd")    # glossy shine
            px(gx + 0.4, gy + 2.4, gx + 4.8, gy + 3.2, "#0284c7")    # water rib
        elif self.role == "bakso":
            # Cute headband/cap + Gerobak Bakso cart beside them!
            px(left + 1, top - 1.6, right - 1, top, "#2563eb")
            cart_x = right + 1.2 if self.dir >= 0 else left - 9.8
            fr(cart_x, 5.2, cart_x + 8.6, 11.4, "#8c5a34")       # wooden cart
            fr(cart_x + 0.6, 5.8, cart_x + 8.0, 8.2, "#c8e6ff")  # glass display
            fr(cart_x + 0.6, 8.6, cart_x + 8.0, 10.6, "#e53935") # red banner
            fr(cart_x + 1.0, 11.0, cart_x + 3.2, 13.0, "#222228")  # wheel L
            fr(cart_x + 5.6, 11.0, cart_x + 7.8, 13.0, "#222228")  # wheel R
            # Steaming soup pot on top
            fr(cart_x + 2.2, 3.6, cart_x + 6.4, 5.4, "#cbd5e1")
            steam_dy = 0 if int(now * 4) % 2 == 0 else -0.8
            fr(cart_x + 3.0, 2.0 + steam_dy, cart_x + 3.7, 3.4 + steam_dy, "#f8fafc")
            fr(cart_x + 4.8, 1.6 - steam_dy, cart_x + 5.5, 3.0 - steam_dy, "#f8fafc")

        # Upgraded iconic JoJo Road Roller! (Appears ONLY from apex rt >= 0.65 onward!)
        if self.roller_drop is not None:
            rt = now - self.roller_drop
            if 0.65 <= rt < 7.50:
                if self.role == "dio":
                    # Always sits cleanly BELOW DIO's feet so he carries/rides it from on top!
                    ry = (oy - floor_oy) / s + 16.0
                else:
                    drop_p = min(1.0, max(0.0, (rt - 0.65) / 0.90))
                    bounce = math.sin(max(0.0, rt - 1.55) * 20.0) * max(0.0, 1.0 - (rt - 1.55)) * 1.5 if rt >= 1.55 else 0.0
                    ry = -26.0 + drop_p * 25.0 - abs(bounce)
                # Detailed yellow-black anime steamroller (exhaust offset to far right, clear of DIO!)
                fr(-2.2, ry - 0.3, 20.2, ry + 6.5, "#1a1a22")
                fr(-1.6, ry + 0.2, 19.6, ry + 5.9, "#f5d042")
                fr(-1.6, ry + 0.2, 19.6, ry + 1.4, "#ffef96")
                fr(-1.6, ry + 3.6, 19.6, ry + 4.8, "#c99b1e")
                fr(17.2, ry + 0.8, 19.6, ry + 5.4, "#e53935")
                fr(17.6, ry + 1.8, 19.2, ry + 2.8, "#ffd24d")
                fr(4.0, ry - 3.6, 12.2, ry + 0.2, "#1a1a22")
                fr(4.6, ry - 3.0, 11.6, ry + 0.2, "#2f3644")
                fr(5.4, ry - 2.3, 10.6, ry - 0.4, "#8be0ff")
                fr(15.2, ry - 4.8, 17.0, ry + 0.2, "#3f4654")
                fr(14.8, ry - 5.4, 17.4, ry - 4.6, "#6b7280")
                puff_dy = 0.0 if int(now * 6) % 2 == 0 else -0.9
                fr(15.2, ry - 6.8 + puff_dy, 16.8, ry - 5.6 + puff_dy, "#d1d5db")
                fr(-0.4, ry + 5.4, 6.2, ry + 11.0, "#1a1a22")
                fr(0.2, ry + 6.0, 5.6, ry + 10.4, "#64748b")
                fr(1.0, ry + 6.8, 4.8, ry + 7.8, "#94a3b8")
                fr(1.0, ry + 8.6, 4.8, ry + 9.6, "#475569")
                fr(11.6, ry + 5.0, 18.4, ry + 11.4, "#1a1a22")
                fr(12.4, ry + 5.8, 17.6, ry + 10.6, "#374151")
                fr(13.8, ry + 7.2, 16.2, ry + 9.2, "#f5d042")
                # Draw downward MUDA barrage ON TOP of Road Roller so every slam reads clearly!
                if self.role == "dio" and rt >= 1.55:
                    for fi in range(6):
                        phase = (now * 28.0 + fi * 1.35) % 1.0
                        fx_d = -1.0 + (fi % 4) * 5.2 + math.sin(now * 34.0 + fi) * 0.5
                        fy_d = 8.4 + phase * 9.0
                        # Outlined downward fist + bright motion streak above
                        px(fx_d + 0.6, fy_d - 2.6, fx_d + 1.8, fy_d, "#fff3b0")
                        px(fx_d - 0.3, fy_d - 0.3, fx_d + 2.7, fy_d + 2.9, "#1a1a22")
                        px(fx_d, fy_d, fx_d + 2.4, fy_d + 2.6, "#f5d042")
                        px(fx_d + 0.2, fy_d + 1.6, fx_d + 2.2, fy_d + 2.6, "#fff6b3")
                        if phase > 0.72:
                            px(fx_d - 0.8, fy_d + 2.2, fx_d + 3.2, fy_d + 3.0, "#ffffff")
            elif rt >= 7.50 and self.role != "dio":
                self.roller_drop = None

        # Podium + Mic + Merah-Putih flag
        if now < self.podium_until:
            fr(3, 9, 15, 14, "#6b4226")
            fr(2, 8.5, 16, 9.8, "#8c5a34")
            fr(4, 10.5, 14, 13.2, "#4f2f19")
            fr(7.5, 11, 10.5, 12.2, "#ffd24d")
            fr(13, 6.2, 13.8, 8.8, "#2b2b30")
            fr(12.2, 5.4, 14.4, 6.6, "#cfd6e0")
            fr(3.2, 4.5, 3.8, 8.6, "#d9c7a3")
            fr(0.2, 4.5, 3.2, 5.6, "#e53935")
            fr(0.2, 5.6, 3.2, 6.7, "#ffffff")

        # Compact pixel HP bar for Jotaro / DIO during battle or KO!
        if self.role in ("jotaro", "dio") and (now < self.battle_until or now < self.ko_until):
            bw = 74
            bh = 7
            bx0 = self.win_w / 2 - bw / 2
            by0 = oy - 36
            pct = max(0.0, min(1.0, self.hp / 100.0))
            hp_col = "#4cd17e" if pct > 0.5 else ("#ffd166" if pct > 0.25 else "#ff5c7a")
            c.create_rectangle(bx0 - 2, by0 - 2, bx0 + bw + 2, by0 + bh + 2, fill="#181820", outline="")
            c.create_rectangle(bx0, by0, bx0 + bw, by0 + bh, fill="#3b3d4a", outline="")
            if pct > 0:
                c.create_rectangle(bx0, by0, bx0 + bw * pct, by0 + bh, fill=hp_col, outline="")

        # Opsi 2: clean by default! Show retro pixel role pill only when hovered
        if self.hovered:
            theme = BUBBLE_THEMES.get(self.role, BUBBLE_THEMES["bos"])
            tkey = (self.role, self.role_label)
            if tkey != self._tag_key:
                self._tag_key = tkey
                png = pixel_ui.render_pixel_bubble(self.role_label, *theme, scale=2, max_chars=16, tail=False)
                self._tag_img = tk.PhotoImage(data=png)
            c.create_image(self.win_w / 2, self.win_h - 14, image=self._tag_img, anchor="c")

        # Particles
        cell = max(2, s * 0.55)
        for p in self.particles:
            prog = max(0.0, min(1.0, (now - p["born"]) / p["dur"]))
            px0 = p["x"] + p["dx"] * prog
            py0 = p["y"] - p["dy"] * prog
            pat = PATTERNS.get(p["kind"], [])
            col = p.get("col") or PAT_COLORS.get(p["kind"], "#ffd76b")
            if p["kind"] == "gogo" and self.role == "dio":
                col = "#f5d042"
            rows = len(pat)
            cols = len(pat[0]) if pat else 0
            lx = px0 - cols * cell / 2
            ty = py0 - rows * cell / 2
            for r, line in enumerate(pat):
                for cc, ch in enumerate(line):
                    if ch == "X":
                        c.create_rectangle(
                            lx + cc * cell, ty + r * cell,
                            lx + (cc + 1) * cell, ty + (r + 1) * cell,
                            fill=col, outline=""
                        )

        # Retro pixel speech bubble with 5x5 bitmap pixel font (cached PNG)
        if self.bubble_text:
            theme = BUBBLE_THEMES.get(self.role, BUBBLE_THEMES["bos"])
            bkey = (self.role, self.bubble_text)
            if bkey != self._bub_key:
                self._bub_key = bkey
                png = pixel_ui.render_pixel_bubble(self.bubble_text, *theme, scale=2, max_chars=14, tail=True)
                self._bub_img = tk.PhotoImage(data=png)
            cx_b = self.win_w / 2
            # Always keep bubble readable (below character on top edge, right above head otherwise!)
            if self.edge == "top":
                c.create_image(cx_b, min(self.win_h - 4, floor_oy + 13 * s + 10 + self._bub_img.height()), image=self._bub_img, anchor="s")
            else:
                by = oy - 6 - s * 1.5
                if self.role in ("jotaro", "dio"):
                    by = oy - 44 if (now < self.battle_until or now < self.ko_until) else (oy - 16 - s * 1.5)
                by = max(self._bub_img.height() + 4, by)
                c.create_image(cx_b, by, image=self._bub_img, anchor="s")


if __name__ == "__main__":
    forced = None
    if "--role" in sys.argv:
        i = sys.argv.index("--role")
        if i + 1 < len(sys.argv):
            forced = sys.argv[i + 1]
    app = ClawdDesktop(self_test=("--self-test" in sys.argv), forced_role=forced)
    if not app.aborted:
        app.root.mainloop()
