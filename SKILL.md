---
name: stick-figure-bm
description: Cipta reel explainer animasi stick-figure berbahasa Melayu Malaysia daripada skrip atau storyboard pengguna, menggunakan enjin Claude Animation Skills, VO Shahrul ElevenLabs atau rakaman pengguna, penyelarasan perkataan faster-whisper bahasa ms, dan lembaran kenalan sebelum penyerahan. Gunakan apabila pengguna meminta video stick-figure/stickman dalam Bahasa Melayu atau menjalankan /stick-figure-bm.
---

# Stick-Figure Reel Bahasa Melayu

Bina reel explainer menegak dengan enjin sedia ada di `~/claude-animation-skills/skills/stick-figure/engine`. Ikut skrip pengguna, gunakan Bahasa Melayu Malaysia pada semua teks yang kelihatan, dan serahkan video bersama lembaran kenalan yang telah diperiksa.

## Tetapan lalai

- Format: menegak 9:16, 1080 × 1920, 30 fps, seperti enjin sumber.
- Gaya: dunia kartun cerah dan tepu, watak lidi berbadan ringkas dengan kepala putih besar dan muka ekspresif, garis dakwat gelap, gerakan kamera, peralihan whip, muzik plucked lembut dan kesan bunyi kartun yang berada di bawah VO.
- Teks: Bahasa Melayu Malaysia sahaja. Kekalkan teks skrin yang diberi dalam skrip. Kapsyen automatik enjin kekal pendek (1–2 perkataan), huruf kecil dan tanpa tanda baca; jangan letakkan wajah atau prop penting dalam jalur kapsyen.
- Suara: rakaman pengguna jika dibekalkan; jika tidak, Shahrul melalui ElevenLabs apabila tersedia. Jangan tukar kepada suara lain tanpa persetujuan.
- Tempoh: ikut panjang VO sebenar. Jika pengguna menetapkan tempoh, anggarkan kesesuaian skrip sebelum render. Beritahu jika skrip perlu dipendekkan; jangan potong atau parafrasa tanpa arahan.

## Cara membaca skrip

- Jika skrip berbentuk jadual, lajur **Suara latar/VO/Narasi** ialah narasi, dan lajur **Teks skrin/Teks pada skrin** ialah teks yang perlu dipaparkan. Lajur visual atau aksi menjadi arahan syot.
- Jika skrip berbentuk prosa, gunakan sebagai narasi. Jangan cipta teks skrin tambahan selain label yang membantu pemahaman atau yang diminta pengguna.
- Kekalkan kata-kata skrip dan susunan ideanya. Asingkan narasi kepada satu ayat bagi setiap entri `script.json` tanpa mengubah perkataan.
- Tag `[SOURCE: ...]` tidak dibaca dan tidak dipaparkan seperti ditulis. Kumpulkan sumber pada kredit atau baris sumber yang sesuai.
- Jika tuntutan faktual yang boleh disemak dimasukkan, sahkan tuntutan itu dan gunakan sumber yang boleh dipercayai. Jangan tambah fakta, petikan atau angka yang tiada dalam skrip.

## Aliran kerja

1. **Semak input dan tempoh.** Kenal pasti topik/nama reel, skrip, VO yang tersedia dan tempoh sasaran. Jika teks terlalu panjang untuk tempoh yang diminta, beritahu pengguna anggaran masa baca dan cadangkan bahagian yang boleh dipendekkan; tunggu arahan jika perlu mengubah kata-kata.
2. **Sediakan folder reel.** Tetapkan laluan kerja yang sesuai, contohnya `~/reels/<slug>`. Salin `engine/template` ke folder baharu, kosongkan audio contoh, dan kemas kini `script.json` serta `captions.json`. Jangan tindih folder reel sedia ada tanpa memeriksa kandungannya.
3. **Sediakan VO.** Gunakan fail rakaman pengguna jika ada. Jika pengguna memilih Shahrul ElevenLabs, jana VO menggunakan alat yang disediakan enjin dan simpan salinan kerja sebagai `audio/vo.wav`. Jika penyedia suara atau konfigurasi yang diperlukan tiada, terangkan kekangan itu dan minta rakaman pengguna; jangan berpura-pura VO telah dijana.
4. **Selaraskan masa Bahasa Melayu.** Semua penyelarasan perkataan untuk VO Melayu mesti melalui pembungkus `kit/bm.sh`, yang memilih `faster-whisper` dengan kod bahasa `ms`. Jangan jalankan Parakeet atau panggil `make.sh` tanpa pembungkus ini. Jalankan binaan dengan bentuk arahan berikut, menggantikan pemegang tempat dengan laluan sebenar:

   ```bash
   bash "$HOME/claude-animation-skills/kit/bm.sh" \
     bash "$HOME/claude-animation-skills/skills/stick-figure/engine/make.sh" \
     "$REEL_DIR" "$VOICE_FILE"
   ```

   `$VOICE_FILE` ialah laluan rakaman VO. Jika folder sudah mengandungi `audio/vo.wav` yang hendak dikekalkan, gunakan argumen `keep` seperti yang disokong oleh `make.sh`. Sebelum binaan, pastikan setup suara enjin tersedia; jika belum, jalankan setup yang diperlukan hanya selepas memaklumkan pengguna tentang muat turun model bersaiz kira-kira 1 GB.
