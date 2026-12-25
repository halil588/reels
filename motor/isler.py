import json
H="#halilibrahimalsancak #arabesk #damar"
J=[("12-27-1000","omuzumda-yarim-kalmis-dualar","dualar","Omuzumda Yarım Kalmış Dualar","Kime değer verdiysem kimse vermiyor… 🌊\nİçinde fırtına kopup da kimseye belli etmeyenlere.\n\n{b} · Halil İbrahim Alsancak\nPerişan hâlini en son kim fark etti? 👇","#omuzumdayarımkalmışdualar "+H+" #yalnızlık #şarkı"),
("12-27-1400","yaralarima-basma","basma","Yaralarıma Basma","Yaralarıma basma, içim hâlâ kanıyor… 🔥\nAdımız keder olsa da eğilmedik zamana.\n\n{b} · Halil İbrahim Alsancak\nHâlâ ayakta olanlar buraya bir 🔥 bıraksın 👇","#yaralarımabasma "+H+" #rap #şarkı"),
("12-28-1000","ben-savastim-hep-kendimle","savas","Ben Savaştım Hep Kendimle","En büyük savaşı kendinle mi verdin? 🪞\nBir ben vardım, bir de geceler.\n\n{b} · Halil İbrahim Alsancak\nSen en çok neyle savaştın? 👇","#bensavaştımhepkendimle "+H+" #yalnızlık #şarkı"),
("12-28-1400","senden-vazgecmem","vazgecmem","Senden Vazgeçmem","Son nefesimde bile senden vazgeçmem… 🌹\nBütün dünya karşıma dikilip dursa, yeminim var benim.\n\n{b} · Halil İbrahim Alsancak\nVazgeçemediğin kişiyi etiketle 👇","#sendenvazgeçmem "+H+" #aşk #şarkı"),
("12-29-1000","gozumde-yas","gozumde","Gözümde Yaş","Sırtımda bin yıllık dert küfesi var… 🥀\nKime elini uzatsa uçurum bulanlara.\n\n{b} · Halil İbrahim Alsancak\nSenin küfende en ağır yük ne? 👇","#gözümdeyaş "+H+" #dert #şarkı"),
("12-29-1400","sen-beni-arayacaksin","arayacak","Sen Beni Arayacaksın","Bir gün sen beni arayacaksın. Ama artık çok geç… ☎️\n\n{b} · Halil İbrahim Alsancak\nSence giden bir gün pişman olur mu? 👇","#senbeniarayacaksın "+H+" #ayrılık #şarkı"),
("12-30-1000","ana-baba","anababa","Ana Baba","Annem, doyamadım senin yüzüne… 🤍\nAnnesini, babasını özleyen herkes için.\n\n{b} · Halil İbrahim Alsancak\nHayattalarsa bugün arayın. Değillerse bir Fatiha okuyalım 🤲","#anababa "+H+" #anne #baba #hasret #şarkı"),
("12-30-1400","birakip-gittin","birakip","Bırakıp Gittin","Beni sensizliğe atmadın mı? 💔\nBırakıp gidenlere, geride kalanlardan.\n\n{b} · Halil İbrahim Alsancak\nGiden mi haklı, kalan mı? 👇","#bırakıpgittin "+H+" #ayrılık #şarkı")]
if __name__=='__main__':
    for a,s,k,b,p,h in J:
        i=f"2026-{a}-{s}";m=a[-4:]
        json.dump({"id":i,"tur":"sarki","durum":"onaylandi","kontrol":"tamam","baslik":b,"dal":"sarkilar","yayin":f"2026-{a[:5]}T{m[:2]}:{m[2:]}","paylasim":p.format(b=b)+"\n\n"+h},open(f"/home/claude/reels/isler/{i}.json","w"),ensure_ascii=False,indent=1)
