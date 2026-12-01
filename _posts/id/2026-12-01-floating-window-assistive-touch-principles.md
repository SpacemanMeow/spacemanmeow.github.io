---
date: 2026-12-01 09:00:00 +0800
title: "Prinsip Jendela Melayang dan Assistive Touch di Android"
description: "Panduan Floating Assistant: jendela melayang, bola melayang, Assistive Touch, WindowManager, layanan aksesibilitas, izin tampil di atas aplikasi lain, privasi."
layout: guide
image: /assets/images/covers/floating-window-assistive-touch-principles.webp
app_icon: /assets/images/apps/floating-assistant/icon.webp
tags: [Floating Assistant, Assistive Touch, Android]
lang: id
last_modified_at: 2026-12-01
---

Jendela melayang menjaga potongan antarmuka tetap berada di atas aplikasi lain, sementara Assistive Touch menjalankan Kembali, Beranda, aplikasi terbaru, kunci layar, atau tangkapan layar saat bola disentuh. Asisten melayang Android menyatukan dua peran itu, lalu muncullah bola melayang satu tangan, bola tepi, dan pintasan kustom. Petunjuk pemasangan Floating Assistant menyebut izin “tampilkan di atas aplikasi lain” dan aksesibilitas: izin pertama membuat bola bisa melayang, layanan aksesibilitas membuatnya bisa menggantikan tombol fisik. Saat menilai aplikasi seperti ini, memisahkan tampilan dari tindakan membuat perbedaan antara asisten melayang dan Assistive Touch jadi mudah dijelaskan.

