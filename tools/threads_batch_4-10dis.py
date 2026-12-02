# Threads 4-10 Dis 2026. card: label, title, hl (highlight words in title), color, type, data, foot
TIMES=["07:30","11:30","15:00","20:00","22:30"]
DAYS=["2026-12-04","2026-12-05","2026-12-06","2026-12-07","2026-12-08","2026-12-09","2026-12-10"]
P=[]
def add(cap,card=None): P.append((cap,card))

# Jumaat 4 Dis
add("Jumaat yang barakah 🤍\n\nPagi ni aku nak ingatkan diri sendiri dulu: rezeki tu dah tertulis, kerja kita cuma usaha.\n\nJangan lupa Al-Kahfi. Hang dah sarapan ka belum?",
    dict(label="SELAMAT PAGI",title="Rezeki dah tertulis. Kita usaha ja.",hl="usaha ja.",color="yellow",type="sub",data="Jumaat ni slow-slow dulu. Al-Kahfi, sedekah sikit, sarapan.",foot="Jumaat yang barakah"))
add("Satu benda yang aku selalu nampak kat page bisnes:\n\nBio tulis \"PM untuk harga\".\n\nCustomer zaman sekarang malas nak PM semata-mata nak tau harga. Depa terus scroll.\n\nLetak harga. Kalau harga ikut saiz, letak harga paling rendah: \"Dari RM29\". Settle.")
add("Petang Jumaat. Hang tengah buat apa?\n\nA) Dah siap-siap nak balik\nB) Masih kerja, boss belum balik 🫠\nC) Dok plan hujung minggu\nD) Tidoq lepas Jumaat, baru bangun\n\nAku D. Jangan judge.",
    dict(label="SOALAN PETANG",title="Petang Jumaat, hang buat apa?",hl="buat apa?",color="yellow",type="poll",data=["Dah siap nak balik","Masih kerja, boss belum balik","Dok plan hujung minggu","Tidoq, baru bangun"],foot="Aku D. Jangan judge."))
add("Customer: \"Mahal la bang.\"\n\nRamai owner terus bagi diskaun. Jangan dulu.\n\nTanya balik: \"Mahal berbanding apa?\"\n\nKadang-kadang dia bandingkan dengan barang lain langsung. Bila hang terangkan beza dia, ramai yang terus beli harga penuh.")
add("Malam Sabtu ni aku nak cerita sikit.\n\nClient aku jual kuih raya, tapi bulan Disember sales jatuh. Dia ingat bisnes dah mati.\n\nKami tukar sikit ja: jual kuih untuk kenduri kahwin. Musim cuti sekolah, kenduri berlambak.\n\nProduk sama. Cara jual lain. Order masuk balik.",
    dict(label="KISAH CLIENT",title="Produk sama. Cara jual lain.",hl="Cara jual lain.",color="green",type="ba",data=["Kuih raya (Disember sunyi)","Kuih untuk kenduri kahwin musim cuti sekolah"],foot="Ikut musim, bukan ikut kalendar raya"))
# Sabtu 5 Dis
add("Pagi Sabtu ☀️\n\nSapa yang bangun awal sebab dah biasa bangun kerja, padahal hari ni cuti? 🙋\n\nBadan ni memang tak reti cuti.")
add("Weekend macam ni aku suka buat satu benda: tengok balik content minggu ni.\n\nMana yang orang save? Mana yang orang share? Mana yang orang DM tanya?\n\nYang tu la buat lagi minggu depan. Senang.",
    dict(label="TIP WEEKEND",title="Buat lagi apa yang dah jalan.",hl="dah jalan.",color="blue",type="list",data=["Mana orang save?","Mana orang share?","Mana orang DM tanya?"],foot="Yang tu la ulang minggu depan"))
add("Soalan santai hujung minggu.\n\nMakanan apa yang hang tak boleh tolak walaupun tengah diet?\n\nAku: roti canai banjir. Tak kisah la timbang naik 😂")
add("Musim cuti sekolah hujung tahun ni, mak ayah mula cari aktiviti, tempat jalan, barang anak.\n\nKalau hang jual apa-apa yang kena dengan famili, ni masa untuk tunjuk produk hang dalam situasi famili. Bukan gambar produk atas meja putih ja.",
    dict(label="MUSIM CUTI SEKOLAH",title="Jual cerita famili, bukan produk atas meja.",hl="cerita famili,",color="orange",type="sub",data="Mak ayah tengah mencari. Tunjuk produk hang dalam hidup depa.",foot="Musim ni orang memang nak belanja"))
add("Malam Ahad. Esok cuti lagi. Tapi otak dah mula fikir Isnin 🫠\n\nSapa sama?")
# Ahad 6 Dis
add("Selamat pagi Ahad 😌\n\nHari ni aku nak pi pasar pagi. Ikan, sayur, kuih. Lepas tu masak, makan, tidoq.\n\nHang pula Ahad ni buat apa?",
    dict(label="SELAMAT PAGI",title="Ahad: pasar, masak, makan, tidoq.",hl="tidoq.",color="yellow",type="sub",data="Hidup yang simple pun cukup. Hang buat apa hari ni?",foot="Rehat pun sebahagian dari kerja"))
