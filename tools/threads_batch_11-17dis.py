# Threads 11-17 Dis 2026. card: label, title, hl, color, type, data, foot
TIMES=["07:30","11:30","15:00","20:00","22:30"]
DAYS=["2026-12-11","2026-12-12","2026-12-13","2026-12-14","2026-12-15","2026-12-16","2026-12-17"]
START=81
P=[]
def add(cap,card=None): P.append((cap,card))

# Jumaat 11 Dis
add("Jumaat yang barakah 🤍\n\nPagi ni aku nak doakan semua yang tengah struggle dengan bisnes, kerja, atau hidup. Semoga dipermudahkan.\n\nAl-Kahfi jangan lupa. Hang dah sarapan?",
    dict(label="SELAMAT PAGI",title="Semoga urusan hang dipermudahkan.",hl="dipermudahkan.",color="yellow",type="sub",data="Jumaat ni rehat sikit. Al-Kahfi, sedekah, sarapan dulu.",foot="Jumaat yang barakah"))
add("Esok 12.12.\n\nKalau hang buat sale, satu tip: umum promo malam ni, bukan esok pagi.\n\nOrang perlu masa nak decide. Bagi depa tidoq dengan idea tu dulu.")
add("Petang Jumaat. Esok 12.12, hang plan nak checkout apa?\n\nA) Barang rumah\nB) Baju raya awal 😂\nC) Gadget\nD) Takdak, dompet tengah diet",
    dict(label="SOALAN PETANG",title="Esok 12.12, nak checkout apa?",hl="checkout apa?",color="orange",type="poll",data=["Barang rumah","Baju raya awal","Gadget","Takdak, dompet tengah diet"],foot="Aku D. Serius."))
add("Benda yang aku nampak tiap kali musim sale:\n\nBisnes kecik cuba lawan harga dengan brand besar. Kalah.\n\nYang menang: lawan dengan servis. Hantar cepat, reply laju, packing kemas, ada nota terima kasih.\n\nBrand besar susah nak buat benda tu.")
add("Malam ni, satu reminder untuk owner bisnes yang buat sale esok:\n\nCheck stok. Check caj pos. Check ayat promo sekali lagi.\n\nLepas tu tidoq awal. Esok panjang hari dia 😅",
    dict(label="MALAM SEBELUM 12.12",title="Check dulu, baru tidoq.",hl="baru tidoq.",color="green",type="list",data=["Stok cukup?","Caj pos betul?","Ayat promo dah semak?"],foot="Esok panjang hari dia"))
# Sabtu 12 Dis
add("12.12 dah sampai 🛒\n\nSapa yang dah checkout sebelum subuh? Angkat tangan 🙋\n\nJangan tipu, aku tau ada.")
add("Ramai tanya: \"Buat ads masa 12.12 mahal tak?\"\n\nYa, biasanya lagi mahal. Semua brand berebut ruang yang sama.\n\nKalau budget kecik, ada cara lain: guna 12.12 untuk kumpul DM dan nombor WhatsApp. Lepas sale habis, hang follow up masa harga ads dah turun balik.",
    dict(label="TIP 12.12",title="Sale hari ni, closing minggu depan.",hl="closing minggu depan.",color="blue",type="ba",data=["Bakar budget besar masa semua orang berebut","Kumpul DM hari ni, follow up bila ads murah balik"],foot="Main panjang, bukan sehari"))
add("Soalan santai hujung minggu.\n\nBarang paling pelik yang hang pernah beli masa sale? 😂\n\nAku: pemotong telur rebus. Guna sekali. Sampai sekarang masih dalam kotak.")
add("Bila sale habis, ramai owner terus senyap.\n\nPadahal orang yang baru beli tu la paling senang beli lagi.\n\nHantar satu mesej: terima kasih, cara guna, dan tanya feedback. Tu dah cukup untuk depa ingat hang.",
    dict(label="LEPAS SALE",title="Customer baru beli, jangan senyap.",hl="jangan senyap.",color="green",type="list",data=["Ucap terima kasih","Hantar cara guna","Tanya feedback"],foot="Depa paling senang beli lagi"))
add("Malam Ahad. Kaki dah lenguh jalan kenduri ka, jalan mall? 😅\n\nCerita sikit hari hang.")
# Ahad 13 Dis
add("Selamat pagi Ahad 😌\n\nHari ni aku nak buat satu benda ja: tak buka laptop. Tengok berapa lama aku tahan.\n\nHang pula Ahad ni plan apa?",
    dict(label="SELAMAT PAGI",title="Ahad ni, cuba tak buka laptop.",hl="tak buka laptop.",color="yellow",type="sub",data="Rehat pun sebahagian dari kerja. Hang plan apa hari ni?",foot="Tengok berapa lama aku tahan"))