5. **Tulis dan semak syot.** Tulis `web/shots.js` berpandukan urutan visual dan masa perkataan yang dijana untuk VO sebenar. Mulakan dengan aksi hook pada bingkai pertama. Pecahkan idea baharu kepada syot baharu, biasanya sekitar 10–12 susunan untuk reel 38–45 saat; ubah bilangan mengikut tempoh sebenar. Kekalkan watak utama yang sama merentas syot. Pastikan muka dan prop utama berada di dalam kawasan selamat Instagram dan di luar jalur kapsyen (lebih kurang y=1250–1420 pada kanvas 1080×1920).
6. **Semak bingkai pegun.** Jana still daripada syot pembuka, bahagian paling padat dan penutup menggunakan alat `render.js stills`. Periksa komposisi, teks Melayu, kawasan selamat, kesinambungan watak dan padanan gelung jika diminta. Betulkan isu sebelum render penuh.
7. **Bina dan sediakan lembaran kenalan.** Jalankan arahan binaan melalui `kit/bm.sh` seperti di atas. Daripada still wakil, hasilkan lembaran kenalan yang jelas dengan cap masa atau nombor syot. Buka dan periksa lembaran kenalan itu, kemudian tunjukkan kepada pengguna sebelum menyerahkan laluan MP4. Jika alat binaan gagal, laporkan kegagalan sebenar dan jangan dakwa video telah siap.
8. **Serahkan hasil.** Berikan laluan MP4 dan lembaran kenalan. Nyatakan sumber VO dan tempoh sebenar. Jika render belum selesai, sebut status semasa dan apa yang menghalangnya.

## Perincian gaya dan bunyi

- Gunakan fon Poppins Bold untuk kapsyen enjin: putih dengan garis luar gelap, 1–2 perkataan, huruf kecil, tanpa tanda baca. Tiada em dash pada skrin. Kekalkan teks skrin yang ditulis pengguna, dengan syarat ia dalam Bahasa Melayu Malaysia.
- Gunakan palet cerah, garis luar `#221c22`, bayang sentuhan lembut, push-in perlahan dengan hanyutan kamera dan peralihan whip berblur. Detik impak boleh menggunakan burst, gegaran dan flash.
- Rendahkan kesan bunyi supaya tidak menenggelamkan VO (nilai gain sekitar 0.38 sebagai panduan). Muzik plucked hendaklah lembut dan duck di bawah VO; elakkan bunyi kuat pada permulaan.
- Untuk video gelung, padankan objek, komposisi atau gerakan bingkai akhir dengan bingkai awal, dan susun frasa penutup supaya bersambung secara semula jadi kepada pembukaan.

## Laluan dan rujukan enjin

- Skill sumber: `~/claude-animation-skills/skills/stick-figure/SKILL.md`.
- Enjin: `~/claude-animation-skills/skills/stick-figure/engine/`.
- Pembungkus masa Melayu: `~/claude-animation-skills/kit/bm.sh`.
- Output lalai `make.sh`: `<folder reel>/<nama folder>.mp4`.

Sebelum menjalankan arahan, sahkan bahawa laluan ini wujud dan baca arahan sumber semasa jika struktur enjin berubah. Jangan edit fail enjin bersama atau skill sumber kecuali pengguna memintanya.
