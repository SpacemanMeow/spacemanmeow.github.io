---
date: 2026-12-01 09:00:00 +0800
title: "Tetingkap Terapung, Assistive Touch: Prinsip Bola Terapung"
description: "Panduan Floating Assistant: WindowManager, SYSTEM_ALERT_WINDOW dan perkhidmatan aksesibiliti; tetingkap terapung, bola terapung, kebenaran dan privasi."
layout: guide
image: /assets/images/covers/floating-window-assistive-touch-principles.webp
app_icon: /assets/images/apps/floating-assistant/icon.webp
tags: [Floating Assistant, Assistive Touch, Android]
lang: ms
last_modified_at: 2026-12-01
---

Tetingkap terapung mengekalkan sebahagian kecil antara muka di atas aplikasi lain, manakala Assistive Touch melaksanakan tindakan seperti kembali, skrin utama, aplikasi terbaru, kunci skrin atau tangkapan skrin apabila bola ditekan. Pembantu terapung Android menggabungkan kedua-dua perkara itu, lalu menghasilkan bola terapung untuk kawalan satu tangan, bola terapung tepi dan pintasan tersuai. Nota pemasangan Floating Assistant menyebut "paparkan di atas aplikasi lain" dan aksesibiliti: kebenaran pertama membolehkan bola kekal terapung, yang kedua membolehkannya menggantikan butang fizikal. Apabila menilai aplikasi sebegini, asingkan lapisan paparan daripada lapisan tindakan; perbezaan antara pembantu terapung dan Assistive Touch menjadi jelas dengan sendirinya.