add("Pak cik kat pasar pagi tadi jual sayur, takdak FB page, takdak TikTok.\n\nTapi semua orang beli dengan dia. Sebab apa?\n\nDia ingat nama customer. Dia simpan sayur paling elok untuk regular.\n\nBranding paling power: buat orang rasa diingat.")
add("Kalau hang boleh tanya satu soalan kat orang yang dah berjaya bisnes, hang nak tanya apa?\n\nTulis kat bawah. Mana tau aku boleh jawab dari pengalaman client aku.",
    dict(label="SOALAN KAYPOH",title="Satu soalan untuk orang yang dah berjaya?",hl="dah berjaya?",color="blue",type="sub",data="Tulis kat komen. Aku cuba jawab dari pengalaman client.",foot="Takdak soalan bodoh"))
add("Benda yang aku belajar lepas urus ads untuk banyak bisnes:\n\nBisnes yang paling cepat naik bukan yang paling banyak budget.\n\nTapi yang paling cepat reply customer.")
add("Sebelum tidoq, jom planning 5 minit untuk minggu depan.\n\n1. Satu benda nak jual minggu ni\n2. Tiga content pasal benda tu\n3. Satu hari untuk follow up customer lama\n\nTu ja. Jangan rumitkan.",
    dict(label="PLAN 5 MINIT",title="Minggu depan, cukup 3 benda ni.",hl="3 benda ni.",color="green",type="list",data=["Satu benda nak jual","Tiga content pasal benda tu","Satu hari follow up customer lama"],foot="Jangan rumitkan"))
# Isnin 7 Dis
add("Isnin lagi 🫠\n\nOk, satu perkataan untuk describe mood hang pagi ni. Aku: 'loading'.")
add("Ni beza owner yang cepat naik dengan yang stuck, dari apa aku nampak:\n\nYang stuck: tunggu semua sempurna baru post.\nYang naik: post dulu, betulkan sambil jalan.\n\nGambar tak cantik takpa. Diam yang tak boleh.",
    dict(label="PERHATIAN AKU",title="Post dulu. Betulkan sambil jalan.",hl="Betulkan sambil jalan.",color="green",type="ba",data=["Tunggu semua sempurna baru post","Post dulu, betulkan sambil jalan"],foot="Diam yang tak boleh"))
add("Jujur sikit.\n\nHang lagi suka beli online kat mana?\n\nA) Shopee\nB) TikTok Shop\nC) Terus dari WhatsApp seller\nD) Kedai fizikal ja, tak percaya online\n\nAku nak tengok trend geng kat sini.")
add("Ramai ingat ads kena nampak 'professional'. Studio, model, edit cantik.\n\nPadahal yang selalu menang untuk bisnes kecik: video phone, muka owner, cakap macam borak dengan kawan.\n\nOrang beli dari orang. Bukan dari logo.",
    dict(label="UNPOPULAR OPINION",title="Orang beli dari orang. Bukan dari logo.",hl="Bukan dari logo.",color="orange",type="sub",data="Video phone, muka owner, cakap macam borak dengan kawan. Selalu menang.",foot="Tak payah studio pun"))
add("Malam Isnin. Sapa dah penat padahal baru hari pertama? 😅\n\nRehat. Minggu ni panjang lagi.")
# Selasa 8 Dis
add("Selamat pagi Selasa ☕\n\nKalau hari ni hang boleh buat satu benda ja untuk bisnes hang, apa dia?\n\nPilih satu. Buat sampai siap. Esok baru benda lain.",
    dict(label="SELAMAT PAGI",title="Hari ni, satu benda ja. Sampai siap.",hl="Sampai siap.",color="yellow",type="sub",data="Bukan sepuluh benda separuh jalan. Satu, siap.",foot="Fokus menang"))
add("Tip ads paling simple yang ramai skip:\n\nTengok komen kat iklan hang. Soalan yang orang asyik tanya tu, jawab terus dalam ayat iklan seterusnya.\n\nCustomer dah bagi skrip free. Guna la.")
add("12.12 dah dekat. Inbox aku mula penuh orang tanya nak buat promo tak.\n\nAku tak kata jangan. Tapi pastikan:\n1. Lepas diskaun masih untung\n2. Stok cukup\n3. Hang ada orang nak packing\n\nSale tanpa persiapan = sakit kepala.",
    dict(label="12.12",title="Sale tanpa persiapan, sakit kepala.",hl="sakit kepala.",color="orange",type="list",data=["Lepas diskaun, masih untung?","Stok cukup?","Ada orang nak packing?"],foot="Check dulu baru tekan promo"))
