# ASSET LICENSES — Clawd Pet Indonesia

Snapshot: 31 Desember 2026. Dokumen ini memisahkan status lisensi berdasarkan bukti, bukan mengubah aset maupun menetapkan hak cipta. Tidak ada LICENSE aktif yang ditemukan di source lokal; atribusi bukan izin. `HOLD` artinya belum lolos verifikasi distribusi, bukan pasti ilegal.

## Ringkasan

- **38 file fisik** dicatat; **19 WAV**, 17 disebut kode, 2 tidak dirujuk. **0 WAV** memiliki bukti lisensi distribusi yang ditemukan. 15 indikasi konten pihak ketiga; 4 efek generik dengan asal belum jelas.

- 16 karakter/role + aset tertanam termasuk sprite, font 5x5, dialog, efek sintetis dan identitas visual dicatat terpisah. Pixelify Sans adalah keluarga font OFL yang terdokumentasi, dipakai di promo di luar source.

- `ASSET_MANIFEST.json` memuat ukuran dan SHA-256 setiap file serta locator bukti. URL identitas/waralaba tidak sama dengan URL rekaman asli atau bukti lisensi.

## A. WAV belum terverifikasi — tahan dari rilis publik yang ingin meminimalkan risiko

| File | Durasi (s) | Rujukan | Provenance / sumber yang diketahui | Status |
|---|---:|---|---|---|
| `dio_clash.wav` | 8.86 | clawd_pet.py:46; local WAV metadata; previous audit | Anime JoJo/DIO; klip disebut di README. URL rekaman: belum ditemukan. | UNVERIFIED_THIRD_PARTY |
| `dio_zawarudo.wav` | 4.41 | clawd_pet.py:47; local WAV metadata; previous audit | Anime JoJo/DIO; tag RIFF dapat memberi petunjuk pengunggah, bukan bukti izin. Metadata: IART=TalkingStone; INAM=ZA WARUDO ! TOKI WO TOMARE !; ICRD=20150612. URL rekaman: belum ditemukan. | UNVERIFIED_THIRD_PARTY |
| `fx_barrage.wav` | 2.15 | clawd_pet.py:51; local WAV metadata; previous audit | Efek kombo tarung Stand; sumber rekaman belum diketahui. URL rekaman: belum ditemukan. | UNVERIFIED_THIRD_PARTY |
| `fx_barrage2.wav` | 3.5 | clawd_pet.py:52; local WAV metadata; previous audit | Efek kombo tarung Stand; sumber rekaman belum diketahui. URL rekaman: belum ditemukan. | UNVERIFIED_THIRD_PARTY |
| `fx_checkmate.wav` | 1.6 | clawd_pet.py:50; local WAV metadata; previous audit | Efek rangkaian tarung JoJo; sumber rekaman belum diketahui. URL rekaman: belum ditemukan. | UNVERIFIED_THIRD_PARTY |
| `fx_final_ora.wav` | 6.01 | clawd_pet.py:56; local WAV metadata; previous audit | Efek/seruan akhir terkait tarung JoJo; sumber rekaman belum diketahui. URL rekaman: belum ditemukan. | UNVERIFIED_THIRD_PARTY |
| `fx_finish.wav` | 4.45 | clawd_pet.py:57; local WAV metadata; previous audit | Efek penutup generik; dipakai pada battle, asal tidak diketahui. URL rekaman: belum ditemukan. | UNVERIFIED_GENERIC |
| `fx_knives.wav` | 1.2 | clawd_pet.py:49; local WAV metadata; previous audit | Efek pisau generik; asal tidak diketahui. URL rekaman: belum ditemukan. | UNVERIFIED_GENERIC |
| `fx_punch.wav` | 0.87 | clawd_pet.py:48; local WAV metadata; previous audit | Efek pukulan generik; dipakai juga dalam promo V13. URL rekaman: belum ditemukan. | UNVERIFIED_GENERIC |
| `fx_roller_muda.wav` | 4.6 | clawd_pet.py:55; local WAV metadata; previous audit | Klip JoJo/DIO yang disebut di README; sumber rekaman belum diketahui. URL rekaman: belum ditemukan. | UNVERIFIED_THIRD_PARTY |
| `fx_roller.wav` | 3.85 | clawd_pet.py:54; local WAV metadata; previous audit | Efek mesin/impact generik; asal tidak diketahui. URL rekaman: belum ditemukan. | UNVERIFIED_GENERIC |
| `fx_wryyy.wav` | 3 | clawd_pet.py:53; local WAV metadata; previous audit | Efek/seruan terkait DIO; sumber rekaman belum diketahui. URL rekaman: belum ditemukan. | UNVERIFIED_THIRD_PARTY |
| `itb_tante.wav` | 20 | clawd_pet.py:42; local WAV metadata; previous audit | Meme/joget trio ITB; identitas audio dan pemegang hak rekaman/musik belum diketahui. URL rekaman: belum ditemukan. | UNVERIFIED_THIRD_PARTY |
| `jotaro_zawarudo.wav` | 6.2 | clawd_pet.py:45; local WAV metadata; previous audit | Aksi Jotaro/Time Stop; identitas anime menurut konteks kode. URL rekaman: belum ditemukan. | UNVERIFIED_THIRD_PARTY |
| `pidato_1.wav` | 5.81 | File lokal; tidak ditemukan referensi langsung oleh kode | Cuplikan pidato lama; perekam, siaran, tanggal dan sumber rekaman belum terverifikasi. URL rekaman: belum ditemukan. | UNVERIFIED_THIRD_PARTY |
| `pidato_2.wav` | 3.29 | File lokal; tidak ditemukan referensi langsung oleh kode | Cuplikan pidato lama; perekam, siaran, tanggal dan sumber rekaman belum terverifikasi. URL rekaman: belum ditemukan. | UNVERIFIED_THIRD_PARTY |
| `pidato_full.wav` | 26.73 | clawd_pet.py:58; local WAV metadata; previous audit | Pidato/montase; sumber rekaman dan hak penyiaran belum terverifikasi. URL rekaman: belum ditemukan. | UNVERIFIED_THIRD_PARTY |
| `reza_5k.wav` | 15.2 | clawd_pet.py:44; local WAV metadata; previous audit | Rekaman meme streamer pada aksi donasi; orang, kanal, pengunggah dan hak rekaman belum terverifikasi. URL rekaman: belum ditemukan. | UNVERIFIED_THIRD_PARTY |
| `reza_gila.wav` | 7.5 | clawd_pet.py:43; local WAV metadata; previous audit | Rekaman meme streamer; orang, kanal, pengunggah dan hak rekaman belum terverifikasi. URL rekaman: belum ditemukan. | UNVERIFIED_THIRD_PARTY |