add("Pagi tadi beli nasi lemak. Makcik tu bagi sambal lebih sebab aku selalu beli.\n\nTu la customer service paling simple.\n\nIngat customer, bagi sikit lebih. Depa takkan pi tempat lain.")
add("Kalau hang boleh belajar satu skill baru untuk bisnes tahun depan, hang pilih apa?\n\nA) Buat video\nB) Copywriting\nC) Run ads sendiri\nD) Urus duit bisnes",
    dict(label="SOALAN KAYPOH",title="Skill baru untuk 2027?",hl="2027?",color="blue",type="poll",data=["Buat video","Copywriting","Run ads sendiri","Urus duit bisnes"],foot="Aku nak tau apa korang perlu"))
add("Satu benda yang ramai owner salah faham:\n\nFollowers ramai tak semestinya sales banyak.\n\nAku pernah urus page 800 followers yang jual lagi banyak dari page 20k. Sebab follower dia memang target, bukan kawan-kawan yang like sebab kesian.")
add("Sebelum tidoq, plan 5 minit minggu depan.\n\n1. Satu produk nak fokus\n2. Tiga content pasal produk tu\n3. Follow up semua yang DM masa 12.12\n\nTu ja. Settle.",
    dict(label="PLAN 5 MINIT",title="Minggu depan, cukup 3 benda ni.",hl="3 benda ni.",color="green",type="list",data=["Satu produk nak fokus","Tiga content pasal produk tu","Follow up DM 12.12"],foot="Jangan rumitkan"))
# Isnin 14 Dis
add("Isnin lagi 🫠\n\nSatu emoji untuk mood hang pagi ni. Aku: 🧟")
add("Owner bisnes yang konsisten selalu menang dengan yang hebat tapi on-off.\n\nPost 3 kali seminggu selama setahun lagi power dari post tiap hari selama sebulan, lepas tu hilang.\n\nPilih rentak yang hang boleh tahan.",
    dict(label="PERHATIAN AKU",title="Konsisten menang lawan hebat.",hl="Konsisten menang",color="green",type="ba",data=["Post tiap hari sebulan, lepas tu hilang","Post 3 kali seminggu, setahun tak putus"],foot="Pilih rentak yang hang boleh tahan"))
add("Jujur sikit.\n\nHang lagi percaya review kat mana?\n\nA) Komen bawah post\nB) Screenshot WhatsApp\nC) Video customer\nD) Kawan sendiri cerita\n\nAku rasa jawapan ni boleh ubah cara hang buat testimoni.")
add("Testimoni paling power bukan yang panjang dan cantik.\n\nYang power: screenshot WhatsApp customer, ada typo, ada emoji, ada nama (dengan izin).\n\nNampak real. Orang percaya benda yang nampak real.",
    dict(label="TIP TESTIMONI",title="Nampak real, orang percaya.",hl="orang percaya.",color="orange",type="sub",data="Screenshot WhatsApp, ada typo, ada emoji. Lagi power dari ayat cantik.",foot="Minta izin dulu sebelum share"))
add("Malam Isnin. Hari pertama minggu dah lepas. Hang survive? 😅\n\nRehat. Esok sambung.")
# Selasa 15 Dis
add("Selamat pagi Selasa ☕\n\nAda lagi 2 minggu sebelum 2027. Apa satu benda hang nak siapkan sebelum tahun baru?\n\nTulis. Bila tulis, lagi senang nak buat.",
    dict(label="SELAMAT PAGI",title="2 minggu lagi. Satu benda nak siap?",hl="Satu benda nak siap?",color="yellow",type="sub",data="Tulis kat komen. Bila tulis, lagi senang nak buat.",foot="Kejar sama-sama"))
add("Tip ads yang simple tapi ramai tak buat:\n\nLetak harga dalam iklan.\n\nYa, nanti ada orang tak klik. Bagus. Yang klik tu memang mampu dan berminat. Hang tak bayar untuk orang yang lari bila tau harga.")
add("Hujung tahun ni ramai owner rasa down sebab target tak capai.\n\nTakpa. Cuba tengok balik apa yang dah jadi tahun ni:\n1. Apa yang jalan\n2. Apa yang tak jalan\n3. Apa satu benda nak buat lain tahun depan\n\nTu bukan gagal. Tu data.",
    dict(label="HUJUNG TAHUN",title="Target tak capai? Tu data, bukan gagal.",hl="Tu data,",color="blue",type="list",data=["Apa yang jalan","Apa yang tak jalan","Satu benda nak ubah 2027"],foot="Tengok balik, bukan salahkan diri"))
