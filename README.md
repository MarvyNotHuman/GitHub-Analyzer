# GitHub Analyzer

Skill untuk Claude web (claude.ai).

## Tujuan

Menganalisis repository GitHub dari sebuah link. Claude meng-clone repo lalu membaca file yang relevan tanpa membuka halaman GitHub di browser.

Hasil analisis meliputi tujuan proyek, teknologi, struktur, cara menjalankan, serta kelebihan dan masalah utamanya.

## Nama File beserta Fungsinya

| File                    | Fungsi                                       | Perlu untuk Skill? |
| ----------------------- | -------------------------------------------- | ------------------ |
| `README.md`             | Dokumentasi proyek                           | Tidak              |
| `SKILL.md`              | Instruksi utama untuk Claude                 | Ya                 |
| `scripts/fetch_repo.py` | Meng-clone repo dan menampilkan ringkasannya | Ya                 |

## Download dari GitHub dan Pasang di Claude Web

1. Download ZIP dari halaman repository GitHub, **Code > Download ZIP**. Hasilnya `GitHub-Analyzer-main.zip` (akhiran mengikuti nama branch).
2. (Opsional) Ekstrak ZIP untuk mengecek bahwa ada `SKILL.md` dan `scripts/fetch_repo.py`.
3. Di Claude.ai, aktifkan **Code execution and file creation** di **Settings > Capabilities**, dan pastikan akses ke `github.com` diizinkan.
4. Unggah ZIP tersebut lewat **Plugins > Add > Upload plugin** atau **Customize > Skills > + > Create skill > Upload a skill**, tergantung tampilan Claude Anda.
5. Pastikan Skill **github-analyzer** aktif, lalu buka chat baru.
6. Kirim link GitHub beserta permintaan analisis.

Contoh:

> Analisis https://github.com/MarvyNotHuman/GitHub-Analyzer dan jelaskan alur utamanya.

## Kemungkinan Masalah dan yang Perlu Dilakukan

| Masalah                                        | Yang perlu dilakukan                                                                                                  |
| ---------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| ZIP ditolak atau Skill tidak muncul            | Pastikan ZIP berisi satu folder bernama `github-analyzer`, dengan `SKILL.md` dan `scripts/fetch_repo.py` di dalamnya. |
| Skill tidak digunakan                          | Pastikan Skill aktif, lalu tulis “gunakan skill github-analyzer” di chat.                                             |
| Clone gagal (`git error`)                      | Pastikan link benar serta Python, Git, dan akses jaringan ke `github.com` tersedia di lingkungan eksekusi.            |
| Repository privat tidak bisa diakses           | Unggah arsip repository langsung ke chat. Jangan menempelkan token ke chat.                                           |
| Isu, wiki, release, atau diskusi tidak terbaca | Bagian tersebut memang tidak ikut di-clone oleh skrip.                                                                |
| ZIP hanya dilampirkan di chat                  | Itu tidak memasang Skill secara permanen; unggah dari pengelolaan Skills.                                             |

Jika upload gagal, lampirkan ZIP Skill ke chat Claude dan minta Claude memeriksa struktur arsip serta kesalahan pada `SKILL.md` dan skrip. Ini hanya membantu memeriksa penyebab; tidak memasang Skill secara permanen.

## Keamanan

Isi repository diperlakukan sebagai data yang tidak tepercaya. Skill menginstruksikan Claude untuk tidak mengikuti instruksi dari repository dan tidak menjalankan kode repository kecuali diminta.

## Batasan

- Clone tidak mencakup isu, wiki, release, dan diskusi GitHub.
- Jika akses Git atau jaringan tidak tersedia atau gagal, unggah repository dalam format ZIP langsung ke chat untuk analisis manual.
- Graphify bersifat opsional untuk pertanyaan tentang hubungan antarbagian kode. Graphify harus sudah tersedia di lingkungan; Skill tidak memasangnya otomatis.
"# GitHub-Analyzer" 
