---
date: 2026-12-01 09:00:00 +0800
title: "Pemantauan CPU Android: Suhu, Frekuensi dan Teras"
description: "Panduan CPU Monitor: monitor suhu CPU Android dari zon terma, cpufreq, Thermal API dan sensor bateri, dengan unit serta batas suhu, frekuensi dan data teras."
layout: guide
image: /assets/images/covers/cpu-monitoring-principles.webp
app_icon: /assets/images/apps/cpu-monitor/icon.webp
tags: [CPU Monitor, CPU Temperature, Android]
lang: ms
last_modified_at: 2026-12-01
---

Pemantauan CPU menukarkan sampel sensor dan pembilang kernel kepada nombor yang boleh dijadikan tindakan: suhu datang daripada zon terma dan sensor bateri, frekuensi daripada dasar cpufreq, memori daripada ActivityManager Android, manakala amaran dan sejarah ialah semakan ambang serta rekod siri masa di atasnya. Monitor suhu CPU, monitor suhu telefon, monitor CPU multicore dan monitor sistem semuanya ialah pandangan terhadap satu timbunan pemerhatian read-only yang sama. Panduan ini mengikut dokumentasi rasmi untuk menjelaskan asal bacaan, maksudnya dan titik di mana ia berhenti menjadi boleh dipercayai, tanpa menggambarkan pemantauan sebagai helah penyejukan satu ketik.

## Table of Contents

