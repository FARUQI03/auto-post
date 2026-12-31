# Threads 2-8 Jan 2027. TEXT ONLY. aku/kau, no northern dialect. Product "Setup Meta Ads Dari Kosong" every day (user 25 Dec).
import json, re, sys
TIMES=["07:30","11:30","15:00","20:00","22:30"]
START=191
DAYS=["2027-01-02","2027-01-03","2027-01-04","2027-01-05","2027-01-06","2027-01-07","2027-01-08"]
SLOTS=[(d,t) for d in DAYS for t in TIMES]
L="Link: https://shop.beacons.ai/iitsfaruqi/702d82e5-e8ea-4f62-b453-a9811ba2951c"
P=[
# Sab 2
"Pagi Sabtu pertama 2027 ☀️\n\nSemalam semua orang semangat azam baru. Hari ni baru tahu siapa yang betul-betul mula 😂\n\nKau dah buat satu benda untuk azam kau ke belum?",
"Ramai fikir nak buat ads kena ada bajet besar.\n\nTak semestinya. RM20 sehari pun cukup untuk test satu produk dan tengok ada orang berminat ke tak.\n\nYang penting bukan bajet, tapi setup yang betul dari awal.\n\nKalau kau nak setup sendiri step by step, panduan 'Setup Meta Ads Dari Kosong' aku ada. RM49. "+L,
"Soalan hujung minggu.\n\nBenda pertama kau beli tahun 2027?\n\nAku: kopi. Dan aku tak menyesal ☕",
"Workout 10 minit untuk orang yang 'takde masa':\n\n• Squat 20x\n• Push up 10x (lutut pun okay)\n• Plank 30s\n• Glute bridge 15x\n\nUlang 3 kali. Takde alasan takde masa lepas ni 😅",
"Malam Sabtu. Esok Ahad, last cuti sebelum ramai mula kerja betul-betul.\n\nKau dah ready nak masuk mode kerja ke belum?",
# Ahd 3
"Selamat pagi Ahad 😌\n\nHari ni aku nak plan minggu depan. Tulis 3 benda je yang paling penting.\n\nKau plan mingguan atau main redah je?",
"Tips sales yang ramai lupa:\n\nFollow up.\n\nOrang tanya harga, kau jawab, lepas tu senyap. Kebanyakan owner berhenti kat situ.\n\nHantar satu mesej lagi esoknya: 'Ada apa-apa soalan lagi pasal produk tu?'\n\nRamai yang beli lepas follow up kedua, bukan yang pertama.",
"Cuaca pelik sekarang. Pagi panas, petang hujan lebat.\n\nKawasan kau macam mana hari ni? 🌧️",
"Ramai tanya aku, nak belajar Meta Ads sendiri tapi tak tahu mula kat mana.\n\nSebab tu aku buat 'Setup Meta Ads Dari Kosong'. PDF 14 muka surat, ikut step: business portfolio, akaun iklan, cara bayar, pixel, sampai iklan WhatsApp pertama kau live.\n\nRM49.\n\nNak? PM aku \"META\", aku bagi detail.",
"Malam Ahad. Esok Isnin pertama 2027 🫠\n\nSiapa yang dah set alarm awal?",
# Isn 4
"Isnin pertama tahun ni. Semangat masih penuh ke? 💪\n\nSatu perkataan untuk minggu ni. Aku: 'mula'.",
"Kenapa kena pasang pixel sebelum run ads?\n\nSebab tanpa pixel, Facebook tak tahu siapa yang beli. Dia cuma tahu siapa yang klik.\n\nHasilnya, ads kau dihantar kat orang suka klik, bukan orang suka beli.\n\nCara pasang pixel aku tunjuk step by step dalam panduan 'Setup Meta Ads Dari Kosong'. PM aku \"META\" kalau nak.",
"Petang Isnin. Kerja hari pertama macam mana?\n\nA) Okay je\nB) Inbox meletup\nC) Badan kat office, otak masih cuti\nD) Kerja sendiri, hari-hari Isnin 😂",
"Pasal makan, satu tip untuk orang yang selalu lapar petang:\n\nMakan tengah hari tambah protein. Ayam, ikan, telur, tempe.\n\nNasi kurang sikit, lauk lebih sikit.\n\nPukul 4 petang nanti tak cari kuih.",
"Malam Isnin. Hari pertama selesai ✅\n\nApa satu benda yang jadi elok hari ni?",
# Sel 5
"Pagi Selasa ☕\n\nAku cuba bangun 30 minit awal minggu ni. Hari kedua, masih bertahan.\n\nKau ada cuba tabiat baru tak?",
"Sarapan simple yang aku suka bila kelam-kabut:\n\nOat + pisang + susu. Masak 3 minit.\n\nKenyang sampai tengah hari, dan murah.\n\nKau sarapan apa pagi ni?",
"Soalan jujur.\n\nKau lagi suka beli online dari kedai yang ada review banyak, atau yang harga paling murah?\n\nA) Review\nB) Murah\nC) Tengok dua-dua\nD) Yang kawan recommend",
"Satu kesilapan audience yang aku selalu nampak:\n\nPilih interest terlalu sempit. Contoh: perempuan, 25-30, minat skincare, duduk Shah Alam.\n\nAudience kecik sangat, kos naik, ads cepat penat.\n\nMula luas sikit. Biar creative yang tapis orang.\n\nNak belajar setup asas ads dengan betul? Panduan 'Setup Meta Ads Dari Kosong' (RM49). "+L,
"Malam Selasa. Penat? Rehat. Esok sambung 🌙",
# Rab 6
"Pagi Rabu 🌤️\n\nTengah minggu dah. Kau on track dengan plan minggu ni ke dah lari sikit?",
"3 saat pertama video ads kau paling penting.\n\nJangan mula dengan logo. Jangan mula dengan 'Assalamualaikum semua'.\n\nMula dengan masalah customer. Contoh: 'Rambut gugur lepas bersalin?'\n\nOrang berhenti scroll bila nampak diri dorang.\n\nNak tahu cara setup ads tu dari kosong? PM aku \"META\", aku bagi detail panduan aku.",
"Isu semasa sikit. Harga barang dapur sekarang, kau rasa naik ke sama je dengan bulan lepas?\n\nKomen harga satu barang yang kau perasan naik 👇",
"Workout untuk orang yang duduk depan laptop lama:\n\nTiap sejam, bangun 2 minit. Regangkan leher, bahu, pinggang. Jalan pergi ambil air.\n\nNampak remeh. Tapi belakang kau akan berterima kasih.",
"Ok satu benda malam ni.\n\nKalau kau owner bisnes dan takde masa nak urus ads sendiri, DM aku 'ADS'.\n\nAku tengok page kau dulu, free. Kalau tak sesuai, aku bagitau terus.\n\nSelamat malam geng 🌙",
# Kha 7
"Pagi Khamis 😊\n\nEsok dah Jumaat. Minggu pertama 2027 laju betul.\n\nKau rasa minggu ni produktif ke tak?",
"Penat bayar orang setiap kali nak setup ads?\n\nAku tulis panduan 'Setup Meta Ads Dari Kosong' untuk owner yang nak buat sendiri.\n\nDalam tu: buka business portfolio, akaun iklan, cara bayar, pasang pixel, sampai iklan WhatsApp pertama live. Step by step, siap gambar.\n\nRM49.\n"+L,
"Soalan petang.\n\nKau kerja lagi fokus pagi atau malam?\n\nA) Pagi, lepas Subuh\nB) Tengah hari\nC) Malam, bila semua dah tidur\nD) Bila deadline esok 😂",
"Tips sales untuk bisnes kecik:\n\nLetak harga dalam post.\n\nRamai sorok harga sebab takut orang lari. Hakikatnya, orang yang tak nampak harga lagi senang lari.\n\nYang PM lepas nampak harga, tu yang betul-betul berminat.",
"Malam Khamis. Esok Jumaat 🤍\n\nJangan lupa Al-Kahfi. Selamat malam geng.",
# Jum 8
"Jumaat yang barakah 🤍\n\nMinggu pertama tahun ni hampir habis. Terima kasih diri sendiri sebab dah cuba.\n\nApa satu benda kau bangga minggu ni?",
"Satu tabiat buruk masa run ads:\n\nEdit ads hari-hari.\n\nTukar bajet, tukar gambar, tukar audience setiap hari, Facebook tak sempat belajar.\n\nBiar ads jalan 3 hingga 5 hari dulu, baru nilai.\n\nNak faham asas setup supaya tak kelam-kabut lepas launch? PM aku \"META\".",
"Lepas solat Jumaat, makan apa?\n\nA) Nasi kandar\nB) Nasi campur\nC) Mee rebus\nD) Balik rumah, makan masakan mak 🤤",
"Pasal minum, satu tip ringkas:\n\nBawa botol air ke mana-mana.\n\nBila botol ada depan mata, kau minum. Bila takde, kau lupa sampai petang.\n\nSenang, tapi jalan.",
"Malam Jumaat. Hujung minggu dah sampai 🙌\n\nPlan apa esok? Rehat atau keluar?",
]
assert len(P)==len(SLOTS)==35,(len(P),len(SLOTS))
bad=re.compile(r"\b(hang|takdak|ja|habaq|depa|sapa|tidoq|tertidoq)\b",re.I)
for i,c in enumerate(P):
    assert not bad.search(c),(i,bad.search(c).group())
    assert len(c)<500,(i,len(c))
    assert not re.search(r"\bBM\b|Bahasa Melayu",c),i
    assert not re.search(r"a9811ba2951c\.",c),i
for d in DAYS:
    n=sum('Setup Meta Ads Dari Kosong' in P[i] or 'META' in P[i] for i,(dd,_) in enumerate(SLOTS) if dd==d)
    assert n>=1,(d,n)
if __name__=="__main__":
    path=sys.argv[1]; posts=json.load(open(path))
    ids={x['id'] for x in posts}
    for i,((d,t),c) in enumerate(zip(SLOTS,P)):
        pid=f"th-{START+i}"; assert pid not in ids,pid
        posts.append({"id":pid,"publish_at":f"{d}T{t}:00+08:00","platforms":["threads"],"images":[],"caption":c,"hashtags_threads":[]})
    json.dump(posts,open(path,"w"),ensure_ascii=False,indent=2)
    print("added",len(P))
