_s=['Bir de bana sor|kor gibi yandığımı','Gel de bana sor|nasıl sensiz kaldığımı','Sen de bana sor|bu aşkın ağırlığını','Omuzlarımda|nasıl taşıdığımı']
_a=['Sensiz yaşamayı|ben sana anlatamadım ki','Başkası beni|nasıl anlasın','Ben seni kendimden|bile saklamışken','Başka bir kalp','senin yerini|nasıl tamamlasın']
_z=['Sakladın kalan|bütün anıları','Yaşattın bana|tarifsiz acıları','Acımadan sildin|bugünü, yarınlarımı','Zaman, sen acımasız|bir zalimsin']
C={
'sizlarsa':dict(src='e4015d2c',t=(218.5,304.9),ad='Sızlarsa Kalbin',title=['SIZLARSA','KALBİN'],
 sc=[(218.5,232,'Shore',0),(232,245.1,'Climb',1),(245.1,258,'Room',None),(258,271.3,'Autumn',0),(271.3,284.6,'Photo','geri'),(284.6,304.9,'Hill',1)],
 L=[*zip([218.9,225.5,231.9,239.0,245.1,251.6,258.0,264.7],_s*2),(271.3,'Sızlarsa kalbin|bir gün aniden'),(277.2,'Eski günleri|hatırla yeniden'),(284.6,'Bir senden|vazgeçemedim'),(291.0,'bir de|sevginden'),(298,None)]),
'anlatamadim':dict(src='5c89625b',t=(298.7,379.0),ad='Ben Sana Anlatamadım',title=['BEN SANA','ANLATAMADIM'],g=[(.95,1.08),(1.06,.96),(1,1)],
 sc=[(298.7,310.8,'Autumn',0),(310.8,323.5,'Road',None),(323.5,337.4,'Train',None),(337.4,346.1,'Room',None),(346.1,359.9,'Shore',1),(359.9,379,'Hill',0)],
 L=[*zip([299.3,306.9,310.8,315.6,318.8],_a),(323.4,None),(326.9,'Git ama bil'),(330.7,'ben senden|vazgeçmedim'),(335.2,'sadece'),(337.6,'sensiz yaşamaya|mecbur kaldım'),(345,None),*zip([346.2,355.9,359.9,364.8,368.0],_a),(373.6,None)]),
'zaman':dict(src='6db87fda',t=(320.3,407.6),ad='Acımasızsın Zaman',title=['ACIMASIZSIN','ZAMAN'],g=[(1.12,.95),(1.02,1),(.97,1.02)],
 sc=[(320.3,336.5,'Clock',0),(336.5,346.9,'Photo',None),(346.9,359.7,'Autumn',0),(359.7,371.7,'Train',None),(371.7,385.4,'Climb',0),(385.4,407.6,'Clock',1)],
 L=[(320.8,'Şimdi soruyorum|sana zaman'),(325.2,'Bu kadar|can yakarken'),(327.8,'bu kadar hayat|söndürürken'),(330.4,'hiç mi yorulmadın'),(333.0,'hiç mi utanmadın?'),*zip([336.5,340.6,346.9,354.3],_z),(359.7,'Sen bütün umutları|öldüren bir katilsin'),*zip([366.6,371.7,378.4,385.4],_z),(393.0,'Zaman, bir parça da|bana bırak'),(397.5,'Aldın her şeyi'),(400.0,'çaldın, kopardın|hayatımdaki herkesi'),(405.2,None)]),
}