add("Cerita sikit.\n\nAda client datang kata: \"Ads saya dah tak jalan.\"\n\nAku tengok, iklan sama dah jalan 4 bulan. Orang dah muak tengok muka iklan yang sama.\n\nTukar gambar dengan ayat pembuka ja. Minggu tu jalan balik.\n\nIklan pun ada tarikh luput.")
add("Ok kaypoh malam ni.\n\nApa benda yang hang beli tahun ni yang hang paling menyesal? 😂\n\nAku: blender mahal. Guna sekali buat jus. Lepas tu jadi hiasan dapur.",
    dict(label="KISAH INBOX",title="Barang paling menyesal tahun ni?",hl="menyesal",color="orange",type="chat",data=[("KAWAN","Hang beli apa paling menyesal tahun ni?"),("AKU","Blender mahal. Guna sekali."),("KAWAN","Lepas tu?"),("AKU","Jadi hiasan dapur 🙂")],foot="Tulis hang punya kat komen"))
# Rabu 9 Dis
add("Pagi Rabu 🌤️\n\nDah separuh minggu. Hang ok? Kalau tak ok pun takpa. Kita jalan sikit-sikit.")
add("Satu soalan yang aku suruh semua client jawab sebelum buat ads:\n\n\"Customer aku biasanya buka phone pukul berapa?\"\n\nMak-mak: lepas anak tidoq.\nOrang kerja: waktu lunch dan lepas Isyak.\n\nPost ikut masa depa, bukan masa hang.",
    dict(label="TIP MASA",title="Post ikut masa depa, bukan masa hang.",hl="masa depa,",color="blue",type="list",data=["Mak-mak: lepas anak tidoq","Orang kerja: waktu lunch","Semua orang: lepas Isyak"],foot="Kenal customer, kenal jam dia"))
add("Petang ni tengah minum apa?\n\nA) Teh tarik\nB) Kopi ais\nC) Air kosong (konon sihat)\nD) Milo ais, sebab hati muda\n\nAku C hari ni. Esok mungkin D.")
add("Customer tak baca caption panjang?\n\nBetul. Tapi depa baca ayat pertama.\n\nKalau ayat pertama hang tak buat depa berhenti scroll, ayat lain tak penting pun.\n\nHabiskan masa paling banyak pada ayat pertama.",
    dict(label="TIP AYAT",title="Ayat pertama kerja paling berat.",hl="paling berat.",color="green",type="ba",data=["Produk kami berkualiti tinggi dan...","Kulit muka hang kering lepas wuduk?"],foot="Berhenti scroll dulu, baru baca"))
add("Malam Rabu. Satu benda baik yang jadi kat hang hari ni?\n\nKecik pun takpa. Aku dulu: dapat parking depan kedai 😌")
# Khamis 10 Dis
add("Selamat pagi Khamis 🌤️\n\nEsok dah Jumaat. Tahan sikit lagi geng.\n\nSarapan apa pagi ni?",
    dict(label="SELAMAT PAGI",title="Esok dah Jumaat. Tahan sikit lagi.",hl="Tahan sikit lagi.",color="yellow",type="poll",data=["Nasi lemak","Roti canai","Kopi ja, takdak masa","Skip, puasa sunat"],foot="Sarapan apa pagi ni?"))
add("Benda yang aku harap aku tau masa mula-mula buat bisnes:\n\n• Customer lama lagi senang beli dari customer baru\n• Testimoni lagi power dari iklan cantik\n• Rehat bukan malas\n\nHang pula, apa yang hang harap hang tau dari awal?")
add("2026 lagi 3 minggu ja.\n\nKalau hang nak 2027 lain dari tahun ni, Disember la masa untuk mula. Bukan 1 Januari.\n\nSiapkan page. Kumpul testimoni. Rancang content. Bila orang lain baru nak start, hang dah jalan.",
    dict(label="HUJUNG TAHUN",title="2027 mula sekarang, bukan 1 Januari.",hl="bukan 1 Januari.",color="blue",type="list",data=["Siapkan page","Kumpul testimoni","Rancang content Januari"],foot="Bila orang lain baru start, hang dah jalan"))
add("Kenduri hujung minggu ni berapa jemputan dah? 😂\n\nMusim cuti sekolah memang macam ni. Sabtu tiga kenduri, Ahad dua.\n\nBajet sampul duit dah ready ka?")
add("Ok satu benda last malam ni.\n\nKalau hang nak masuk 2027 dengan ads yang betul-betul jalan, tapi tak tau nak mula kat mana, DM aku 'ADS'.\n\nAku tengok page hang dulu, free. Kalau tak sesuai, aku habaq terus. Takdak paksa.\n\nSelamat malam geng 🌙",
    dict(label="UNTUK OWNER BISNES",title="Nak ads jalan tahun depan?",hl="jalan tahun depan?",color="green",type="sub",data="DM aku 'ADS'. Aku tengok page hang dulu, free. Takdak paksa.",foot="Kalau tak sesuai, aku habaq terus"))
assert len(P)==35, len(P)