## Tetingkap terapung dan Assistive Touch mengurus lapisan yang berbeza
{: #two-layers}

**Tetingkap terapung** (floating window / overlay window) ialah lapisan antara muka kecil yang kekal di atas aplikasi semasa, manakala **Assistive Touch** ialah cara interaksi yang mencetuskan tindakan melalui butang pada skrin. Satu menentukan tempat kandungan dipaparkan, satu lagi menentukan apa yang berlaku selepas butang ditekan. Pembantu terapung Android, bola terapung dan butang terapung menggambarkan rupa di skrin; had keupayaannya terletak pada antara muka asas: lapisan overlay dicipta oleh WindowManager, tindakan global pula dijalankan oleh perkhidmatan aksesibiliti. Floating Assistant meminta kedua-dua kebenaran atas sebab itu.

Orang yang mencari pembantu terapung atau pembantu terapung Android selalunya mahukan butang yang kekal di skrin; mereka yang mencari Assistive Touch, pembantu satu tangan atau bola terapung tepi sudah menyatakan senario penggunaan dalam kata kunci. Pembantu terapung terbaik Android, Assistive Touch terbaik Android dan bola terapung yang paling berguna mula membandingkan produk; pembantu terapung lawan Assistive Touch, alternatif Assistive Touch, bola terapung boleh disesuaikan Android dan bola terapung untuk satu tangan lebih menumpukan pada sama ada butang boleh disusun mengikut tabiat. Takrifan terma ada pada [entri tetingkap terapung](/ms/glossary/what-is-a-floating-window/) dan [entri Assistive Touch](/ms/glossary/what-is-assistive-touch/).

Bola yang kelihatan tidak automatik memiliki keupayaan butang sistem. Jadual berikut menyenaraikan kebolehan yang sebenarnya dipinjam oleh setiap modul; jadual ini dirujuk semula apabila kebenaran dibincangkan kemudian.

| Apa yang dilihat pengguna | Lapisan | Kebolehan platform | Apa yang tidak diperoleh secara automatik |
|---|---|---|---|
| Bola terapung, butang terapung, bola terapung tepi | Lapisan paparan | Tetingkap overlay WindowManager | Tindakan global kembali dan skrin utama |
| Kembali, skrin utama, aplikasi terbaru, kunci skrin | Lapisan tindakan | Perkhidmatan aksesibiliti dan API tindakan berkaitan | Antara muka butang yang kekal kelihatan |
| Jam terapung, kira detik | Lapisan paparan | Tetingkap overlay ditambah pengiraan masa | Bacaan peranti atau pengganti butang |
| Bacaan CPU, RAM dan bateri | Lapisan paparan ditambah sumber data | Tetingkap overlay ditambah antara muka status sistem | Penyejukan, pembersihan atau peningkatan prestasi |

## Apa yang sebenarnya dicari pengguna
{: #search-intent}

Semakin pendek sesuatu carian, semakin ia menyerupai nama kategori; semakin panjang, semakin khusus keperluannya. Pembantu terapung, pembantu terapung Android, bola terapung, Assistive Touch, butang terapung, pembantu satu tangan dan bola terapung tepi semuanya menggambarkan bola di skrin. Pembantu terapung terbaik Android, Assistive Touch terbaik Android dan bola terapung paling berguna mula membandingkan aplikasi mana yang lebih selesa digunakan. Pembantu terapung lawan Assistive Touch, bola terapung untuk satu tangan, alternatif Assistive Touch dan bola terapung boleh disesuaikan Android sudah mengecilkan soalan kepada tindakan dan penyesuaian.

Turun lagi, kata kunci hampir menjadi senarai keperluan: aplikasi pembantu terapung terbaik Android melihat pengalaman keseluruhan, aplikasi Assistive Touch terbaik Android 2026 menumpukan pilihan tahunan, bola terapung untuk satu tangan Android dan alternatif Assistive Touch Android mencari pengganti butang fizikal, pintasan bola terapung tersuai mahu tahu bagaimana menu disusun, gerak isyarat bola terapung tepi lebih mengambil berat tentang lokasi gerak isyarat, manakala butang pembantu terapung untuk kembali, skrin utama dan aplikasi terbaru hanya mahu satu set tindakan. Kata kunci persaingan seperti alternatif bola terapung Xiaomi, alternatif Assistive Touch Apple, alternatif titik putih kecil, alternatif Button Master, alternatif Floating Assistant SoftCircle, alternatif pembantu terapung Baishui, alternatif bola terapung Fooview dan alternatif tetingkap terapung Longzhu akhirnya kembali kepada dua soalan lama: bolehkah butang dipetakan semula, dan adakah kebenaran diterangkan dengan jelas.

## Apa berlaku apabila bola terapung ditekan sekali
{: #tap-path}

Pada detik jari menyentuh bola, tetingkap overlay terlebih dahulu menentukan kawasan sentuhan, kemudian aplikasi menterjemah kawasan itu kepada tindakan tertentu, dan akhirnya sistem melaksanakannya. Bola Floating Assistant dapat menggantikan butang kembali kerana terjemahan ini, bukan kerana lingkaran grafik itu sendiri mempunyai kuasa butang. Menyeret bola hanya mengemas kini koordinat tetingkap dan tidak berkait dengan tindakan kembali atau skrin utama. Perbezaan ini sangat berguna semasa membaca kebenaran: satu lapisan membuat butang kelihatan, lapisan lain membuat butang berfungsi.

| Peringkat | Apa yang berlaku | Sempadan |
|---|---|---|
| Overlay menerima acara | Tetingkap menerima sentuhan dalam kawasannya dan aplikasi menilai sama ada sentuhan itu pada tengah bola, item menu atau kawasan seretan | Klik di luar kawasan patut diserahkan kepada tetingkap di bawahnya |
| Aplikasi memetakan tindakan | Sesuatu kawasan dipetakan kepada kembali, skrin utama, kelantangan, tangkapan skrin atau pelancaran pintasan | Jadual pemetaan ditentukan aplikasi; sistem tidak membuat keputusan untuknya |
| Lapisan tindakan melaksanakan | Tindakan global melalui perkhidmatan aksesibiliti, sebahagian tindakan dalam aplikasi melalui antara muka berkaitan | Apa yang boleh dilakukan bergantung pada pengisytiharan perkhidmatan dan kebenaran pengguna |
| Sistem memberi hasil | Antara muka kembali ke skrin sebelum ini, bertukar ke skrin utama, membuka aplikasi terbaru atau menyiapkan tangkapan skrin | Hasil tindakan bergantung pada keadaan sistem; aplikasi tidak dapat menjamin setiap senario sama |

Senarai kegunaan aksesibiliti dalam penerangan Floating Assistant — kunci skrin, kembali ke skrin utama, membuka aplikasi terbaru, tindakan kembali, tangkapan skrin, serta menyalakan lampu suluh dengan keupayaan kamera tanpa mengambil gambar — semuanya berada pada peringkat kedua itu. Bola hanya memberi pengguna titik sentuhan yang stabil. Keperluan seperti butang pembantu terapung untuk kembali, skrin utama dan aplikasi terbaru tidak lagi sekadar "melukis satu butang" apabila dilihat sampai ke sini.

## Bagaimana tetingkap terapung dilukis di atas aplikasi lain
{: #overlay-drawing}

Aplikasi Android biasa yang mahu meletakkan antara muka di atas tetingkap lain lazimnya menggunakan TYPE_APPLICATION_OVERLAY melalui WindowManager. Dokumentasi rasmi menggambarkannya sebagai tetingkap overlay yang berada di atas semua tetingkap Activity tetapi di bawah tetingkap sistem kritikal seperti bar status dan papan kekunci, dan menyatakan secara jelas bahawa kebenaran SYSTEM_ALERT_WINDOW diperlukan. Bola terapung boleh muncul di atas game atau navigasi kerana jenis tetingkap ini; ia tidak berkait dengan tangkapan skrin atau helah "sentiasa di atas". Lihat [WindowManager.LayoutParams](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY) dan [Manifest.permission](https://developer.android.com/reference/android/Manifest.permission#SYSTEM_ALERT_WINDOW).

Nama yang dilihat pengguna dalam tetapan sistem ialah "paparkan di atas aplikasi lain", iaitu wajah bagi kebenaran tersebut. Sejak Android 11, ACTION_MANAGE_OVERLAY_PERMISSION membawa pengguna ke halaman tetapan peringkat atasan; nama pakej dalam intent tidak lagi terus membuka aplikasi tertentu dan pengguna perlu memilihnya sendiri. Dokumentasi rasmi menyatakan ini menjadikan pemberian kebenaran lebih jelas. Kebenaran tetingkap terapung tidak terus berkuat kuasa selepas pemasangan; status suis perlu disemak dalam tetapan sistem. Lihat [kemas kini kebenaran Android 11](https://developer.android.com/about/versions/11/privacy/permissions).

Dokumentasi WindowManager yang sama turut menyenaraikan TYPE_ACCESSIBILITY_OVERLAY untuk perkhidmatan aksesibiliti yang telah disambungkan bagi menyerlahkan fokus atau menyediakan interaksi pintas. Rujukan AccessibilityService juga menyebut bahawa perkhidmatan aksesibiliti boleh melukis overlay. Rupa sesuatu bola sahaja tidak dapat menentukan laluan pelaksanaannya. Floating Assistant meminta kedua-dua "paparkan di atas aplikasi lain" dan aksesibiliti, jadi halaman kebenaran kedua-dua itulah yang perlu dibaca.

Dokumentasi rasmi juga menyatakan sistem boleh melaras kedudukan, saiz atau kebolehlihatan tetingkap overlay pada bila-bila masa bagi mengurangkan kekacauan visual dan mengurus sumber. Bola terapung yang berpindah ke sisi lain, atau hilang sebentar apabila video skrin penuh dan papan kekunci muncul, boleh berpunca daripada peraturan ini. Gerak isyarat bola terapung tepi boleh menentukan sisi mana bola melekat dan tindakan apa yang dicetuskan, tetapi sistem masih mengekalkan kawalan akhir; apabila kedudukan berubah, jangan terus menganggap tetapan hilang.

## Bagaimana Assistive Touch melaksanakan kembali, skrin utama dan aplikasi terbaru
{: #assistive-actions}

Assistive Touch dapat melaksanakan tindakan kerana AccessibilityService. Dokumentasi rasmi menggambarkannya sebagai komponen yang dimulakan oleh sistem selepas pengguna mengaktifkannya secara jelas, menerima acara aksesibiliti di latar belakang dan dibenarkan bertindak bagi pihak pengguna; tindakan global seperti kembali, skrin utama, panel notifikasi dan aplikasi terbaru diselesaikan melalui performGlobalAction(). Keperluan seperti butang pembantu terapung untuk kembali, skrin utama dan aplikasi terbaru melalui laluan ini. Lihat [AccessibilityService](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService) dan [mencipta perkhidmatan aksesibiliti](https://developer.android.com/guide/topics/ui/accessibility/service).

| Jenis tindakan | Antara muka rasmi | Padanan biasa pada bola terapung |
|---|---|---|
| Navigasi peringkat sistem | performGlobalAction(), contohnya GLOBAL_ACTION_BACK, GLOBAL_ACTION_HOME, GLOBAL_ACTION_RECENTS | Kembali, skrin utama, aplikasi terbaru |
| Tindakan elemen dalam aplikasi | AccessibilityNodeInfo.performAction() | Klik, tatal dan tindakan terarah lain |
| Penghantaran gerak isyarat | dispatchGesture() selepas dikonfigurasikan | Gerak isyarat luncur, tekan lama dan interaksi tersuai lain |

Panduan Views rasmi memisahkan dua jenis tindakan: untuk mengklik atau menatal sesuatu elemen, perkhidmatan perlu mendapat sumber acara dan maklumat nod; untuk tindakan yang memberi kesan kepada keseluruhan sistem, ia memanggil performGlobalAction(). Membaca kandungan tetingkap pula memerlukan konfigurasi canRetrieveWindowContent; menghidupkan aksesibiliti tidak automatik membolehkan pembacaan skrin. Lihat [mencipta perkhidmatan aksesibiliti sendiri](https://developer.android.com/guide/topics/ui/accessibility/views/service).

Perkhidmatan aksesibiliti dihidupkan oleh pengguna dalam tetapan dan berhenti apabila dimatikan. Ia tidak mengurus perkara yang sama dengan kebenaran tetingkap terapung: satu menentukan sama ada perkhidmatan dibenarkan bertindak bagi pihak pengguna, satu lagi menentukan sama ada tetingkap boleh bertindih dengan aplikasi lain. Apabila memilih aplikasi alternatif Assistive Touch, senarai tindakan dan kegunaan yang sepadan, serta kebolehan mematikannya pada bila-bila masa, lebih penting berbanding warna bola.

## Mengapa kedua-dua kebenaran tidak boleh menggantikan satu sama lain
{: #permission-boundary}

Kebenaran tetingkap terapung mengawal tempat sesuatu dilukis, manakala kebenaran aksesibiliti mengawal tindakan apa yang boleh dilaksanakan; takrifannya berbeza sejak awal. SYSTEM_ALERT_WINDOW membolehkan aplikasi mencipta tetingkap bertindih dan dokumentasi rasmi meletakkannya bersama TYPE_APPLICATION_OVERLAY. AccessibilityService pula perlu dihidupkan oleh pengguna dalam tetapan dan bertanggungjawab terhadap panggilan balik acara serta tindakan bagi pihak pengguna. Memberi kebenaran melukis tidak automatik memberi kebolehan kembali ke skrin utama; menghidupkan aksesibiliti juga tidak automatik memberikan "paparkan di atas aplikasi lain" yang diperlukan untuk overlay aplikasi biasa. Floating Assistant menyenaraikan kedua-duanya atas sebab itu.

| Status kebenaran | Apa yang boleh dilakukan | Apa yang masih kurang |
|---|---|---|
| Kebenaran melukis sahaja | Bola, jam atau bacaan boleh dilukis di atas aplikasi lain | Tidak dapat menjamin tindakan global kembali, skrin utama dan multitasking |
| Kebenaran aksesibiliti sahaja | Perkhidmatan boleh mengisytiharkan dan melaksanakan tindakan yang dibenarkan, serta menggunakan antara muka overlay aksesibiliti | Jika menggunakan overlay aplikasi biasa, kebenaran tetingkap yang sepadan masih diperlukan |
| Kedua-dua kebenaran diberi | Butang kelihatan dan lapisan tindakan boleh dipanggil | Masih perlu menyemak tujuan penggunaan, skop acara dan kenyataan privasi |

Apabila menilai sama ada sesuatu pembantu terapung bersifat berhemah, tujuan kebenaran lebih meyakinkan berbanding bilangannya: bola dan bacaan menjelaskan overlay, manakala kembali, skrin utama dan tangkapan skrin menjelaskan aksesibiliti. Jika ada tindakan yang tidak dapat diterangkan, atau aplikasi menjadikan pembacaan kandungan tetingkap sebagai keupayaan lalai, perkara itu wajar difikirkan semula.

## Sempadan sentuhan bola terapung: butang, seretan dan penghantaran sentuhan
{: #touch-boundary}

Bola terapung hanya menduduki kawasan kecil; cabarannya ialah mengelakkannya daripada "memakan" klik seluruh skrin. WindowManager menyediakan beberapa bendera tetingkap untuk mengawalnya: FLAG_NOT_FOCUSABLE menghalang tetingkap daripada mengambil fokus butang supaya acara butang terus ke tetingkap di belakangnya, FLAG_NOT_TOUCH_MODAL membenarkan acara penunjuk di luar tetingkap jatuh ke lapisan bawah, dan FLAG_NOT_TOUCHABLE membuat tetingkap itu sendiri tidak menerima sentuhan langsung. Bola yang boleh diklik dan lapisan bacaan telus menggunakan kombinasi berbeza; konfigurasi yang salah boleh menyekat game atau papan kekunci. Lihat [bendera WindowManager.LayoutParams](https://developer.android.com/reference/android/view/WindowManager.LayoutParams).

Bola yang boleh diklik mengendalikan sentuhan dalam kawasannya dan mengemas kini koordinat tetingkap apabila diseret; lapisan bacaan telus lebih sesuai menyerahkan sentuhan. Namun sejak Android 12, sentuhan yang melalui tetingkap FLAG_NOT_TOUCHABLE masih perlu memenuhi syarat yang disenaraikan secara rasmi: UID yang sama, tetingkap dipercayai, tetingkap tidak kelihatan atau cukup telus, dan sebagainya. TYPE_APPLICATION_OVERLAY tidak termasuk dalam tetingkap dipercayai, dan dokumentasi memberikan kelegapan maksimum 0.8. Lapisan yang kelihatan telus tetapi sebenarnya menutup kawasan besar tidak menjamin "tidak menerima sentuhan, sentuhan pasti diteruskan".

Gerak isyarat bola terapung tepi dan butang terapung yang tidak menyekat game ialah dua perkara yang perlu diuji berasingan. Sisi mana bola melekat dan bagaimana tekan lama atau tekan dua kali dicetuskan ditentukan oleh aplikasi; sama ada ia menyekat game pula ditentukan oleh bendera tetingkap dan dasar keselamatan sistem. Semasa menguji, tekan kawasan di luar bola untuk melihat sama ada game menerima klik, kemudian cuba tekan lama, tekan dua kali dan seret ke tepi; semuanya berfungsi baru bola terapung untuk satu tangan terasa selesa.

## Mengapa jam terapung dan pemantauan sistem berkongsi lapisan yang sama
{: #clock-and-monitor}

Jam terapung, kira detik dan pemantauan CPU/RAM/bateri dalam Floating Assistant semuanya tergantung pada lapisan overlay, tetapi sumber datanya berbeza: masa datang daripada masa sistem, bacaan pemantauan daripada bateri, keadaan terma dan memori. Kebenaran tetingkap terapung hanya membolehkan angka itu kekal di atas game atau aplikasi skrin penuh; ia tidak menghasilkan bacaan. Kebenaran aksesibiliti juga tidak mengukur suhu. Apabila angka pemantauan kelihatan tidak tepat, perkara yang diperiksa ialah sumber dan unit, bukan kedudukan bola. Rantaian bacaan CPU ada pada [panduan prinsip pemantauan CPU](/ms/posts/cpu-monitoring-principles/).

| Modul | Lapisan paparan | Tindakan atau sumber data |
|---|---|---|
| Bola Assistive Touch | Tetingkap overlay | Tindakan global aksesibiliti, pintasan yang ditentukan aplikasi |
| Jam terapung dan kira detik | Tetingkap overlay | Masa sistem dan keadaan pemasa |
| Pemantauan terapung | Tetingkap overlay | Bacaan suhu CPU, penggunaan, RAM dan bateri |
| Boost satu ketik | Butang pada tetingkap overlay | Tindakan pembersihan memori yang dijalankan aplikasi |

Satu overlay yang memuatkan butang, jam dan pemantauan menjimatkan kerumitan bertukar aplikasi secara berulang, tetapi menduduki ruang skrin. Semasa sesi game panjang dan anda mahu melihat suhu, jam boleh dilipat; semasa menonton video skrin penuh, pemantauan boleh dimatikan. Modul boleh dibuang mengikut keperluan dengan syarat anda tahu sama ada yang dihidupkan ialah paparan, tindakan atau bacaan.

## Kebenaran dan privasi: apa yang perlu disemak sebelum pemasangan
{: #privacy-check}

Pembantu terapung perlu kekal di atas aplikasi lain untuk tempoh yang lama, jadi keterangan kebenaran wajar dibaca dengan teliti. Sama ada overlay hanya dipaparkan apabila perlu, tindakan dan acara apa yang diisytiharkan oleh perkhidmatan aksesibiliti, dan sama ada aplikasi menjelaskan bahawa ia tidak mengumpul data peribadi — ketiga-tiga perkara ini lebih penting daripada rupa antara muka. Dokumentasi AccessibilityService Android menyatakan perkhidmatan boleh meminta untuk melihat kandungan tetingkap aktif; "aksesibiliti" ialah antara muka dengan skop keupayaan yang luas, jadi kebenaran sebaiknya diberikan kepada aplikasi yang menerangkan tujuannya dengan jelas. Floating Assistant menyatakan secara terbuka bahawa aksesibiliti hanya digunakan untuk kawalan yang disenaraikan dan tidak mengumpul data peribadi; penerimaan akhir tetap bergantung pada senarai kebenaran dan kenyataan privasi semasa pemasangan.

Semakan boleh melihat empat perkara:

- **Padanan tujuan**: tindakan seperti kembali dan skrin utama memerlukan aksesibiliti, manakala bola dan bacaan memerlukan overlay; jika tujuan tidak sepadan, semak penerangan.
- **Skop acara**: lihat sama ada aplikasi mengisytiharkan pembacaan kandungan tetingkap dan sama ada penerangannya menjelaskan tujuan pembacaan itu.
- **Kemudahan suis**: overlay boleh dilipat apabila tidak digunakan dan aksesibiliti boleh dimatikan dalam tetapan sistem, lebih selamat berbanding sentiasa hidup secara lalai.
- **Senario pertindihan**: semasa memasukkan kata laluan, mengesahkan pembayaran atau menonton skrin penuh, mana-mana overlay boleh menghalang pandangan; melipatnya sementara lebih terus berbanding melaras kelegapan.

Nilai aplikasi alternatif Assistive Touch bukan pada perkataan "ringan", tetapi pada kejelasan sempadan kebenaran. Floating Assistant menyenaraikan secara berasingan tindakan, jam, pemantauan dan tujuan kebenaran; ikut senarai itu dan semak satu per satu.

## Bagaimana Floating Assistant menggabungkan kedua-dua lapisan
{: #floating-assistant-mapping}

Floating Assistant mengumpulkan Assistive Touch, jam terapung dan pemantauan terapung ke dalam satu overlay yang boleh dialihkan. Bola boleh memuatkan kembali, skrin utama, aplikasi terbaru, kelantangan, kunci skrin, tangkapan skrin, lampu suluh dan pelancaran aplikasi pintas; modul jam dan pemantauan memaparkan masa, suhu CPU, penggunaan, RAM dan bateri pada lapisan yang sama. Mengikut lapisan yang dijelaskan sebelum ini, ini bermakna banyak paparan kecil tergantung pada satu titik paparan, sementara tindakan masih melalui aksesibiliti dan bacaan masih melalui antara muka sistem masing-masing. Semasa pemasangan, berikan "paparkan di atas aplikasi lain" dan aksesibiliti dahulu, kemudian laras menu dan rupa.

| Tindakan pengguna | Apa yang berlaku pada lapisan paparan | Apa yang berlaku pada lapisan tindakan atau data |
|---|---|---|
| Menekan butang kembali | Kawasan butang pada bola menerima sentuhan | Perkhidmatan aksesibiliti mencetuskan tindakan kembali |
| Menyeret bola ke tepi | Koordinat tetingkap overlay dikemas kini | Tiada navigasi sistem terlibat |
| Membuka jam terapung | Tetingkap overlay menambah paparan masa | Masa sistem dibaca dan pemasa dijalankan |
| Melihat bacaan CPU | Tetingkap overlay menambah paparan pemantauan | Suhu, penggunaan dan memori dibaca |
| Menekan boost satu ketik | Butang pada tetingkap overlay menerima sentuhan | Aplikasi menjalankan tindakan pembersihan |

Beberapa minit untuk tetapan asas berbaloi: tentukan sisi mana bola melekat dan butang apa yang masuk ke menu, kemudian putuskan sama ada jam dan pemantauan perlu ditindih. Susunan konfigurasi tidak perlu diulang di sini kerana halaman tetapan dalam aplikasi sudah menunjukkan laluan itu dengan jelas.

## Soalan Lazim
{: #faq}

### Adakah kebenaran tetingkap terapung membolehkan aplikasi membaca kandungan aplikasi lain?

Tidak. Kebenaran tetingkap terapung hanya bertanggungjawab mencipta tetingkap bertindih dan dokumentasi rasmi meletakkannya bersama TYPE_APPLICATION_OVERLAY. Membaca kandungan tetingkap ialah keupayaan yang boleh dikonfigurasikan oleh perkhidmatan aksesibiliti, dan perkhidmatan itu masih perlu dihidupkan oleh pengguna dalam tetapan sistem. Penilaian aplikasi melihat dua tempat: sama ada ia mengisytiharkan pembacaan kandungan tetingkap, dan sama ada kenyataan privasi sepadan dengan tujuan butang. Lihat [TYPE_APPLICATION_OVERLAY](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY) dan [AccessibilityService](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService).

### Mengapa bola terapung boleh kembali ke skrin utama tanpa menekan butang fizikal?

Kerana perkhidmatan aksesibiliti boleh memanggil performGlobalAction() untuk melaksanakan tindakan peringkat sistem. Dokumentasi rasmi menyenaraikan GLOBAL_ACTION_BACK, GLOBAL_ACTION_HOME dan GLOBAL_ACTION_RECENTS yang sepadan dengan kembali, skrin utama dan aplikasi terbaru. Bola terapung hanya menyediakan titik pencetus; yang melaksanakan tindakan ialah sistem. Lihat [mencipta perkhidmatan aksesibiliti](https://developer.android.com/guide/topics/ui/accessibility/service).

### Adakah Assistive Touch memerlukan root?

Tidak, laluan melalui antara muka awam tidak memerlukan root. AccessibilityService dihidupkan oleh pengguna dalam tetapan dan bertindak bagi pihak pengguna dalam skop kebenaran; tetingkap overlay aplikasi biasa pula mempunyai kebenaran dan jenis tetingkap tersendiri. Root hanya disebut apabila seseorang mahu memintas antara muka awam, bukan prasyarat Assistive Touch. Lihat [AccessibilityService](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService).

### Mengapa bola terapung boleh menyekat klik game?

Kebanyakannya kerana tetingkap overlay menerima acara penunjuk di luar kawasannya, atau lapisan telus tidak mempunyai bendera sentuhan yang betul. FLAG_NOT_TOUCH_MODAL menyerahkan acara penunjuk di luar tetingkap kepada lapisan bawah, dan FLAG_NOT_FOCUSABLE turut mengaktifkan tingkah laku ini; FLAG_NOT_TOUCHABLE membuat tetingkap itu sendiri tidak menerima sentuhan. Sejak Android 12, syarat rasmi tambahan perlu dipenuhi dan TYPE_APPLICATION_OVERLAY bukan tetingkap dipercayai. Lihat [WindowManager.LayoutParams](https://developer.android.com/reference/android/view/WindowManager.LayoutParams).

### Mengapa sistem memindahkan atau menyembunyikan bola terapung?

Kerana sistem mengekalkan kuasa mengurus tetingkap overlay. Dokumentasi rasmi TYPE_APPLICATION_OVERLAY menyatakan sistem boleh mengubah kedudukan, saiz atau kebolehlihatan tetingkap sedemikian pada bila-bila masa bagi mengurangkan kekacauan visual dan mengurus sumber. Pelarasan yang kelihatan apabila aplikasi skrin penuh, papan kekunci atau antara muka sistem berubah tidak semestinya bermaksud aplikasi terlupa tetapan; seret bola kembali ke lokasi yang dikehendaki, kemudian sahkan kebenaran masih hidup.

### Apakah perbezaan antara pembantu terapung dan Assistive Touch?

Assistive Touch ialah konsep interaksi, manakala pembantu terapung ialah satu kelas pelaksanaannya pada Android. Yang pertama menekankan penggantian butang fizikal dengan butang pada skrin bagi melengkapkan kembali, skrin utama, kelantangan atau pintasan; yang kedua biasanya meletakkan bola terapung, jam terapung dan pemantauan dalam satu overlay. Hubungan antara konsep dan pelaksanaan ada pada [entri Assistive Touch](/ms/glossary/what-is-assistive-touch/) dan [entri tetingkap terapung](/ms/glossary/what-is-a-floating-window/).

### Untuk apa kebenaran aksesibiliti Floating Assistant digunakan?

Penerangan ciri menyenaraikan kunci skrin, kembali ke skrin utama, membuka aplikasi terbaru, tindakan kembali, tangkapan skrin, serta menyalakan lampu suluh dengan keupayaan kamera tanpa mengambil gambar, di samping menyatakan bahawa data peribadi tidak dikumpul. Kesemua tindakan itu berada pada lapisan "bertindak bagi pihak pengguna". Sama ada kebenaran patut diterima masih bergantung pada penerangan perkhidmatan dan terma privasi yang dipaparkan semasa pemasangan.

### Adakah jam terapung dan pemantauan terapung lebih banyak menggunakan bateri?

Lebih banyak paparan tetap bermakna lebih banyak kerja melukis; semakin kerap kemas kini, semakin jelas kosnya. Penggunaan tenaga sebenar bergantung pada kandungan yang dipaparkan dan rentak penyegaran. Cara berjimat ialah menghidupkan hanya modul yang sedang dilihat, menurunkan kekerapan kemas kini apabila tidak kelihatan, dan tidak menimbun satu skrin penuh metrik dalam overlay. Sumber dan sempadan bacaan pemantauan ada pada [panduan prinsip pemantauan CPU](/ms/posts/cpu-monitoring-principles/).

### Adakah bola terapung Android dan Assistive Touch Apple menggunakan pelaksanaan yang sama?

Tidak. Kedua-duanya menyelesaikan masalah interaksi yang hampir sama, tetapi berjalan pada sistem berbeza dengan nama kebenaran dan antara muka yang berbeza: di Android ia melibatkan tetingkap overlay dan perkhidmatan aksesibiliti, di iOS ciri Assistive Touch terbina dalam sistem. Konsep yang sama tidak bermaksud pelaksanaan yang sama, dan pilihan aplikasi mudah terlepas skop kebenaran. Perbandingan konsep ada pada [entri Assistive Touch](/ms/glossary/what-is-assistive-touch/).

### Bagaimana aplikasi alternatif Assistive Touch dinilai untuk kebenaran yang berlebihan?

Padanan tujuan satu per satu ialah pemeriksaan pertama: butang terapung memerlukan overlay, manakala kembali dan skrin utama peringkat global memerlukan aksesibiliti. Seterusnya, lihat sama ada perkhidmatan mengisytiharkan pembacaan kandungan tetingkap dan sama ada aplikasi menjelaskan tujuan pembacaan itu. Akhir sekali, sahkan sama ada overlay boleh dilipat pada bila-bila masa dan aksesibiliti boleh dimatikan dalam tetapan sistem. Senarai kebenaran yang semakin panjang menuntut lebih banyak soalan; label "tanpa root" dan "ringan" tidak menjelaskan sempadan.

## Glosari ringkas
{: #glossary}

| Terma | Definisi ringkas |
|---|---|
| Tetingkap terapung | Lapisan antara muka yang kekal di atas aplikasi semasa, juga dipanggil tetingkap overlay |
| TYPE_APPLICATION_OVERLAY | Jenis tetingkap overlay yang biasa digunakan aplikasi biasa, di atas tetingkap Activity tetapi di bawah bar status dan papan kekunci |
| SYSTEM_ALERT_WINDOW | Kebenaran "paparkan di atas aplikasi lain" untuk mencipta tetingkap overlay |
| AccessibilityService | Perkhidmatan aksesibiliti yang diikat oleh sistem selepas dihidupkan pengguna dan boleh bertindak bagi pihak pengguna dalam skop kebenaran |
| performGlobalAction() | Antara muka untuk melaksanakan tindakan peringkat sistem seperti kembali, skrin utama dan aplikasi terbaru |
| FLAG_NOT_TOUCH_MODAL | Bendera tetingkap yang membenarkan acara penunjuk di luar tetingkap diserahkan kepada tetingkap bawah |
| Overlay aksesibiliti | Tetingkap overlay yang digunakan perkhidmatan aksesibiliti untuk menyerlahkan fokus atau menyediakan interaksi pintas, bukan overlay aplikasi biasa |
| Bola terapung untuk satu tangan | Bentuk interaksi yang meletakkan tindakan kerap pada kawasan yang boleh dicapai ibu jari |

## Rujukan
{: #references}

Pautan di bawah ialah sumber rasmi bagi definisi kebenaran dan antara muka yang digunakan di atas. Paparan tetingkap, penghantaran sentuhan dan tindakan aksesibiliti mempunyai dokumentasi masing-masing; kedua-dua kebenaran tidak boleh dicampurkan.

- [Android WindowManager.LayoutParams: jenis tetingkap dan bendera tetingkap](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY)
- [Android Manifest.permission: SYSTEM_ALERT_WINDOW](https://developer.android.com/reference/android/Manifest.permission#SYSTEM_ALERT_WINDOW)
- [Kemas kini kebenaran Android 11: pintu masuk tetapan kebenaran overlay](https://developer.android.com/about/versions/11/privacy/permissions)
- [Android AccessibilityService: kitaran hayat, kandungan tetingkap dan overlay](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService)
- [Android: mencipta perkhidmatan aksesibiliti, performGlobalAction dan tindakan global](https://developer.android.com/guide/topics/ui/accessibility/service)
- [Android: mencipta perkhidmatan aksesibiliti sendiri, tindakan nod dan konfigurasi kandungan tetingkap](https://developer.android.com/guide/topics/ui/accessibility/views/service)

## Bacaan lanjut
{: #further-reading}

- [Entri tetingkap terapung](/ms/glossary/what-is-a-floating-window/)
- [Entri Assistive Touch](/ms/glossary/what-is-assistive-touch/)
