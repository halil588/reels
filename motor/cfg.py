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