_f=['İçimde fırtına|dinmek bilmiyor','Perişan hâlimi|kimse görmüyor','Kime değer verdiysem|kimse vermiyor','Bu canım yanıyor,|kalbim kanıyor']
_y=['Yaralarıma basma|içim hâlâ kanıyor','Gidenlerin gölgesi|gençliğimi çalıyor','Hangi kapıyı çalsam|sessizlik karşılıyor','Bu kimsesizlik kader mi?|Kalbim soruyor']
_v=['Ben savaştım|hep kendimle','yenildim ben|kaderime','Bir ben vardım|bir de geceler','ikimiz de düştük|birbirimize','Ben sevdim|hem de körü körüne','inandım yanlış|ihtimallere','Şimdi adımı|rüzgâr bilir','ben unuttum|kimim, kime ne']
_g=['Sırtımda bin yıllık|dert küfesi var','Gözümde kurumuş|yaş lekesi var','Kime el uzatsam|uçurum olur','Bu canın zamana|sabıkası var']
_d=['Derdime dertler|katıp da','Sanki bir mezara|atıp da','Ateşler içinde beni|yakıp da','Sen beni|bırakıp','gitmedin mi|ağlatıp da?']
C.update({
'dualar':dict(src='9e14c562',t=(176.7,254.5),ad='Omuzumda Yarım Kalmış Dualar',title=['OMUZUMDA','YARIM KALMIŞ','DUALAR'],g=[(.97,1.03),(1.02,.98),(1,1)],
 sc=[(176.7,188.5,'Sokak',0),(188.5,195.3,'Photo',None),(195.3,207,'Cay',0),(207,221.4,'Ayna',0),(221.4,239.5,'Firtina',0),(239.5,254.5,'Hill',0)],
 L=[*zip([177.1,183.0,188.6],_f[1:]),(195.4,'Bir masada kaldı|yarım sözlerim'),(201.3,'Bir kalpte yer|bulmadı sevgim'),(207.1,'Ben eski hâlimi|özlerim'),(213.6,'Hayat, sen beni|sevip görmedin'),*zip([221.6,227.7,233.7,239.8],_f),(247.5,None)]),
'basma':dict(src='b69c46cf',t=(160.3,226.6),ad='Yaralarıma Basma',title=['YARALARIMA','BASMA'],
 sc=[(160.3,171.6,'Kul',0),(171.6,184.2,'Climb',1),(184.2,195.6,'Road',None),(195.6,206,'Gul',0),(206,226.6,'Yildiz',0)],
 L=[(160.5,'Sen küllerden doğarsın|ben hâlâ izlerindeyim'),(163.3,'Zaman bazen merhem değil|yarayı derinleştirir'),(166.1,'İnsan en çok sevdiğinden|sessizce vazgeçer bir bir'),(169.0,'Ama bak hâlâ ayaktayız|düşmedik hayata'),(171.7,'Adımız keder olsa da|eğilmedik zamana'),*zip([174.5,178.8,184.3,189.8],_y),*zip([195.7,200.7,206.1,211.6],_y),(218.5,None)]),
'savas':dict(src='265da960',t=(54.4,133.8),ad='Ben Savaştım Hep Kendimle',title=['BEN SAVAŞTIM','HEP KENDİMLE'],g=[(1.05,1),(1,1),(.98,1)],
 sc=[(54.4,66.4,'Ayna',0),(66.4,81.3,'Sokak',1),(81.3,94.3,'Shore',0),(94.3,106.4,'Clock',0),(106.4,118.8,'Firtina',0),(118.8,133.8,'Kul',0)],
 L=[(54.8,'Ne doğru bildiklerim|doğru çıktı'),(60.0,'ne de yanlışlarım|bana ders oldu'),(66.5,'Bir umut dedim|elimde kaldı'),(72.6,'Hayat dediğin|hep ters oldu'),*zip([81.4,84.7,87.8,91.1,94.3,97.0,100.3,103.2],_v),*zip([106.4,109.7,112.8,115.9,118.9,121.9,125.0,128.1],_v),(131.6,None)]),
'vazgecmem':dict(src='401075c7',t=(149.5,218.0),ad='Senden Vazgeçmem',title=['SENDEN','VAZGEÇMEM'],g=[(1,1.02),(1.04,.97),(.96,1.03)],
 sc=[(149.5,161.9,'Yildiz',0),(161.9,177.6,'Hill',1),(177.6,186.4,'Autumn',0),(186.4,198.8,'Gul',0),(198.8,218,'Shore',1)],
 L=[(149.9,'Güneş sönse|gökyüzü yere inse'),(156.4,'Ömür defterimde|son sayfa gelse'),(162.0,'son nefesimde bile'),(165.0,'senden vazgeçmem'),(169.6,None),(171.6,'Senden vazgeçmem'),(177.7,'gözlerin pusulam'),(180.5,'Sana çıkmıyorsa|eksiktir her duam'),(186.4,'Gönül sarayımda|sen varsın ey sevdam'),(192.6,'Hasretin kor olup|yaksa da'),(196.2,'senden vazgeçmem'),(198.8,'Bütün dünya karşıma|dikilip dursa'),(206.1,'yeminim var benim'),(209.1,'senden vazgeçmem'),(214.5,None)]),
'gozumde':dict(src='324be839',t=(193.2,254.0),ad='Gözümde Yaş',title=['GÖZÜMDE','YAŞ'],g=[(1.08,.94),(1.02,1),(.98,1.03)],
 sc=[(193.2,205,'Climb',1),(205,217.7,'Cay',0),(217.7,230.3,'Firtina',0),(230.3,241,'Sokak',0),(241,254,'Hill',0)],
 L=[*zip([193.5,199.3,205.1,211.4],_g),*zip([217.8,224.1,230.3,236.4],_g),(246.3,None)]),
'arayacak':dict(src='a97ade02',t=(203.8,271.9),ad='Sen Beni Arayacaksın',title=['SEN BENİ','ARAYACAKSIN'],
 sc=[(203.8,220.6,'Kulube',0),(220.6,233.5,'Room',None),(233.5,242.4,'Ayna',0),(242.4,251.2,'Photo','geri'),(251.2,271.9,'Kulube',1)],
 L=[(204.1,'Yıldızlar küsüp de|gök kararınca'),(210.2,'Vakit dolup da|zaman daralınca'),(218.6,None),(220.6,'Sen beni arayacaksın|o boş odada'),(224.2,'yankılanan her seste|her rüyada'),(227.3,'Kendi kendine kaldığın|o son anında'),(230.5,'artık çok geç|beni bulamayacaksın'),(233.6,'Sen beni arayacaksın|aynadaki yüzde'),(236.9,'eski bir şarkıda|o mahzun sözde'),(240.0,'Anılar canlanıp|sızlarken en derinde'),(243.4,'dön sen de geriye'),(245.3,'beni bulamayacaksın'),(248.3,'dön sen de geriye'),(251.3,'beni bulamayacaksın'),(256,None),(266.2,'Artık çok geç'),(269.0,None)]),
'anababa':dict(src='cbc3fe73',t=(145.9,229.7),ad='Ana Baba',title=['ANA','BABA'],
 sc=[(145.9,164.7,'Ev',0),(164.7,177.1,'Yildiz',1),(177.1,184.5,'Cay',0),(184.5,202.9,'Autumn',0),(202.9,215.5,'Room',None),(215.5,229.7,'Ev',2)],
 L=[(146.3,'Gözümün yaşıyla|andım ismini'),(152.3,'Cennetin kokusu|sinmiş üstüne'),(158.9,'Annem, doyamadım|senin yüzüne'),(164.8,'Hasretin yükü ağır|çöker üstüme'),(171.9,'Kavuştum her gece|rüyamda dizine'),(177.2,'Boş kaldı masada|her akşam yerin'),(184.6,'Babam, çınar gibi|gölgeni ararım'),(190.0,'Sancısı dinmiyor|içimde kederin'),(197.5,'Sana çıkan yolları|rüzgâra sorarım'),(202.9,'Evin her köşesi|kokunla dolu'),(209.1,'Annem, şefkatini|özlemle anarım'),(215.6,'Kapandı yüzüme|gurbetin yolu'),(223.4,'Söndü ışıklarım|sensiz yanarım'),(228.2,None)]),
'birakip':dict(src='2f1f0fea',t=(209.9,279.0),ad='Bırakıp Gittin',title=['BIRAKIP','GİTTİN'],g=[(.95,1.05),(1.03,.98),(1,1)],
 sc=[(209.9,219.3,'Gul',0),(219.3,231.5,'Road',None),(231.5,237.6,'Photo',None),(237.6,249.4,'Train',None),(249.4,261.6,'Kul',0),(261.6,279,'Hill',1)],
 L=[(210.2,'Beni sensizliğe|atmadın mı?'),(217.6,None),*zip([219.5,225.3,231.6,237.6,240.8],_d),*zip([244.4,249.4,255.7,261.7,264.8],_d),(271,None)]),
})