- [Apakah pemantauan CPU itu](#what-cpu-monitoring-is)
- [Bagaimana bacaan suhu CPU bergerak](#temperature-reading-path)
- [Sumber suhu: zon terma, kulit dan bateri](#temperature-sources)
- [Mengapa game, navigasi atau pengecasan menambah haba](#why-a-phone-heats-up)
- [Frekuensi dan multicore: mengapa purata menyembunyikan cerita](#frequency-and-multicore)
- [Beban, memori dan bateri: konteks selain suhu](#load-memory-and-battery)
- [Pengehadan dan ruang haba](#throttling-and-headroom)
- [Amaran dan sejarah: daripada bacaan kepada tindakan](#alerts-and-history)
- [Tetingkap terapung dan widget: data kekal di skrin](#overlay-and-widgets)
- [Mengapa dua telefon menunjukkan bacaan berbeza](#why-readings-differ)
- [Cara menilai aplikasi monitor CPU](#judging-a-cpu-monitor)
- [Apa yang ditunjukkan oleh CPU Monitor](#what-cpu-monitor-shows)
- [Soalan Lazim](#faq)
- [Glosari](#glossary)
- [Rujukan](#references)
- [Bacaan lanjut](#further-reading)

## Apakah pemantauan CPU itu: definisi, batas dan kekeliruan biasa
{: #what-cpu-monitoring-is}

Pemantauan CPU ialah pemerhatian read-only: ia membaca suhu, frekuensi, penggunaan, memori dan keadaan bateri pemproses, kemudian membentangkannya sebagai nombor, graf, tetingkap terapung atau widget. Ia tidak mengubah tetapan sistem, menurunkan clock CPU atau menutup aplikasi latar belakang. Penyejukan datang daripada mengurangkan beban, mencabut pengecas, berpindah dari persekitaran panas atau membiarkan dasar terma sistem sendiri berfungsi. Bezakan "melihat suhu" daripada "menyejukkan peranti" sebelum menilai apa yang boleh ditawarkan oleh sesuatu alat.

Frasa yang biasa dicari — monitor suhu CPU, cpu monitor android, monitor suhu telefon dan monitor sistem — menunjuk kepada kebolehan yang sama dari sudut berbeza. Pengguna yang fokus pada haba mencari suhu CPU dan bateri; pengguna yang mengejar lengahan mencari frekuensi dan beban setiap teras; pengguna yang mahu RAM dan bateri bersebelahan dengan pemproses mencari monitor sistem. CPU Monitor meletakkan bacaan yang bertaburan ini pada satu skrin supaya lonjakan haba kelihatan sebelum menjadi masalah.

| Konsep | Apa yang dibaca | Apa yang tidak dilakukannya |
|---|---|---|
| Pemantauan suhu CPU | Suhu yang dilaporkan oleh pemproses atau zon terma | Menyejukkan cip secara langsung |
| Pemantauan frekuensi CPU | Kelajuan clock semasa atau frekuensi dasar | Menggantikan keputusan frekuensi penjadual sistem |
| Pemantauan CPU multicore | Frekuensi dan penggunaan setiap teras atau setiap kelompok | Menyembunyikan teras yang tepu di dalam satu purata |
| Pemantauan sistem | CPU, RAM, bateri, storan dan keadaan berkaitan | Berjanji bahawa "pembersihan" menjadikan telefon lebih laju |
| Amaran terlalu panas | Amaran apabila bacaan yang dipilih melepasi ambang ditetapkan | Mengubah dasar pengecasan atau beban dengan sendirinya |

Aplikasi yang jujur menyatakan objek, unit dan sumber setiap nombor. Menukarkan "terukur 45°C" kepada "telah sejuk ke 45°C" menjadikan pemerhatian sebagai hasil yang tidak pernah dihasilkan oleh aplikasi itu.

## Bagaimana bacaan suhu CPU bergerak melalui Android
{: #temperature-reading-path}

Pada Android, bacaan suhu biasanya mengikut rantaian tetap: pensampelan sensor → subsistem terma kernel → nod sysfs atau perkhidmatan sistem → API awam Android → antara muka aplikasi. Semakin tinggi kedudukan dalam rantaian, semakin mudah aplikasi biasa membacanya; semakin ke bawah, semakin besar kemungkinan ia memerlukan root atau tandatangan sistem. API awam ialah pilihan lalai bagi aplikasi yang diterbitkan, manakala bacaan terus daripada `/sys/class/thermal/` bukan pilihan yang boleh diharapkan oleh pengguna biasa.

| Lapisan | Lokasi lazim | Bolehkah aplikasi biasa membacanya terus? |
|---|---|---|
| Sensor perkakasan | Termistor pada SoC, bateri atau papan | Tidak; pemacu kernel membacanya dahulu |
| Zon terma kernel | `/sys/class/thermal/thermal_zone*` | Biasanya tidak; akses dihadkan |
| Perkhidmatan sistem Android | `PowerManager`, `BatteryManager` | Ya, melalui API rasmi |
| Lapisan aplikasi | Nombor, graf, tetingkap terapung, widget, amaran terlalu panas | Ya; lapisan ini menentukan cara data dipaparkan |

Dokumentasi kernel Linux menggambarkan zon terma sebagai peranti dengan atribut `type` dan `temp`, di mana `temp` berada dalam milidarjah Celsius: 1000 bermaksud 1°C. Nilai mentah seperti `42000` belum ditukarkan; selepas penukaran menjadi 42°C. Lihat [dokumentasi Linux Generic Thermal Sysfs](https://docs.kernel.org/driver-api/thermal/sysfs-api.html).

## Sumber suhu: zon terma, suhu kulit dan suhu bateri
{: #temperature-sources}

Kekeliruan paling biasa dalam pemantauan suhu CPU ialah menyebut setiap suhu sebagai "suhu CPU". Telefon mendedahkan sekurang-kurangnya tiga bacaan yang berkait tetapi berbeza: zon terma pemproses berhampiran SoC, suhu kulit berhampiran permukaan dan suhu bateri. Semasa bermain game, zon terma CPU mungkin naik lebih awal; semasa mengecas dan menggunakan telefon, bateri mungkin lebih awal menghampiri had; cangkerang yang terasa panas pula lebih dekat dengan suhu kulit.

Thermal API Android menghubungkan `headroom terma` — iaitu ruang yang masih ada sebelum pengehadan haba serius — dan suhu kulit dengan sensor yang berubah perlahan, serta memberi amaran bahawa panggilan terlalu kerap boleh mengembalikan `NaN` dan mengesyorkan tidak lebih daripada satu panggilan setiap 10 saat. Haba ialah pembolehubah yang bergerak perlahan, jadi pensampelan agresif tidak menambah maklumat berguna dan malah boleh mengembalikan nilai tidak sah. Lihat [Android Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=en) dan [rujukan NDK Thermal](https://developer.android.com/ndk/reference/group/thermal).

Suhu bateri melalui saluran awam yang berbeza. `BatteryManager.EXTRA_TEMPERATURE` ialah integer tambahan dalam siaran `ACTION_BATTERY_CHANGED` dan didokumentasikan sebagai suhu bateri semasa. Health HAL AOSP membaca `/sys/class/power_supply/*/temp`, dan ABI sysfs power_supply kernel Linux mentakrifkan nilai itu dalam persepuluh darjah Celsius; oleh itu aplikasi membahagikannya dengan 10 sebelum dipaparkan. Nilai `420` biasanya bermaksud 42.0°C. Lihat [Android BatteryManager](https://developer.android.com/reference/android/os/BatteryManager), [AOSP Health 2.1 HAL](https://source.android.com/docs/core/perf/health/implementation-2-1?hl=en) dan [Linux power_supply sysfs ABI](https://docs.kernel.org/ABI/testing/sysfs-class-power).

Alat yang teliti tidak membentangkan suhu bateri sebagai suhu CPU atau suhu kulit sebagai suhu dalaman cip. Ia melabelkan sumber setiap bacaan — CPU atau zon terma, bateri, kulit atau sensor lain — supaya graf mempunyai sesuatu yang bermakna untuk dijelaskan.

Tiada "suhu CPU normal" universal yang terpakai pada setiap telefon. Nombor yang sama membawa maksud berbeza di zon terma, bateri dan sensor kulit, dan vendor berbeza dalam reka bentuk pelesapan haba serta dasar terma. Panduan keselamatan Pixel Google menyenaraikan 0–35°C sebagai julat persekitaran operasi terbaik dan memberi amaran bahawa pendedahan melebihi 45°C boleh merosakkan peranti; itu suhu persekitaran, bukan suhu dalaman SoC. Sumber, trend dan gejala yang menyertainya lebih penting daripada nombor rentas peranti. Lihat [panduan keselamatan dan peraturan Google Pixel](https://support.google.com/pixelphone/answer/12164747?hl=en-ZA).

## Mengapa game, navigasi atau pengecasan menambah haba
{: #why-a-phone-heats-up}

Haba biasanya datang daripada beberapa sumber serentak, bukan daripada satu "aplikasi jahat". Halaman bantuan Google menyenaraikan panggilan video, rakaman kamera, pemutaran media, navigasi panjang, perkongsian hotspot, pemindahan data besar dan aplikasi berat semasa mengecas sebagai senario biasa yang memanaskan telefon; cahaya matahari terus, kereta panas dan pengudaraan lemah membuat pelesapan haba lebih teruk. Lihat [halaman bantuan Google tentang haba berlebihan](https://support.google.com/googleplay/answer/3333708?hl=en).

Beban CPU dan GPU menukarkan kuasa elektrik kepada haba, bateri memanas semasa mengecas dan menyahcas, dan skrin cerah atau radio aktif menambah lagi. Itulah sebabnya "bermain game semasa mengecas" dan "navigasi luar dengan pengecasan wayarles" cenderung lebih panas daripada mana-mana satu tugas. Pemantauan boleh merakam pembinaan haba itu, tetapi penyejukan masih bermakna menghentikan beban berat, mencabut palam, berpindah ke tempat sejuk dan berteduh, menurunkan kecerahan serta menunggu sebelum menyambung semula.

Lengkung suhu CPU sahaja boleh terlepas punca. Jika bacaan bateri naik lebih dulu, pengecasan patut diperiksa lebih dekat; jika frekuensi naik kemudian turun, pengehadan haba berkemungkinan telah campur tangan; jika suhu kulit naik lebih dulu, cahaya matahari dan cara memegang telefon mungkin menjadi faktor utama. Baca senario, sumber dan nombor bersama-sama sebelum memutuskan apa yang perlu diubah.

## Frekuensi dan multicore: mengapa purata menyembunyikan cerita
{: #frequency-and-multicore}

Pemantauan frekuensi CPU menunjukkan seberapa laju pemproses berjalan; pemantauan suhu CPU menunjukkan seberapa panasnya. Kedua-duanya sering bergerak bersama tetapi tidak boleh menggantikan satu sama lain: clock tinggi meningkatkan kuasa dan haba, kemudian haba mendorong sistem memotong clock, menghasilkan corak biasa "masih panas, frekuensi lebih rendah". Kombinasi itu biasanya bermaksud dasar haba telah campur tangan.

Subsistem cpufreq Linux mentakrifkan `scaling_cur_freq` sebagai frekuensi semasa untuk satu dasar dalam kHz, tetapi dokumentasi kernel menyatakan ia sering menjadi P-state terakhir yang diminta oleh pemacu penskalaan, bukan frekuensi tepat yang sedang dijalankan oleh perkakasan pada detik itu. Bacaan frekuensi juga ada batas; ia bukan kebenaran peringkat osiloskop. Lihat [dokumentasi Linux CPUFreq](https://docs.kernel.org/admin-guide/pm/cpufreq.html).

Pemantauan multicore ialah tempat ini menjadi penting. Telefon moden sering menggunakan teras besar dan kecil atau dasar clock berasaskan kelompok, jadi satu dasar boleh merangkumi beberapa teras. Satu purata menyembunyikan teras yang tepu di sebelah teras yang menganggur. Frekuensi setiap teras atau setiap kelompok menunjukkan sama ada sistem memindahkan kerja ke teras frekuensi tinggi atau mengalihkannya ke teras kecekapan. Apabila anda memantau suhu dan frekuensi CPU pada Android, lengkung suhu menjelaskan mengapa haba terbina dan lengkung frekuensi menjelaskan mengapa prestasi berubah; bacalah kedua-duanya sebelah-menyebelah.

## Beban, memori dan bateri: konteks selain suhu
{: #load-memory-and-battery}

Lengkung suhu sahaja mudah disalah tafsir. Lengahan semasa bermain game boleh datang daripada pengehadan haba, tekanan memori atau bateri lemah, dan monitor CPU Android yang juga menunjukkan RAM serta keadaan bateri memudahkan puncanya dikesan. `ActivityManager.MemoryInfo` mentakrifkan `totalMem`, `availMem`, `threshold` dan `lowMemory`; `availMem` ialah memori yang tersedia kepada sistem, `threshold` ialah titik di mana sistem mula menganggap memori rendah, dan `lowMemory` ialah penanda memori rendah. Lihat [ActivityManager.MemoryInfo](https://developer.android.com/reference/android/app/ActivityManager.MemoryInfo) dan [Urus memori aplikasi](https://developer.android.com/topic/performance/memory/manage-app-memory).

Butir-butir ini menjelaskan kesilapan biasa: memori tersedia yang rendah tidak bermaksud telefon akan lengah serta-merta, dan memori percuma yang banyak tidak menjamin prestasi. Android menggunakan semula memori cache dan memori yang boleh dituntut semula, jadi isyarat yang berguna ialah sama ada memori tersedia kekal di bawah ambang atau berulang kali mencetuskan keadaan memori rendah. Meletakkan memori, bateri, suhu CPU dan frekuensi pada satu garis masa membantu memisahkan "panas" daripada "lengah".

## Pengehadan dan headroom terma: daripada haba kepada prestasi
{: #throttling-and-headroom}

Apabila zon terma menghampiri ambang yang ditetapkan vendor, sistem menggunakan pengurusan terma untuk mengehadkan prestasi. Itulah yang dimaksudkan dengan throttling atau pengehadan haba. Thermal API Android menggambarkan `getThermalHeadroom` sebagai jarak daripada pengehadan serius: 0.0 bermaksud tiada pengehadan dan 1.0 sepadan dengan `THERMAL_STATUS_SEVERE`. Ia juga mentakrifkan turutan daripada `NONE`, `LIGHT` dan `MODERATE` hingga `SEVERE`, `CRITICAL`, `EMERGENCY` dan `SHUTDOWN`, serta menyatakan peranti berbeza menghilangkan haba secara berbeza, jadi suhu yang sama tidak bermaksud headroom yang sama.

`headroom terma` menjawab "berapa banyak ruang masih ada", manakala suhu menjawab "seberapa panas sekarang". Untuk sesi game panjang, navigasi luar atau perkongsian hotspot mudah alih, headroom boleh lebih berguna daripada satu titik suhu. Google mengesyorkan mendengar dengan `addThermalStatusListener` dan mengekalkan polling kerap pada tahap munasabah. Bagi amaran terlalu panas, ini bermakna pencetus yang jelas, pensampelan yang berhemah dan amaran yang boleh ditindaklanjuti oleh pengguna.

## Amaran dan sejarah: menukar bacaan kepada tindakan
{: #alerts-and-history}

Amaran terlalu panas lebih daripada "paparkan tetingkap timbul apabila nombor melebihi ambang". Pelaksanaan yang boleh dipercayai memutuskan sensor mana yang dikaitkan dengan ambang, cara mengelakkan amaran berulang apabila bacaan berubah-ubah dan apa yang perlu dilakukan pengguna selepas diberi amaran. Ambang suhu bateri harus dicetuskan oleh data bateri, bukan zon terma CPU; apabila bacaan berada berhampiran had, histeresis atau semakan tempoh menghalang amaran daripada berkelip-kelip.

Sejarah menukarkan detik kepada proses. Satu bacaan 42°C mungkin hanya bermaksud game baru bermula, manakala kenaikan mantap selama 20 minit adalah alasan yang lebih kuat untuk memeriksa beban, pengecasan dan suhu persekitaran. Sejarah suhu dan frekuensi CPU Monitor menyimpan siri masa ini supaya pengguna dapat melihat apa yang mencetuskan lonjakan. Merakam setiap saat tidak perlu dan boleh menambah penggunaan kuasa sambil mencemarkan data dengan overhed pemantauan.

## Tetingkap terapung dan widget: memastikan data kekal di skrin
{: #overlay-and-widgets}

Tetingkap terapung monitor CPU menyelesaikan masalah tidak mahu keluar dari game atau aplikasi navigasi untuk menyemak suhu. Di Android, overlay lazimnya menggunakan kebenaran `SYSTEM_ALERT_WINDOW` dan jenis tetingkap `TYPE_APPLICATION_OVERLAY`; itu ialah kebenaran "paparkan di atas aplikasi lain" yang kelihatan kepada pengguna, bukan kebenaran yang diperlukan untuk membaca suhu. Widget menggunakan `AppWidgetProvider` dan `RemoteViews` untuk mengemas kini paparan ringkas di skrin utama. Kedua-duanya tidak menampal seluruh halaman ke skrin: kedua-duanya menunjukkan beberapa nombor utama dengan ketumpatan maklumat rendah. Lihat [Android TYPE_APPLICATION_OVERLAY](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY).

Paparan yang sentiasa ada ini masih tertakluk kepada dasar kuasa sistem. Kategori siap sedia aplikasi Android menyekat kerja latar belakang dan penggera mengikut corak penggunaan, dan alat pemantauan harus menghormati had tersebut dan bukannya mengekalkan wakelock untuk mengekalkan kadar muat semula tertinggi. Lihat [kategori siap sedia aplikasi Android](https://developer.android.com/topic/performance/appstandby).

Kesederhanaan penting. Kemas kini lebih kerap bermakna lebih banyak bangun dan lebih banyak kerja melukis, dan pemantauan boleh menjadi sumber haba tambahan. Widget CPU, RAM dan bateri yang direka baik menunjukkan hanya butir yang benar-benar diperlukan, menyegarkan semasa kelihatan dan perlahan apabila tersembunyi. [Halaman aplikasi CPU Monitor](/ms/apps/cpu-monitor/) menunjukkan cara bacaan langsung, tetingkap terapung dan widget disusun sekitar satu set data yang sama, bukan memenuhi skrin dengan metrik.

## Mengapa dua telefon menunjukkan bacaan berbeza
{: #why-readings-differ}

Aplikasi yang sama, bilik yang sama dan game yang sama boleh menghasilkan nombor monitor suhu CPU yang berbeza pada dua telefon. Perbezaan biasanya datang daripada reka bentuk perkakasan dan sistem: kedudukan sensor, penamaan zon terma, penentukuran vendor dan sama ada bacaan permukaan atau bacaan cip yang dipaparkan. Sesetengah peranti hanya mendedahkan beberapa zon terma; yang lain menerbitkan berbilang zon dan keadaan peranti penyejuk yang lebih halus. Aplikasi hanya boleh menunjukkan apa yang sistem sanggup berikan.

Sumber ralat kedua ialah unit dan makna. Nilai `temp` kernel lazimnya dalam milidarjah Celsius, nilai bateri biasanya dalam persepuluh darjah dan `scaling_cur_freq` dalam kHz serta mungkin merupakan nilai yang diminta. Tanpa label unit dan sumber, 420, 42.0 dan 42000 mudah dikelirukan. Sumber ketiga ialah rentak pensampelan: terlalu lambat terlepas lonjakan pendek, terlalu cepat membazirkan kuasa dan boleh mengembalikan nilai tidak sah. Batas ini lebih penting daripada tempat perpuluhan kedua.

Apabila dua aplikasi tidak sependapat, semak tiga perkara secara berurutan: sama ada mereka membaca objek yang sama — zon terma CPU, bateri, kulit atau headroom terma — sama ada unitnya sama, dan sama ada pensampelan berada pada kadar yang serupa. Jika mana-mana berbeza, nombor itu tidak boleh dibandingkan terus. Jika ketiga-tiga sepadan, perbezaan yang tinggal mungkin datang daripada kedudukan sensor atau penentukuran vendor.

## Cara menilai aplikasi monitor CPU
{: #judging-a-cpu-monitor}

Untuk menilai sama ada CPU Monitor atau alat monitor CPU Android lain boleh dipercayai, semak empat perkara: label sumber yang jelas, unit yang betul, sempadan read-only yang dinyatakan dan kemas kini yang berhemah. Alat yang boleh dipercayai memberitahu sama ada suhu datang daripada zon terma atau bateri, unit apa yang digunakan oleh frekuensi, dan bacaan mana yang dikenakan ambang amaran. Ia tidak menjanjikan penyejukan satu ketik dan tidak mengambil kredit untuk pengehadan yang didorong oleh sistem.

- **Label sumber.** Antara muka atau dokumentasi membezakan CPU atau zon terma, bateri dan suhu kulit.
- **Unit betul.** Suhu dipaparkan dalam Celsius, frekuensi dalam MHz atau GHz, dan penukarannya konsisten.
- **Sempadan read-only.** Aplikasi menyatakan bahawa ia tidak mengubah parameter sistem atau mendakwa menutup proses menyejukkan telefon.
- **Paparan multicore.** Teras atau kelompok dipaparkan berasingan dan bukannya dilipat menjadi satu purata.
- **Sejarah dan amaran.** Trend boleh ditinjau semula, amaran tidak berkelip dan pencetusnya boleh dijelaskan.
- **Kemas kini ringan.** Tetingkap terapung dan widget menyegarkan semasa kelihatan tanpa menjadi sumber haba tambahan.

Dinilai dengan cara ini, pemantauan sistem lebih berguna daripada satu nombor suhu: suhu, frekuensi, memori dan bateri pada satu garis masa memberi asas kepada keputusan.

## Apa yang ditunjukkan oleh CPU Monitor
{: #what-cpu-monitor-shows}

CPU Monitor menukarkan rantaian itu kepada beberapa paparan harian: suhu dan frekuensi CPU masa nyata, keadaan RAM dan bateri, penggunaan multicore, tetingkap terapung bar status dan desktop, widget CPU/RAM/bateri, amaran terlalu panas, serta sejarah suhu dan frekuensi. Ia membaca, menukar, memaparkan dan memberi amaran; ia tidak mengubah penjadualan dan tidak mendakwa boleh menyejukkan cip.

| Lapisan asas | Apa yang ditunjukkan CPU Monitor | Apa yang diperoleh pengguna |
|---|---|---|
| Sensor terma dan bateri | Suhu CPU dan bateri masa nyata | Memisahkan sumber haba |
| Dasar cpufreq | Frekuensi masa nyata dan senarai setiap teras | Melihat pengehadan dan perbezaan teras |
| Maklumat memori ActivityManager | Keadaan RAM | Menilai sama ada lengahan disertai memori rendah |
| Ambang dan siri masa | Amaran terlalu panas dan lengkung sejarah | Bertindak lebih awal dan meninjau semula pencetus |
| Tetingkap terapung dan widget | Bar status, desktop dan skrin utama | Tiada penukaran aplikasi semasa game atau navigasi |

Pemantauan asas adalah read-only dan percuma; set alat Powerful System Monitor yang lebih mendalam adalah sebahagian daripada Pro. Orang yang banyak menghabiskan masa di luar, bermain sesi panjang atau menggunakan telefon semasa mengecas lebih memerlukan isyarat awal untuk berhenti seketika daripada sekadar nombor yang cantik. Lihat [halaman aplikasi CPU Monitor](/ms/apps/cpu-monitor/) dan [entri glosari Monitor Suhu CPU](/ms/glossary/what-is-a-cpu-temperature-monitor/).

## FAQ
{: #faq}

### Adakah pemantauan CPU mengubah frekuensi pemproses?

Tidak. Pemantauan CPU membaca data suhu, frekuensi, memori dan bateri yang disediakan sistem serta memaparkannya. Perubahan frekuensi datang daripada penjadualan cpufreq kernel Linux dan dasar pengurusan haba. Aplikasi pemantauan yang menjanjikan penyejukan satu ketik atau overclock automatik telah keluar dari sempadan read-only.

Dokumentasi Linux CPUFreq mentakrifkan `scaling_cur_freq` sebagai bacaan frekuensi di bawah satu dasar, dan Thermal API Android menyediakan status serta headroom terma; kedua-duanya bukan suis kawalan clock untuk aplikasi. Lihat [dokumentasi Linux CPUFreq](https://docs.kernel.org/admin-guide/pm/cpufreq.html) dan [Android Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=en).

### Berapakah suhu CPU yang normal?

Tiada suhu CPU normal yang terpakai merentas model telefon. Mulakan dengan sumber — zon terma CPU, bateri atau sensor kulit — kemudian lihat trend dan apa lagi yang berlaku. Panduan rasmi Google menggambarkan senario pemanasan dan tingkah laku perlindungan diri; ia tidak menetapkan satu garis suhu cip untuk setiap peranti Android.

Panduan keselamatan Pixel Google menyenaraikan 0–35°C sebagai julat persekitaran operasi terbaik dan memberi amaran tentang pendedahan melebihi 45°C; itu suhu persekitaran, bukan suhu dalaman SoC ([panduan keselamatan dan peraturan Google Pixel](https://support.google.com/pixelphone/answer/12164747?hl=en-ZA)). Rekodkan garis dasar peranti anda sendiri dalam penggunaan harian, game dan pengecasan, kemudian perhatikan kenaikan berterusan, kadar bingkai merosot atau pengecasan menjadi lebih perlahan.

### Mengapa telefon menjadi panas semasa bermain game, menonton video atau navigasi?

Tugas-tugas ini meningkatkan kuasa CPU/GPU, skrin dan radio serentak, dan pengecasan atau persekitaran panas menambah haba lagi. Halaman bantuan Google secara jelas menyenaraikan panggilan video, rakaman kamera, pemutaran media, navigasi panjang dan aplikasi berat semasa mengecas sebagai senario pemanasan biasa.

[Halaman bantuan Google tentang haba berlebihan](https://support.google.com/googleplay/answer/3333708?hl=en) juga mengesyorkan mengelakkan cahaya matahari terus dan kereta panas serta menurunkan kecerahan. Jika haba hanya muncul dengan satu aplikasi, semak aktiviti latar depan berterusan aplikasi itu; jika ia juga naik semasa mengecas, lihat sambungan kuasa dan kecerahan; jika lebih teruk di luar, elakkan cahaya matahari terus dahulu.

### Mengapa telefon menjadi panas semasa siap sedia?

Haba semasa siap sedia selalunya datang daripada pemindahan data latar belakang, sandaran atau pemulihan, perkongsian hotspot atau aplikasi abnormal yang membuat sumber sentiasa sibuk. Cahaya matahari, bilik panas atau pengecasan yang masih berterusan boleh menambahnya. Halaman bantuan Google menyenaraikan pemindahan data, sandaran dan perkongsian rangkaian antara aktiviti yang membuat telefon menjadi panas.

Semak dahulu sama ada telefon dipalamkan ke kuasa atau diletakkan di tempat panas, kemudian lihat penggunaan bateri dan aktiviti rangkaian, dan akhirnya sama ada frekuensi CPU kekal melebihi tahap menganggur ([halaman bantuan Google tentang haba berlebihan](https://support.google.com/googleplay/answer/3333708?hl=en)). Skrin malap tidak bermaksud peranti berada pada beban rendah.

### Adakah cangkerang telefon yang panas bermaksud CPU panas?

Tidak semestinya. Apa yang anda rasa ialah suhu permukaan, yang boleh datang daripada bateri, paparan, pengecasan wayarles atau udara sekeliling; zon terma CPU mengukur sumber haba yang berbeza. Menggabungkan suhu kulit, suhu bateri dan suhu zon terma menjadi satu nombor ialah punca biasa salah diagnosis.

Thermal API Android menghubungkan headroom terma dengan sensor yang berubah perlahan seperti suhu kulit, BatteryManager mendedahkan suhu bateri sebagai tambahan, dan dokumentasi haba Linux mentakrifkan atribut `temp`; lihat [Android Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=en), [BatteryManager](https://developer.android.com/reference/android/os/BatteryManager) dan [Linux Thermal Sysfs](https://docs.kernel.org/driver-api/thermal/sysfs-api.html).

### Mengapa aplikasi pemantauan berbeza menunjukkan suhu CPU yang berbeza?

Bacaan berbeza biasanya bermaksud objek, unit atau rentak pensampelan yang berbeza, bukan satu aplikasi sekadar salah. Satu aplikasi mungkin menunjukkan zon terma CPU manakala satu lagi menunjukkan bateri atau sensor kulit; milidarjah, persepuluh darjah dan Celsius yang dipaparkan juga boleh dikelirukan.

Dokumentasi haba Linux mentakrifkan `temp` dalam milidarjah, `EXTRA_TEMPERATURE` BatteryManager ialah bacaan bateri integer, dan PowerManager mendokumentasikan bahawa headroom terma mengesan sensor yang berubah perlahan serta boleh mengembalikan `NaN` jika dipanggil terlalu kerap ([Linux Thermal Sysfs](https://docs.kernel.org/driver-api/thermal/sysfs-api.html), [BatteryManager](https://developer.android.com/reference/android/os/BatteryManager), [PowerManager](https://developer.android.com/reference/android/os/PowerManager)). Semak label sumber dan unit dahulu, kemudian selang pensampelan.

### Adakah suhu tinggi semestinya bermaksud lengahan atau pengehadan?

Tidak. Sama ada prestasi dihadkan bergantung pada status terma, headroom dan dasar vendor, bukan pada satu nombor suhu. Android menggunakan 1.0 sebagai sempadan pengehadan serius, dan bacaan boleh melebihi 1.0, jadi prestasi tidak boleh disimpulkan terus daripada suhu.

[AOSP thermal mitigation](https://source.android.com/docs/core/power/thermal-mitigation?hl=en) membezakan dasar untuk keadaan `LIGHT`, `MODERATE` dan `SEVERE`, dan halaman bantuan Google menyatakan peranti boleh mengurangkan prestasi CPU atau kelajuan pengecasan, atau mematikan ciri ([halaman bantuan Google tentang haba berlebihan](https://support.google.com/googleplay/answer/3333708?hl=en)). Suhu tinggi dengan kadar bingkai stabil bermakna headroom masih ada; lengahan pada suhu sederhana boleh datang daripada RAM, beban latar belakang atau had bateri.

### Bolehkah penyejukan satu ketik atau menutup aplikasi latar belakang benar-benar menurunkan suhu?

Aplikasi pemantauan tidak boleh menyejukkan peranti dengan arahan; ia boleh menunjukkan bacaan dan memberi amaran. Penyejukan bermakna menghentikan kerja berat, mencabut palam, menurunkan kecerahan dan menjauhi cahaya matahari terus atau persekitaran panas. Pengurus terma sistem yang melaksanakan had sebenar.

[Halaman bantuan Google](https://support.google.com/googleplay/answer/3333708?hl=en) mengesyorkan menghentikan ciri yang banyak menggunakan sumber, mengelakkan persekitaran panas dan menurunkan kecerahan, serta mencabut palam dan menjeda penggunaan sehingga telefon sejuk jika ia terlalu panas. Jika suhu turun selepas menutup aplikasi latar belakang, beban telah berkurang; tindakan "pembersihan" itu sendiri tidak memberikan penyejukan.

### Adakah pemantauan CPU menggunakan bateri? Mengapa tetingkap terapung lebih ketara?

Ya, tetapi kosnya terutamanya datang daripada melukis skrin dan kekerapan pensampelan, bukan daripada membaca API. Tetingkap terapung terus melukis dan menyegar nombor, jadi lebih banyak kemas kini bermaksud lebih banyak bangun dan lebih banyak kerja melukis.

Android menggunakan kategori siap sedia aplikasi untuk menyekat kerja latar belakang dan kekerapan penggera, dan `TYPE_APPLICATION_OVERLAY` memerlukan kebenaran jelas pengguna sebelum aplikasi boleh melukis di atas aplikasi lain ([kategori siap sedia aplikasi Android](https://developer.android.com/topic/performance/appstandby), [TYPE_APPLICATION_OVERLAY](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY)). Segarkan semasa kelihatan, perlahan apabila tersembunyi dan simpan hanya beberapa butir utama.

### Adakah pemantauan CPU memerlukan root?

Pemantauan CPU berdasarkan API awam tidak memerlukan root. Android menyediakan Thermal API, BatteryManager dan `ActivityManager.MemoryInfo`, jadi aplikasi boleh membaca keadaan terma, bateri dan memori tanpa mengubah sistem. Bacaan terus daripada nod seperti `/sys/class/thermal/` biasanya memerlukan keistimewaan lebih tinggi.

Android menyediakan [Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=en), [BatteryManager](https://developer.android.com/reference/android/os/BatteryManager) dan [ActivityManager.MemoryInfo](https://developer.android.com/reference/android/app/ActivityManager.MemoryInfo). Nilailah alat berdasarkan sejelas mana ia menyatakan sumber data, bukan petunjuk bahawa ia mesti memintas had sistem.

### Mengapa suhu CPU telefon dan suhu bateri bukan nombor yang sama?

Kedua-duanya datang daripada sensor berbeza dan menerangkan objek berbeza. Suhu CPU telefon biasanya datang daripada zon terma berhampiran SoC dan mencerminkan haba di sekitar pemproses; suhu bateri datang daripada antara muka bateri dan penting untuk kecekapan pengecasan serta penuaan jangka panjang. Semasa bermain game, zon terma CPU mungkin naik lebih dulu; semasa mengecas dan menggunakan telefon, suhu bateri mungkin lebih layak mendapat perhatian.

[BatteryManager](https://developer.android.com/reference/android/os/BatteryManager) membekalkan tambahan suhu bateri dan [Linux Thermal Sysfs](https://docs.kernel.org/driver-api/thermal/sysfs-api.html) mentakrifkan atribut suhu zon terma; kedua-duanya tidak boleh ditukar ganti. Satu nombor tidak boleh menjelaskan telefon yang terasa panas sementara bacaan CPU kekal sederhana.

### Bagaimanakah saya harus menetapkan ambang amaran terlalu panas CPU?

Tetapkan ambang untuk sensor tertentu dan bukannya menggunakan satu nombor universal pada setiap peranti. Amaran suhu bateri harus membaca antara muka bateri dan amaran zon terma CPU harus membaca zon terma yang sepadan. Perhatikan beberapa hari penggunaan normal, kemudian letakkan peringatan dengan jelas melebihi puncak harian tetapi masih cukup awal untuk bertindak, dengan histeresis atau semakan tempoh bagi mengelakkan kelipan.

Thermal API Android menggambarkan pengehadan melalui status dan headroom terma dan bukannya ambang Celsius tetap, dan halaman bantuan Google menumpukan tindak balas pada beban, pengecasan dan persekitaran ([Android Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=en), [halaman bantuan Google tentang haba berlebihan](https://support.google.com/googleplay/answer/3333708?hl=en)). Amaran harus membawa kepada tindakan: jeda game, cabut pengecas atau keluar dari matahari.

### Mengapa pemantauan CPU multicore memerlukan data setiap teras?

Telefon sering menggunakan teras besar dan kecil, dan sistem mengagihkan kerja merentas teras dengan keupayaan berbeza. Satu purata boleh menyembunyikan satu teras tepu di sebelah teras menganggur dan boleh memadamkan maklumat kelompok mana yang dikenakan pengehadan. Frekuensi dan penggunaan setiap teras atau setiap kelompok menunjukkan ke mana kerja itu sebenarnya pergi.

Linux CPUFreq mengurus frekuensi mengikut dasar, dan satu dasar boleh merangkumi beberapa CPU ([dokumentasi Linux CPUFreq](https://docs.kernel.org/admin-guide/pm/cpufreq.html)). Purata menunjukkan hasil; data setiap teras atau setiap kelompok menunjukkan penghijrahan tugas dan proses pengehadan di sebaliknya.

## Glosari
{: #glossary}

| Terma | Definisi ringkas |
|---|---|
| Zon terma | Abstraksi kernel bagi kawasan pemantauan suhu, dengan atribut jenis dan suhu |
| Suhu kulit | Suhu berhampiran permukaan telefon, sering dianggarkan daripada sensor yang berubah perlahan |
| Headroom terma | Ukuran ternormal bagi jarak daripada pengehadan haba serius, dari 0.0 hingga 1.0, dengan bacaan boleh melebihi 1.0 |
| Status terma | Keadaan sistem yang disenaraikan untuk menggambarkan tahap pengehadan semasa, dari `NONE` hingga `SHUTDOWN` |
| Pengehadan haba | Tindakan sistem yang mengehadkan prestasi untuk mengawal haba |
| cpufreq | Subsistem kernel Linux yang melaras frekuensi CPU |
| Pemantauan multicore | Memerhati frekuensi dan penggunaan setiap teras atau setiap kelompok secara berasingan |
| Pemantauan read-only | Membaca dan memaparkan data tanpa mengubah penjadualan atau dasar pengecasan |

## Rujukan
{: #references}

Pautan di bawah ialah sumber rasmi bagi definisi dan batas yang digunakan di atas. Dakwaan suhu dipisahkan mengikut sumber, unit dan status supaya sensor yang berbeza tidak pernah dianggap sebagai satu nombor.

- [Google Help: Keep your Pixel phone from getting too hot](https://support.google.com/googleplay/answer/3333708?hl=en)
- [Google Pixel safety and regulatory guidance: ambient temperature and heat exposure](https://support.google.com/pixelphone/answer/12164747?hl=en-ZA)
- [Android Thermal API: headroom, thermal status and sampling limits](https://developer.android.com/games/optimize/adpf/thermal?hl=en)
- [Android PowerManager: thermal status and headroom APIs](https://developer.android.com/reference/android/os/PowerManager)
- [AOSP thermal mitigation: status codes and intended use](https://source.android.com/docs/core/power/thermal-mitigation?hl=en)
- [Android NDK Thermal API reference](https://developer.android.com/ndk/reference/group/thermal)
- [Android BatteryManager: temperature extra and charging state](https://developer.android.com/reference/android/os/BatteryManager)
- [AOSP Health 2.1 HAL: battery temperature sysfs interface](https://source.android.com/docs/core/perf/health/implementation-2-1?hl=en)
- [Linux power_supply sysfs ABI: temp in tenths of a degree Celsius](https://docs.kernel.org/ABI/testing/sysfs-class-power)
- [Android ActivityManager.MemoryInfo: available memory and low-memory threshold](https://developer.android.com/reference/android/app/ActivityManager.MemoryInfo)
- [Android: Manage app memory](https://developer.android.com/topic/performance/memory/manage-app-memory)
- [Android TYPE_APPLICATION_OVERLAY](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#TYPE_APPLICATION_OVERLAY)
- [Android app standby buckets](https://developer.android.com/topic/performance/appstandby)
- [Linux Generic Thermal Sysfs driver documentation](https://docs.kernel.org/driver-api/thermal/sysfs-api.html)
- [Linux CPUFreq performance scaling documentation](https://docs.kernel.org/admin-guide/pm/cpufreq.html)

## Bacaan lanjut
{: #further-reading}

- [Entri glosari Monitor Suhu CPU](/ms/glossary/what-is-a-cpu-temperature-monitor/)
