# Ruang lingkup lisensi kode (draft untuk pemilik proyek)

Dokumen ini bukan pemberian lisensi baru dan bukan pengganti LICENSE. Snapshot Clawd yang diaudit belum memiliki file LICENSE. Pemilik perlu menetapkan lisensi kode secara sadar, setelah mengonfirmasi mana kontribusi yang dimiliki atau diizinkan.

## Usulan pemisahan

- Kode program yang benar-benar orisinal (mekanisme desktop pet, UI, sistem event, audio prosedural, workflow dan dokumentasi yang dimiliki) dapat dipertimbangkan untuk MIT atau lisensi open-source lain yang dipilih pemilik. MIT adalah rekomendasi, bukan keputusan yang sudah diambil atas nama pemilik.
- `clawd_pet.py` memiliki logika kode sekaligus ekspresi sprite, dialog, referensi karakter/aset pihak ketiga. Lisensi kode tidak boleh dibaca sebagai lisensi atas ekspresi karakter/proprietary asset tersebut.
- Semua media pihak ketiga, logo, nama/karakter, audio, font, dan dependensi mempertahankan ketentuan pemegang hak masing-masing. Tidak ada pengubahan label menjadi MIT/CC0 sebelum terbukti.
- `ASSET_LICENSES.md` dan `ASSET_MANIFEST.json` adalah register lisensi granular; `THIRD_PARTY_NOTICES.md` menjelaskan pemegang hak/atribusi yang telah diketahui.

Tentukan nama pemegang hak kode, tahun, dan lisensi final sebelum menambahkan LICENSE aktif pada repo. Referensi: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository dan https://opensource.org/licenses/mit.