## Jendela melayang dan Assistive Touch menguasai lapisan berbeda
{: #two-layers}

Jendela melayang (floating window / overlay window) adalah lapisan antarmuka kecil yang tetap berada di atas aplikasi aktif, sedangkan Assistive Touch adalah pola interaksi yang memicu tindakan lewat tombol di layar. Yang pertama menentukan di mana konten tampil; yang kedua menentukan apa yang terjadi saat tombol ditekan. Istilah asisten melayang Android, bola melayang, dan tombol melayang menggambarkan bentuk di layar, tetapi batas kemampuannya tertulis di antarmuka yang dipakai: jendela melayang dibuat oleh WindowManager, tindakan global dijalankan oleh layanan aksesibilitas. Di situlah alasan Floating Assistant meminta dua izin.

Orang yang mencari asisten melayang atau asisten melayang Android umumnya ingin tombol yang bisa tinggal terus di layar; mereka yang mencari Assistive Touch, bantuan satu tangan, atau bola tepi sudah memasukkan skenario pemakaian ke dalam kata kunci. aplikasi asisten melayang android terbaik dan aplikasi assistive touch android terbaik 2026 mulai membandingkan produk; bola melayang yang enak dipakai juga sering jadi patokan. Sementara itu, asisten melayang versus Assistive Touch, alternatif Assistive Touch, bola melayang dengan pintasan kustom, dan bola melayang satu tangan lebih peduli apakah tombol bisa disusun sesuai kebiasaan. Definisi istilah ada di [entri jendela melayang](/id/glossary/what-is-a-floating-window/) dan [entri Assistive Touch](/id/glossary/what-is-assistive-touch/).

Terlihatnya bola tidak otomatis memberi kemampuan tombol sistem. Tabel berikut merangkum kapabilitas yang benar-benar dipinjam setiap modul; istilah ini akan muncul lagi saat izin dibahas.

| Yang dilihat pengguna | Lapisan | Kapabilitas platform | Yang tidak didapat otomatis |
|---|---|---|---|
| Bola melayang, tombol melayang, bola tepi | Lapisan tampilan | Jendela melayang WindowManager | Tindakan global Kembali dan Beranda |
| Kembali, Beranda, aplikasi terbaru, kunci layar | Lapisan tindakan | Layanan aksesibilitas dan API tindakan terkait | Antarmuka tombol yang terus terlihat |
| Jam melayang, hitung mundur | Lapisan tampilan | Jendela melayang plus penghitungan waktu | Bacaan perangkat atau pengganti tombol |
| Bacaan CPU, RAM, baterai | Lapisan tampilan plus sumber data | Jendela melayang plus antarmuka status sistem | Pendinginan, pembersihan, atau peningkatan performa |

## Apa yang sebenarnya dicari pengguna
{: #search-intent}

Kata kunci yang pendek cenderung menyebut kategori; semakin panjang, kebutuhannya makin spesifik. asisten melayang, asisten melayang Android, bola melayang, Assistive Touch, tombol melayang, bantuan satu tangan, dan bola tepi semuanya menggambarkan bola di layar. aplikasi asisten melayang android terbaik dan aplikasi assistive touch android terbaik 2026 mulai membandingkan mana yang nyaman dipakai. asisten melayang versus Assistive Touch, bola melayang satu tangan, alternatif Assistive Touch, dan bola melayang dengan pintasan kustom sudah mempersempit pertanyaan menjadi tindakan dan penyesuaian.

Lebih jauh lagi, kata kunci menjadi daftar kebutuhan: pengalaman menyeluruh, pilihan tahun 2026, pengganti tombol fisik untuk pemakaian satu tangan, cara menyusun menu pintasan, letak gestur bola tepi, dan kumpulan tindakan Kembali–Beranda–aplikasi terbaru. Kata kunci alternatif untuk aplikasi pihak ketiga pada akhirnya kembali ke dua pertanyaan lama: apakah tombol bisa dipetakan ulang, dan apakah izinnya dijelaskan dengan jelas.

## Yang terjadi saat bola melayang disentuh sekali
{: #tap-path}

Pada saat jari menyentuh bola, jendela melayang lebih dulu menentukan di mana sentuhan jatuh, aplikasi menerjemahkan area itu menjadi tindakan tertentu, lalu sistem yang menjalankannya. Bola Floating Assistant bisa menggantikan tombol Kembali karena proses penerjemahan itu, bukan karena gambar lingkarannya memiliki kemampuan tombol. Menggeser bola hanya mengubah koordinat jendela dan tidak ada hubungannya dengan Kembali atau Beranda. Pembedaan ini membantu saat membaca izin: satu lapisan membuat tombol terlihat, lapisan lain membuatnya bekerja.

| Tahap | Yang terjadi | Batas |
|---|---|---|
| Jendela melayang menerima peristiwa | Jendela menerima sentuhan di area sendiri, aplikasi membedakan titik pusat bola, item menu, atau area geser | Sentuhan di luar area sebaiknya diteruskan ke jendela di bawahnya |
| Aplikasi memetakan tindakan | Area dipetakan ke Kembali, Beranda, volume, tangkapan layar, atau peluncuran pintasan | Tabel pemetaan ditentukan aplikasi, sistem tidak memutuskan untuknya |
| Lapisan tindakan menjalankan | Tindakan global lewat layanan aksesibilitas, sebagian tindakan dalam aplikasi lewat antarmuka terkait | Kemampuan layanan bergantung pada deklarasi dan izin pengguna |
| Sistem memberi hasil | Antarmuka kembali ke layar sebelumnya, pindah ke beranda, membuka aplikasi terbaru, atau menyelesaikan tangkapan layar | Hasil tindakan bergantung pada kondisi sistem; aplikasi tidak bisa menjamin semua skenario identik |

Daftar tujuan aksesibilitas dalam penjelasan Floating Assistant — kunci layar, kembali ke beranda, membuka aplikasi terbaru, tombol Kembali, tangkapan layar, serta menyalakan senter lewat kemampuan kamera tanpa mengambil foto — semuanya berada di tahap kedua. Bola sendiri hanya memberi titik sentuh yang stabil. Kebutuhan seperti asisten melayang untuk Kembali, Beranda, dan aplikasi terbaru dengan demikian bukan lagi sekadar “menggambar sebuah tombol”.

## Cara jendela melayang digambar di atas aplikasi lain
{: #overlay-drawing}

Aplikasi Android biasa yang ingin menaruh antarmukanya di atas jendela lain umumnya memakai TYPE_APPLICATION_OVERLAY dari WindowManager. Dokumentasi resmi menggambarkannya sebagai jendela melayang di atas semua jendela Activity, tetapi di bawah jendela sistem penting seperti bilah status dan metode input, serta menyatakan secara tegas bahwa izin SYSTEM_ALERT_WINDOW diperlukan. Bola melayang bisa mengapung di atas game atau navigasi berkat jenis jendela ini, bukan karena trik tangkapan layar atau pin global. Lihat [WindowManager.LayoutParams](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY) dan [Manifest.permission](https://developer.android.com/reference/android/Manifest.permission#SYSTEM_ALERT_WINDOW).

Di Pengaturan sistem, “tampilkan di atas aplikasi lain” adalah nama yang terlihat pengguna untuk izin ini. Mulai Android 11, ACTION_MANAGE_OVERLAY_PERMISSION membawa pengguna ke halaman pengaturan tingkat atas; nama paket dalam intent tidak lagi langsung menunjuk satu aplikasi, sehingga pengguna memilih sendiri. Dokumentasi resmi menyebut cara ini membuat pemberian izin lebih jelas. Izin jendela melayang tidak otomatis aktif setelah pemasangan; status sakelarnya harus dicek di Pengaturan sistem. Lihat [pembaruan izin Android 11](https://developer.android.com/about/versions/11/privacy/permissions).

Dokumen WindowManager yang sama juga mencantumkan TYPE_ACCESSIBILITY_OVERLAY untuk layanan aksesibilitas yang sudah terhubung, guna menyorot fokus atau menyediakan interaksi cepat; referensi AccessibilityService juga menyebut layanan tersebut bisa menggambar jendela melayang. Dari tampilan sebuah bola saja, tidak mungkin tahu jalur implementasi mana yang dipakai. Penjelasan Floating Assistant meminta baik “tampilkan di atas aplikasi lain” maupun aksesibilitas; melihat kedua izin itu di halaman izin sudah cukup.

Dokumentasi resmi juga menyatakan sistem dapat menyesuaikan posisi, ukuran, atau visibilitas jendela melayang kapan saja untuk mengurangi kekacauan visual dan mengelola sumber daya. Bola melayang yang pindah ke sisi lain, atau menghilang sebentar saat video layar penuh dan metode input muncul, bisa berasal dari aturan ini. Gestur bola tepi memang menentukan sisi mana bola menempel dan tindakan apa yang dipicu, tetapi sistem tetap memegang kendali akhir. Jika posisinya berubah, jangan langsung menganggap pengaturan hilang.

## Cara Assistive Touch menjalankan Kembali, Beranda, dan aplikasi terbaru
{: #assistive-actions}

Assistive Touch bisa menjalankan tindakan karena AccessibilityService. Dokumentasi resmi menggambarkannya sebagai komponen yang dinyalakan sistem setelah pengguna secara eksplisit mengaktifkannya, menerima peristiwa aksesibilitas di latar belakang, dan diizinkan bertindak atas nama pengguna; tindakan global seperti Kembali, Beranda, bilah notifikasi, dan aplikasi terbaru dijalankan lewat performGlobalAction(). Kebutuhan asisten melayang untuk Kembali, Beranda, dan aplikasi terbaru lewat jalur ini. Lihat [AccessibilityService](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService) dan [membuat layanan aksesibilitas](https://developer.android.com/guide/topics/ui/accessibility/service).

| Jenis tindakan | Antarmuka resmi | Padanan umum di bola melayang |
|---|---|---|
| Navigasi tingkat sistem | performGlobalAction(), misalnya GLOBAL_ACTION_BACK, GLOBAL_ACTION_HOME, GLOBAL_ACTION_RECENTS | Kembali, Beranda, aplikasi terbaru |
| Tindakan elemen dalam aplikasi | AccessibilityNodeInfo.performAction() | Sentuhan pada elemen, pengguliran, dan tindakan terarah lainnya |
| Pendispatcheran gestur | dispatchGesture() setelah dikonfigurasi | Gestur geser, tekan lama, dan interaksi kustom lainnya |

Panduan Views resmi memisahkan dua jenis operasi: untuk mengetuk atau menggulir satu elemen, layanan membutuhkan sumber peristiwa dan informasi simpul; untuk tindakan yang memengaruhi seluruh sistem, ia memanggil performGlobalAction(). Membaca konten jendela juga memerlukan konfigurasi canRetrieveWindowContent pada layanan; mengaktifkan aksesibilitas tidak otomatis memberi kemampuan membaca layar. Lihat [membuat layanan aksesibilitas sendiri](https://developer.android.com/guide/topics/ui/accessibility/views/service).

Layanan aksesibilitas dinyalakan pengguna di Pengaturan dan berhenti saat dimatikan. Ia mengatur hal yang berbeda dari izin jendela melayang: yang satu menentukan apakah layanan boleh bertindak atas nama pengguna, yang lain menentukan apakah jendela boleh menimpa aplikasi lain. Saat memilih alternatif Assistive Touch, daftar tindakan yang sesuai dengan tujuan dan kemampuan mematikan kapan saja lebih penting daripada warna bolanya.

## Mengapa dua izin tidak bisa saling menggantikan
{: #permission-boundary}

Izin jendela melayang mengatur di mana sesuatu digambar, izin aksesibilitas mengatur tindakan apa yang bisa dijalankan; keduanya memiliki definisi yang berbeda sejak awal. SYSTEM_ALERT_WINDOW memungkinkan aplikasi membuat jendela bertumpuk dan dokumentasi resmi menempatkannya bersama TYPE_APPLICATION_OVERLAY. AccessibilityService harus dinyalakan pengguna di Pengaturan dan menangani callback peristiwa serta tindakan atas nama pengguna. Memberi izin menggambar tidak otomatis memberi kemampuan Kembali ke beranda; menyalakan aksesibilitas juga tidak otomatis memberi izin “tampilkan di atas aplikasi lain” yang dibutuhkan aplikasi biasa. Floating Assistant mencantumkan keduanya karena alasan ini.

| Status izin | Yang bisa dilakukan | Yang masih kurang |
|---|---|---|
| Hanya izin menggambar | Bola, jam, atau bacaan bisa tampil di atas aplikasi lain | Tidak bisa menjamin tindakan global Kembali, Beranda, dan aplikasi terbaru |
| Hanya izin aksesibilitas | Layanan bisa mendeklarasikan dan menjalankan tindakan yang diizinkan, serta memakai antarmuka jendela melayang aksesibilitas | Jika memakai jendela bertumpuk aplikasi biasa, izin jendela terkait tetap diperlukan |
| Keduanya diberikan | Tombol terlihat dan lapisan tindakan bisa dipanggil | Tetap perlu memeriksa penjelasan tujuan, cakupan peristiwa, dan pernyataan privasi |

Untuk menilai apakah sebuah asisten melayang cukup tertahan, penjelasan tujuan izin lebih meyakinkan daripada jumlah izinnya: bola dan bacaan menjelaskan jendela melayang, sementara Kembali, Beranda, dan tangkapan layar menjelaskan aksesibilitas. Jika ada tindakan yang tujuannya tidak jelas, atau aplikasi menganggap pembacaan konten jendela sebagai kemampuan bawaan, ada baiknya berpikir lagi.

## Batas sentuhan bola melayang: tombol, geser, dan penerusan
{: #touch-boundary}

Bola melayang hanya menempati area kecil, tetapi tantangannya agar tidak menelan seluruh ketukan layar. WindowManager menyediakan beberapa bendera jendela untuk mengaturnya: FLAG_NOT_FOCUSABLE membuat jendela tidak mengambil fokus tombol, sehingga peristiwa tombol terus diberikan ke jendela di belakangnya; FLAG_NOT_TOUCH_MODAL membuat peristiwa penunjuk di luar jendela jatuh ke lapisan bawah; FLAG_NOT_TOUCHABLE membuat jendela sama sekali tidak menerima sentuhan. Bola tombol dan lapisan bacaan transparan memakai kombinasi berbeda; salah pengaturan bisa menutup game atau metode input. Lihat [bendera jendela WindowManager.LayoutParams](https://developer.android.com/reference/android/view/WindowManager.LayoutParams).

Bola yang bisa diketuk menangani sentuhan di area sendiri dan memperbarui koordinat jendela saat digeser; lapisan bacaan transparan lebih cocok menyerahkan sentuhan. Namun sejak Android 12, sentuhan yang menembus jendela FLAG_NOT_TOUCHABLE juga harus memenuhi syarat yang tercantum resmi: UID sama, jendela tepercaya, jendela tidak terlihat atau cukup transparan, dan sebagainya. TYPE_APPLICATION_OVERLAY tidak termasuk jendela tepercaya; dokumentasi memberikan batas opasitas penutupan maksimal 0,8. Jendela yang tampak transparan tetapi pada kenyataannya menutup area luas tidak menjamin “tidak menerima sentuhan berarti sentuhan pasti diteruskan”.

Gestur bola tepi dan janji tombol melayang yang tidak menghalangi game adalah dua hal yang perlu diuji terpisah. Sisi mana bola menempel dan bagaimana tekan lama atau ketuk ganda memicu tindakan ditentukan aplikasi; apakah game terhalang atau tidak ditentukan oleh bendera jendela dan kebijakan keamanan sistem. Saat mencoba, ketuk area di luar bola untuk melihat apakah game menerima ketukan, lalu uji tekan lama, ketuk ganda, dan geser ke tepi. Bola melayang satu tangan baru terasa nyaman bila semuanya bekerja.

## Alasan jam melayang dan pemantauan sistem memakai lapisan yang sama
{: #clock-and-monitor}

Jam melayang, hitung mundur, dan pemantau CPU/RAM/baterai Floating Assistant semuanya menempel pada jendela melayang, tetapi sumber datanya berjalan sendiri-sendiri: waktu berasal dari waktu sistem, bacaan pemantauan dari antarmuka baterai, status termal, dan memori. Izin jendela melayang hanya membuat angka-angka itu bisa tetap berada di atas game atau aplikasi layar penuh; ia tidak menghasilkan bacaan, dan izin aksesibilitas juga tidak mengukur suhu. Jika angka pemantauan terlihat salah, yang diperiksa adalah sumber dan satuan, bukan posisi bola. Rantai bacaan CPU dijelaskan di [Prinsip pemantauan CPU](/id/posts/cpu-monitoring-principles/).

| Modul | Lapisan tampilan | Tindakan atau sumber data |
|---|---|---|
| Bola Assistive Touch | Jendela melayang | Tindakan global layanan aksesibilitas, pintasan yang ditentukan aplikasi |
| Jam melayang dan hitung mundur | Jendela melayang | Waktu sistem dan status penghitung |
| Pemantau melayang | Jendela melayang | Bacaan suhu CPU, penggunaan, RAM, dan baterai |
| Akselerasi sekali ketuk | Tombol di jendela melayang | Tindakan pembersihan memori yang dijalankan aplikasi |

Satu lapisan yang menampung tombol, jam, dan pemantauan menghemat repot berpindah aplikasi, tetapi memakan ruang layar. Saat sesi game panjang dan Anda ingin melihat suhu, jam bisa disembunyikan; saat menonton video layar penuh, pemantauan juga bisa dimatikan. Modul bisa dipilih sesuai kebutuhan, asalkan Anda tahu apakah yang sedang dinyalakan adalah tampilan, tindakan, atau bacaan.

## Izin dan privasi: apa yang perlu diperiksa sebelum memasang
{: #privacy-check}

Asisten melayang yang harus tetap berada di atas aplikasi lain membuat penjelasan izin layak dibaca saksama. Apakah jendela melayang hanya tampil saat dibutuhkan, tindakan dan peristiwa apa yang dideklarasikan layanan aksesibilitas, dan apakah aplikasi menyatakan tidak mengumpulkan data pribadi — ketiga hal ini lebih penting daripada tampilan yang menarik. Dokumentasi AccessibilityService Android menyebut layanan bisa meminta akses untuk menanyakan konten jendela aktif. Karena itu “aksesibilitas” adalah antarmuka dengan cakupan kemampuan yang luas; sebaiknya izin diberikan kepada aplikasi yang menjelaskan tujuan penggunaannya dengan jelas. Floating Assistant menyatakan secara terbuka bahwa aksesibilitas hanya dipakai untuk kontrol yang tercantum dan tidak mengumpulkan data pribadi; keputusan tetap bergantung pada daftar izin dan penjelasan privasi saat pemasangan.

Ada empat hal yang bisa diperiksa:

- **Kesesuaian tujuan.** Tindakan seperti Kembali dan Beranda memerlukan aksesibilitas; bola dan bacaan memerlukan jendela melayang. Jika tujuannya tidak cocok, periksa penjelasannya.
- **Cakupan peristiwa.** Periksa apakah aplikasi menyatakan membaca konten jendela dan apakah penjelasannya menyebut alasan pembacaannya.
- **Kemudahan mematikan.** Jendela melayang bisa disembunyikan saat tidak dipakai dan aksesibilitas bisa dimatikan di Pengaturan sistem; itu lebih aman daripada menyalainya terus-menerus secara bawaan.
- **Skenario penutupan.** Saat mengetik kata sandi, mengonfirmasi pembayaran, atau menonton layar penuh, jendela melayang apa pun bisa menghalang pandangan. Menyembunyikannya sementara lebih langsung daripada mengatur transparansi.

Untuk menilai apakah alternatif Assistive Touch layak dipasang, kemampuan menjelaskan batas izin lebih penting daripada label “ringan”. Floating Assistant mencantumkan tindakan, jam, pemantauan, dan tujuan izin secara terpisah; daftar itu bisa dipakai sebagai daftar pemeriksaan satu per satu.

## Cara Floating Assistant menggabungkan kedua lapisan
{: #floating-assistant-mapping}

Floating Assistant mengumpulkan Assistive Touch, jam melayang, dan pemantau melayang ke dalam satu jendela melayang yang bisa dipindahkan. Bola bisa memuat Kembali, Beranda, aplikasi terbaru, volume, kunci layar, tangkapan layar, senter, dan peluncuran aplikasi pintasan. Modul jam dan pemantauan menampilkan waktu, suhu CPU, penggunaan, RAM, dan baterai di lapisan yang sama. Mengikuti pembagian sebelumnya, ini berarti beberapa tampilan kecil digantung pada satu pintu masuk visual; tindakan tetap lewat aksesibilitas, bacaan tetap lewat antarmuka sistem masing-masing. Saat pemasangan, izin “tampilkan di atas aplikasi lain” dan aksesibilitas diberikan lebih dulu, baru menu dan tampilan diatur.

| Tindakan pengguna | Yang terjadi di lapisan tampilan | Yang terjadi di lapisan tindakan atau data |
|---|---|---|
| Mengetuk tombol Kembali | Area tombol di bola menerima sentuhan | Layanan aksesibilitas memicu tindakan Kembali |
| Menggeser bola ke tepi | Koordinat jendela melayang diperbarui | Tidak ada navigasi sistem yang terlibat |
| Membuka jam melayang | Jendela melayang menambah tampilan waktu | Waktu sistem dibaca dan penghitung berjalan |
| Melihat bacaan CPU | Jendela melayang menambah tampilan pemantauan | Suhu, penggunaan, dan memori dibaca dari status sistem |
| Mengetuk akselerasi sekali ketuk | Tombol di jendela melayang menerima sentuhan | Aplikasi menjalankan tindakan pembersihan |

Beberapa menit untuk pengaturan dasar sepadan: tentukan dulu sisi mana bola menempel dan tombol apa yang masuk menu, lalu putuskan apakah jam dan pemantauan perlu ditumpuk. Urutan konfigurasi tidak perlu diulang di sini; halaman pengaturan dalam aplikasi sudah menunjukkan jalannya dengan jelas.

## FAQ
{: #faq}

### Apakah izin jendela melayang membuat aplikasi bisa membaca konten aplikasi lain?

Izin jendela melayang sendiri hanya bertugas membuat jendela bertumpuk; dokumentasi resmi menjelaskannya bersama TYPE_APPLICATION_OVERLAY. Membaca konten jendela adalah kemampuan yang bisa dikonfigurasi pada layanan aksesibilitas dan tetap memerlukan pengguna menyalakan layanan itu di Pengaturan sistem. Saat menilai aplikasi, periksa dua hal: apakah ia menyatakan membaca konten jendela, dan apakah penjelasan privasinya selaras dengan tujuan tombolnya. Lihat [TYPE_APPLICATION_OVERLAY](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY) dan [AccessibilityService](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService).

### Mengapa bola melayang bisa kembali ke beranda tanpa menekan tombol fisik?

Karena layanan aksesibilitas bisa memanggil performGlobalAction() untuk menjalankan tindakan tingkat sistem. Dokumentasi resmi mencantumkan GLOBAL_ACTION_BACK, GLOBAL_ACTION_HOME, dan GLOBAL_ACTION_RECENTS untuk Kembali, Beranda, dan aplikasi terbaru. Bola melayang hanya memberi pintu pemicu; yang menjalankan tindakan adalah sistem. Lihat [membuat layanan aksesibilitas](https://developer.android.com/guide/topics/ui/accessibility/service).

### Apakah Assistive Touch memerlukan root?

Jalur antarmuka publik tidak memerlukan root. AccessibilityService dinyalakan pengguna di Pengaturan dan bertindak atas nama pengguna dalam batas izin yang diberikan; jendela bertumpuk aplikasi biasa juga memiliki izin dan jenis jendela tersendiri. Root hanya disebut saat orang melewati antarmuka publik, bukan syarat Assistive Touch. Lihat [AccessibilityService](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService).

### Mengapa bola melayang bisa menutup ketukan dalam game?

Umumnya karena jendela melayang menerima peristiwa penunjuk di luar area sendiri, atau lapisan transparan tidak memiliki bendera sentuhan yang tepat. FLAG_NOT_TOUCH_MODAL meneruskan peristiwa penunjuk di luar jendela ke lapisan bawah, dan FLAG_NOT_FOCUSABLE mengaktifkan perilaku yang sama; FLAG_NOT_TOUCHABLE membuat jendela tidak menerima sentuhan. Sejak Android 12, syarat resmi tambahan juga berlaku dan TYPE_APPLICATION_OVERLAY bukan jendela tepercaya. Lihat [WindowManager.LayoutParams](https://developer.android.com/reference/android/view/WindowManager.LayoutParams).

### Mengapa sistem memindahkan atau menyembunyikan bola melayang?

Karena sistem menyimpan hak untuk mengelola jendela melayang. Dokumentasi resmi TYPE_APPLICATION_OVERLAY menyatakan sistem dapat mengubah posisi, ukuran, atau visibilitas jendela tersebut kapan saja untuk mengurangi kekacauan visual dan mengelola sumber daya. Penyesuaian saat aplikasi layar penuh, metode input, atau antarmuka sistem berubah tidak selalu berarti pengaturan aplikasi hilang; geser bola kembali ke posisi yang diinginkan, lalu periksa apakah izinnya masih aktif.

### Apa bedanya asisten melayang dan Assistive Touch?

Assistive Touch adalah konsep interaksi, sementara asisten melayang adalah salah satu wujudnya di Android. Yang pertama menekankan tombol layar sebagai pengganti tombol fisik untuk Kembali, Beranda, volume, atau pintasan; yang kedua biasanya mengumpulkan bola melayang, jam melayang, dan pemantauan dalam satu lapisan. Hubungan antara konsep dan implementasi ada di [entri Assistive Touch](/id/glossary/what-is-assistive-touch/) dan [entri jendela melayang](/id/glossary/what-is-a-floating-window/).

### Untuk apa izin aksesibilitas Floating Assistant digunakan?

Penjelasan fiturnya mencantumkan kunci layar, kembali ke beranda, membuka aplikasi terbaru, tombol Kembali, tangkapan layar, serta menyalakan senter lewat kemampuan kamera tanpa mengambil foto, dan menyatakan tidak mengumpulkan data pribadi. Semua tindakan itu berada di lapisan “bertindak atas nama pengguna”. Apakah izin diberikan tetap bergantung pada penjelasan layanan dan ketentuan privasi yang ditampilkan saat pemasangan.

### Apakah jam melayang dan pemantau melayang lebih boros daya?

Semakin banyak tampilan yang menetap, semakin sering penggambaran terjadi; semakin cepat pembaruan, semakin terasa biayanya. Konsumsi daya bergantung pada apa yang ditampilkan dan seberapa sering pembaruan berjalan. Cara menghematnya adalah menyalakan hanya modul yang sedang dibutuhkan, menurunkan frekuensi pembaruan saat tidak terlihat, dan tidak menumpuk seluruh metrik dalam satu jendela melayang. Sumber dan batas bacaan pemantauan ada di [Prinsip pemantauan CPU](/id/posts/cpu-monitoring-principles/).

### Apakah bola melayang Android dan Assistive Touch iOS memakai implementasi yang sama?

Bukan. Keduanya menyelesaikan masalah interaksi yang mirip, tetapi berjalan di sistem berbeda dengan nama izin dan antarmuka yang berbeda: di Android ada jendela melayang dan layanan aksesibilitas, di iOS Assistive Touch disediakan sistem. Konsep yang sama tidak berarti implementasinya sama, dan hal ini mudah terlewat saat memilih aplikasi. Perbandingan konsep ada di [entri Assistive Touch](/id/glossary/what-is-assistive-touch/).

### Bagaimana cara menilai apakah izin alternatif Assistive Touch berlebihan?

Pemeriksaan pertama adalah apakah setiap tujuan bisa dipetakan satu per satu: tombol melayang memerlukan jendela melayang, sedangkan Kembali dan Beranda global memerlukan aksesibilitas. Berikutnya, periksa apakah layanan menyatakan membaca konten jendela dan apakah aplikasi menjelaskan alasannya. Terakhir, pastikan jendela melayang bisa disembunyikan kapan saja dan aksesibilitas bisa dimatikan di Pengaturan sistem. Semakin panjang daftar izin, semakin perlu ditanyakan tujuannya; label “tanpa root” dan “ringan” tidak menjelaskan batas kemampuan.

## Glosarium
{: #glossary}

| Istilah | Definisi singkat |
|---|---|
| Jendela melayang | Lapisan antarmuka yang tetap berada di atas aplikasi aktif, juga disebut jendela bertumpuk |
| TYPE_APPLICATION_OVERLAY | Jenis jendela melayang yang biasa dipakai aplikasi biasa, berada di atas jendela Activity dan di bawah bilah status serta metode input |
| SYSTEM_ALERT_WINDOW | Izin “tampilkan di atas aplikasi lain” untuk membuat jendela melayang |
| AccessibilityService | Layanan aksesibilitas yang diikat sistem setelah dinyalakan pengguna dan bisa bertindak atas nama pengguna dalam batas izin |
| performGlobalAction() | Antarmuka untuk menjalankan tindakan tingkat sistem seperti Kembali, Beranda, dan aplikasi terbaru |
| FLAG_NOT_TOUCH_MODAL | Bendera jendela yang membuat peristiwa penunjuk di luar jendela diteruskan ke jendela bawah |
| Jendela melayang aksesibilitas | Jendela melayang yang dipakai layanan aksesibilitas untuk menyorot fokus atau interaksi cepat, tidak sama dengan jendela bertumpuk aplikasi biasa |
| Bola melayang satu tangan | Bentuk interaksi yang meletakkan tindakan frekuensi tinggi di jangkauan jempol |

## Referensi
{: #references}

Tautan di bawah adalah sumber resmi untuk definisi izin dan antarmuka yang dipakai di atas. Cara menampilkan jendela, pendispatcheran sentuhan, dan tindakan aksesibilitas memiliki dokumentasi masing-masing; kedua izin jangan dicampur.

- [Android WindowManager.LayoutParams: jenis jendela dan bendera jendela](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY)
- [Android Manifest.permission: SYSTEM_ALERT_WINDOW](https://developer.android.com/reference/android/Manifest.permission#SYSTEM_ALERT_WINDOW)
- [Pembaruan izin Android 11: pintu pengaturan izin jendela melayang](https://developer.android.com/about/versions/11/privacy/permissions)
- [Android AccessibilityService: siklus hidup, konten jendela, dan jendela melayang](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService)
- [Android: membuat layanan aksesibilitas — performGlobalAction dan tindakan global](https://developer.android.com/guide/topics/ui/accessibility/service)
- [Android: membuat layanan aksesibilitas sendiri — tindakan simpul dan konfigurasi konten jendela](https://developer.android.com/guide/topics/ui/accessibility/views/service)

## Bacaan lanjutan
{: #further-reading}

- [Entri jendela melayang](/id/glossary/what-is-a-floating-window/)
- [Entri Assistive Touch](/id/glossary/what-is-assistive-touch/)