add("Cerita sikit.\n\nClient aku jual kek. Dulu post gambar kek siap ja.\n\nKami tukar: rakam proses hias kek 15 saat, tangan dia sendiri, takdak muka pun.\n\nVideo tu bawa lagi banyak DM dari semua gambar cantik dia sebulan.\n\nOrang suka tengok proses.")
add("Ok kaypoh malam ni.\n\nMesej paling pelik yang customer pernah hantar kat hang? 😂",
    dict(label="KISAH INBOX",title="Mesej customer paling pelik?",hl="paling pelik?",color="orange",type="chat",data=[("CUSTOMER","Bang, boleh hantar hari ni tak?"),("AKU","Boleh, alamat mana?"),("CUSTOMER","Sabah."),("AKU","...")],foot="Tulis hang punya kat komen"))
# Rabu 16 Dis
add("Pagi Rabu 🌤️\n\nSeparuh minggu dah. Kalau penat, takpa. Jalan perlahan pun tetap sampai.")
add("Customer hang tak beli bukan sebab produk tak bagus.\n\nSelalunya sebab dia ada satu soalan yang hang tak jawab.\n\nPenghantaran berapa lama? Boleh COD? Kalau tak sesuai boleh tukar?\n\nJawab semua tu dalam post. Sales naik tanpa tambah budget ads.",
    dict(label="TIP JUALAN",title="Jawab soalan sebelum depa tanya.",hl="sebelum depa tanya.",color="blue",type="list",data=["Hantar berapa lama?","Boleh COD?","Tak sesuai boleh tukar?"],foot="Sales naik tanpa tambah budget"))
add("Petang ni tengah minum apa?\n\nA) Teh o ais limau\nB) Kopi panas\nC) Sirap bandung\nD) Air kosong (insaf)\n\nCuaca panas ni aku A.")
add("Satu benda aku belajar tahun ni:\n\nBukan semua customer kena layan.\n\nCustomer yang asyik tawar harga, marah-marah, minta lebih, kadang-kadang lagi baik hang lepaskan.\n\nTenaga hang lebih berharga untuk customer yang hargai hang.",
    dict(label="PELAJARAN 2026",title="Bukan semua customer kena layan.",hl="kena layan.",color="orange",type="sub",data="Tenaga hang lebih berharga untuk customer yang hargai hang.",foot="Lepaskan dengan baik"))
add("Malam Rabu. Satu benda yang buat hang senyum hari ni?\n\nAku: customer lama mesej cakap terima kasih. Simple, tapi best 😌")
# Khamis 17 Dis
add("Selamat pagi Khamis 🌤️\n\nEsok Jumaat. Sikit lagi geng.\n\nPagi ni sarapan apa?",
    dict(label="SELAMAT PAGI",title="Esok Jumaat. Sikit lagi.",hl="Sikit lagi.",color="yellow",type="poll",data=["Roti bakar telur","Mee goreng mamak","Kopi ja, takdak masa","Nasi lemak (lagi)"],foot="Sarapan apa pagi ni?"))
add("Benda yang aku harap aku buat lebih awal dalam bisnes:\n\n• Simpan semua nombor customer dari hari pertama\n• Asingkan duit bisnes dengan duit sendiri\n• Minta testimoni setiap kali orang puas hati\n\nHang pula?")
add("Cuti sekolah separuh jalan. Mak ayah dah mula fikir barang sekolah.\n\nKalau hang jual apa-apa untuk budak atau famili, mula sekarang. Bukan minggu last Disember bila semua orang dah beli.",
    dict(label="MUSIM SEKOLAH",title="Jual awal, sebelum semua orang dah beli.",hl="Jual awal,",color="green",type="ba",data=["Promo minggu last Disember","Mula sekarang, bila mak ayah baru mencari"],foot="Masa tu semua benda"))
add("Malam Khamis. Sapa yang esok dah cuti panjang? 🙋\n\nYang masih kerja sampai 31 haribulan, kita geng.")
add("Ok satu benda last malam ni.\n\nKalau hang nak 2027 jadi tahun bisnes hang betul-betul naik, tapi tak tau nak mula ads kat mana, DM aku 'ADS'.\n\nAku tengok page hang dulu, free. Kalau tak sesuai, aku habaq terus. Takdak paksa.\n\nSelamat malam geng 🌙",
    dict(label="UNTUK OWNER BISNES",title="2027 nak bisnes naik?",hl="bisnes naik?",color="green",type="sub",data="DM aku 'ADS'. Aku tengok page hang dulu, free. Takdak paksa.",foot="Kalau tak sesuai, aku habaq terus"))
assert len(P)==35, len(P)