Referensi identitas JoJo: [portal resmi](https://jojo-portal.com/) — bukan sumber file WAV. Encoder Lavf di metadata bukan bukti sumber atau izin. Minta URL sumber asli, nama pencipta/pemegang hak, tanggal pengambilan, dan bukti bahwa redistribusi WAV/EXE diizinkan. Jangan isi dengan dugaan.

## B. Seluruh file fisik selain WAV

| Path | Status | Asal / evidence | Build atau kegunaan |
|---|---|---|---|
| `__pycache__/clawd_pet.cpython-312.pyc` | INTERNAL_BUILD | Bytecode turunan clawd_pet.py; tidak memberikan hak terpisah. | Cache, .gitignore |
| `__pycache__/pixel_ui.cpython-312.pyc` | INTERNAL_BUILD | Bytecode turunan pixel_ui.py. | Cache, .gitignore |
| `.github/workflows/build-exe.yml` | PROJECT_CANDIDATE | Workflow build proyek; --add-data *.wav saat ini. | Konfigurasi build, tidak dibundel |
| `.gitignore` | PROJECT_CANDIDATE | Konfigurasi proyek lokal. | Tidak dibundel |
| `animasi_promo/INSTRUKSI_HANDOFF.md` | PROJECT_CANDIDATE | Dokumentasi produksi berisi URL referensi dan status lama. | Internal, bukan runtime |
| `animasi_promo/preview/promo_preview_sheet.png` | MIXED_REVIEW | Preview adegan dari sprite clawd_pet.py menurut handoff, termasuk karakter rujukan. [Referensi identitas](https://jojo-portal.com/) | Internal, bukan runtime |
| `animasi_promo/ref_reel/ref_reel.info.json` | REFERENCE_ONLY | Metadata Reel pihak ketiga; izin kosong. [Sumber](https://www.instagram.com/reel/DhabsRUuDQk/?evlk=b2VmdnZvdG12MWRt) | Internal, bukan runtime |
| `animasi_promo/ref_reel/ref_reel.mp4` | REFERENCE_ONLY | Salinan Reel Video by louisferdinandd; sumber dicatat di metadata, tidak ada izin redistribusi. [Sumber](https://www.instagram.com/reel/DhabsRUuDQk/?evlk=b2VmdnZvdG12MWRt) | Internal, bukan runtime |
| `animasi_promo/ref_reel/ref_sheet.jpg` | REFERENCE_ONLY | Contact sheet turunan Reel oleh louisferdinandd. [Sumber](https://www.instagram.com/reel/DhabsRUuDQk/?evlk=b2VmdnZvdG12MWRt) | Internal, bukan runtime |
| `banner.jpg` | BRAND_REVIEW | Banner editorial menurut handoff. Sumber desain/pembuat tidak tercatat pasti; starburst/palet memerlukan review merek. [Referensi identitas](https://www.anthropic.com/legal/trademark-guidelines) | README repo; bukan --add-data |
| `clawd_icon_preview.png` | BRAND_REVIEW | Preview ikon lokal hasil generator; disebut .gitignore. [Referensi identitas](https://www.anthropic.com/legal/trademark-guidelines) | Tidak ada pemanggilan path runtime yang ditemukan |
| `clawd_pet.py` | MIXED_REVIEW | Logika aplikasi, 16 sprite, dialog dan SFX prosedural. Bagian ekspresi karakter rujukan bukan otomatis tercakup lisensi kode. | Dikompilasi dalam EXE; lihat register embedded |
| `clawd.ico` | BRAND_REVIEW | Aset ikon hasil make_icon.py; hubungan bentuk/nama dengan identitas Claude belum diverifikasi. [Referensi identitas](https://www.anthropic.com/legal/trademark-guidelines) | Ikon dan --add-data dalam workflow |
| `Jalankan-Clawd-Laptop.bat` | PROJECT_CANDIDATE | Launcher relatif proyek. | Source launcher |
| `make_icon.py` | PROJECT_CANDIDATE | Generator ikon grid; desain ikon juga perlu review identitas. | Alat pembuatan, bukan runtime |
| `pixel_ui.py` | PROJECT_CANDIDATE | UI bitmap, FONT_5X5 tertanam dalam kode; asal pola perlu konfirmasi. | Dikompilasi sebagai modul aplikasi |
| `README.md` | PROJECT_CANDIDATE | Dokumentasi proyek; menyatakan adanya SFX meme/anime. | Dokumentasi repo |
| `roadroller_v3.png` | REFERENCE_ONLY | Gambar referensi duel/road roller dengan tema JoJo; disebut .gitignore. [Referensi identitas](https://jojo-portal.com/) | Tidak ada pemanggilan path runtime yang ditemukan |
| `STATUS.md` | PROJECT_CANDIDATE | Catatan status rilis lokal; bukan bukti remote. | Dokumentasi internal |

## C. Aset tertanam yang tidak muncul sebagai file media terpisah

| Aset | Locator | Status | Asal / evidence |
|---|---|---|---|
| Presiden | `clawd_pet.py:75; draw() dan primitive piksel` | PERSONA_REVIEW | Tokoh/peran publik; desain piksel digambar dalam kode, pemilik desain/rekaman belum dikonfirmasi. |
| Tukang Bakso | `clawd_pet.py:76; draw() dan primitive piksel` | PROJECT_CANDIDATE | Profesi generik; gerobak dan mangkuk digambar di kode. |
| Paspampres | `clawd_pet.py:77; draw() dan primitive piksel` | PERSONA_REVIEW | Institusi/pengawal publik; desain kode, tidak mengklaim afiliasi. |
| Mayor Ucup | `clawd_pet.py:78; draw() dan primitive piksel` | PERSONA_REVIEW | Persona bernama; asal referensi spesifik tidak tersedia. |
| Clawd Kekar | `clawd_pet.py:79; draw() dan primitive piksel` | PROJECT_CANDIDATE | Variasi maskot berotot; basis maskot tetap perlu konfirmasi. |
| Kurir MBG | `clawd_pet.py:80; draw() dan primitive piksel` | PERSONA_REVIEW | Peran/program publik; objek & desain kode. |
| Barista | `clawd_pet.py:81; draw() dan primitive piksel` | PROJECT_CANDIDATE | Profesi generik dengan properti kode. |
| MC Acara | `clawd_pet.py:82; draw() dan primitive piksel` | PROJECT_CANDIDATE | Profesi generik dengan properti kode. |
| Anak ITB | `clawd_pet.py:83; draw() dan primitive piksel` | PERSONA_REVIEW | Nama institusi, almet dan badge; sumber gambar spesifik tidak ada. [Referensi](https://itb.ac.id/unduh) |
| ITB Arsi | `clawd_pet.py:84; draw() dan primitive piksel` | PERSONA_REVIEW | Peran kampus; sumber gambar spesifik tidak ada. [Referensi](https://itb.ac.id/unduh) |
| ITB Hima | `clawd_pet.py:85; draw() dan primitive piksel` | PERSONA_REVIEW | Peran kampus; sumber gambar spesifik tidak ada. [Referensi](https://itb.ac.id/unduh) |
| Proklamator | `clawd_pet.py:86; draw() dan primitive piksel` | PERSONA_REVIEW | Persona historis; desain kode, jangan klaim afiliasi. |
| Reza | `clawd_pet.py:87; draw() dan primitive piksel` | PERSONA_REVIEW | Persona streamer; rujukan identitas dari nama/konteks, sumber gambar tidak tersedia. |
| Ladesh | `clawd_pet.py:88; draw() dan primitive piksel` | PERSONA_REVIEW | Persona streamer; sumber gambar/izin tidak tersedia. |
| Jotaro / Star Platinum | `clawd_pet.py:89; draw() dan primitive piksel` | THIRD_PARTY_EXPRESSION | Identitas karakter anime dan aksi khas; desain dibuat dengan primitive piksel, bukan bukti hak karakter. [Referensi](https://jojo-portal.com/) |
| DIO / The World | `clawd_pet.py:90; draw() dan primitive piksel` | THIRD_PARTY_EXPRESSION | Identitas karakter anime dan aksi khas; desain dibuat dengan primitive piksel, bukan bukti hak karakter. [Referensi](https://jojo-portal.com/) |
| SFX prosedural (hop, impact, fanfare, sparkle, tap/pop) | `clawd_pet.py:447-505` | PROJECT_CANDIDATE | Dihasilkan oleh osilator kode; tidak menggunakan file WAV pihak ketiga sebagai input fungsi ini. Kepemilikan kode belum dikonfirmasi. |
| FONT_5X5 dan renderer bubble | `pixel_ui.py:5 dan render_pixel_bubble` | PROJECT_CANDIDATE | Pola bitmap tertanam; tidak ditemukan sumber font eksplisit. Verifikasi asal pola. |
| Dialog, subtitle, kutipan dan aksi karakter | `clawd_pet.py:59-67, 109+ dan sequence aksi` | MIXED_REVIEW | Teks yang ditulis di kode bercampur dengan rujukan tokoh, meme dan dialog anime. Hak ekspresi rujukan harus dinilai terpisah. [Referensi](https://jojo-portal.com/) |
| Palet, partikel, properti, gerak dan UI | `clawd_pet.py:19-36, 94-104 dan renderer` | MIXED_REVIEW | Mayoritas primitive kode; palet bernama Claude, badge dan properti karakter rujukan perlu review. [Referensi](https://www.anthropic.com/legal/trademark-guidelines) |

## D. Aset promo V13 (di luar source Clawd)

| Path | Status | Sumber / evidence |
|---|---|---|
| `clawd-promo/PixelifySans.ttf` | LICENSE_VERIFIED_FAMILY | Stefie Justprince / The Pixelify Sans Project Authors; catatan renderer menyatakan diunduh dari Google Fonts; SIL OFL 1.1, binary persis belum dicocokkan dengan upstream. [Referensi](https://github.com/google/fonts/tree/main/ofl/pixelifysans) |
| `clawd-promo/Clawd_Original_Arcade_Score_V11.wav` | PROJECT_CANDIDATE | Generator lokal arcade_score_v11.py, tidak memakai sampel eksternal menurut header generator; hak output proyek perlu konfirmasi. |
| `clawd-promo/Clawd_Pet_Indonesia_Promo_V13_Review.mp4` | MIXED_REVIEW | Video render V13 memakai sprite proyek, musik procedural V11, efek ripple/UI procedural dan empat WAV sumber proyek yang belum verified. |
| `clawd-promo/render_promo_v13.py` | PROJECT_CANDIDATE | Kode produksi promo; referensi sumber audio dan sprite, bukan izin atas input. |
| `clawd-promo/arcade_score_v11.py` | PROJECT_CANDIDATE | Generator musik procedural promo. |
| `clawd-promo/render_promo.py` | MIXED_REVIEW | Kode renderer, font Pixelify, GITHUB_PATH dan github_icon; asal path logo belum terverifikasi. [Referensi](https://brand.github.com/foundations/logo) |

V13 masih memakai pidato_full.wav, itb_tante.wav, reza_gila.wav, fx_punch.wav (lihat render_promo_v13.py:175–205); dialog DIO dihilangkan dari mix tersebut. V13 tetap berisi ekspresi karakter rujukan dan merek GitHub. Verifikasi hak video secara terpisah dari hak membagikan WAV mentah.

## E. Legenda status

- `PROJECT_CANDIDATE`: dibuat/diterapkan dalam proyek menurut bukti lokal; belum ada pemberian lisensi final. Verifikasi kepemilikan dan asal unsur sebelum melisensikan.

- `LICENSE_VERIFIED_FAMILY`: sumber publik untuk keluarga font mencatat lisensi; bukti file persis dan kewajiban notice tetap diperiksa.

- `UNVERIFIED_THIRD_PARTY` / `UNVERIFIED_GENERIC`: belum ada bukti hak distribusi; tidak boleh otomatis diberi MIT/CC0 atau diloloskan rilis.

- `MIXED_REVIEW`, `PERSONA_REVIEW`, `BRAND_REVIEW`, `THIRD_PARTY_EXPRESSION`: unsur orisinal bercampur referensi, karakter, identitas, atau merek; jangan samakan hak kode dengan hak desain.

- `REFERENCE_ONLY`, `INTERNAL_BUILD`: bahan referensi/cache, bukan aset yang diperlukan untuk paket publik.

## F. Verifikasi sumber yang masih diperlukan

Untuk setiap aset HOLD, isi URL sumber asli (halaman pencipta resmi atau berkas milik sendiri), identitas pemegang hak yang relevan, bukti lisensi/izin, batas penggunaan, hak distribusi mentah/EXE dan penggunaan dalam video, kebutuhan atribusi, tanggal verifikasi. Periksa histori commit/rilis remote jika sebelumnya pernah dibagikan. Jangan mengklaim izin hanya karena file bisa ditemukan gratis.