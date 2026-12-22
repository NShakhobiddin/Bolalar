# Bola vazni, boʻyi va bosh aylanasi: qaysi raqamlar va qanday koʻrsatish

Sana: 2026-12-22. Holat: qoralama, pediatr koʻrmagan.

## Qisqa xulosa

- Raqamlar JSST (WHO) jadvallaridan olinadi: 0–60 oy uchun 2006–2007 standartlari, 61-oydan 2007-yil maʼlumotnomasi. Boshqa jadval kerak emas.
- Oraliq: −2 dan +2 standart ogʻishgacha (z-ball). JSST oʻquv kursiga koʻra, meʼyorida oʻsayotgan bola odatda shu oraliqda boʻladi.
- Uch oʻlcham olinadi: vazn, boʻy, bosh aylanasi (2 yoshgacha).
- Bitta raqamdan koʻra oʻsish yoʻnalishi muhim. Shuning uchun ilova oraliqni koʻrsatadi, bolaga baho bermaydi.

## 1. Nega JSST

- Standartlar olti mamlakatda, sogʻlom sharoitda oʻsgan bolalar oʻlchovidan tuzilgan va etnik guruhi, oilaviy sharoiti va ovqatlanish turidan qatʼi nazar qoʻllanadi [1].
- 5 yoshdan keyin JSST 2007-yil maʼlumotnomasini beradi. U 5 yoshda standart bilan silliq ulanadigan qilib tuzilgan [2]. Vazn jadvali 10 yoshda tugaydi, bizga 107 oygacha kerak.
- Oʻzbekiston: Sogʻliqni saqlash vazirligi va UNICEF ning 2017-yilgi ovqatlanish tadqiqoti JSST standartlaridan foydalangan [7]. Vazirlikning 2007-yil 30-martdagi 145-buyrugʻi haqida faqat qidiruv natijasini koʻrdim, hujjatning oʻzi bu muhitdan ochilmadi. Buni pediatr yoki egasi tasdiqlashi kerak.

## 2. Oraliq nimani bildiradi

- JSST oʻquv kursi: vaqt davomidagi yoʻnalishga qaraladi. Oʻsish chizigʻi toʻxtab qolsa, keskin oʻzgarsa yoki z-chiziqlarni kesib oʻtsa, eʼtibor kerak [3].
- Shu kurs bolaning sogʻligʻi va ota-onaning boʻyini ham hisobga olishni aytadi. Vazn yuqori boʻlsa, uni boʻyga nisbatan baholash toʻgʻriroq.
- AAP: foiz (persentil) maktab bahosi emas, bir necha oʻlchov bitta nuqtadan foydaliroq [4].
- Kanada qoʻllanmasi: oʻrtacha qiymat har bir bola uchun maqsad emas [5].

## 3. Bosh aylanasi: alohida ehtiyot

- 55 mamlakat yoki etnik guruh maʼlumotlari sharhida boʻy oʻrtachasi odatda JSST oʻrtachasidan 0,5 SD ichida chiqqan. Bosh oʻlchami esa koʻp guruhda 0,5–1 SD yuqori boʻlgan. Mualliflar bitta xalqaro bosh standarti notoʻgʻri tashxisga olib kelishi mumkin, deydi [6].
- Shuning uchun «Batafsil»da bu oraliq taxminiy ekani yozilgan. U 2 yoshgacha koʻrsatiladi, chunki kuzatuv shu yoshgacha tavsiya qilinadi [4, 5].

## 4. Oʻlchash qoidalari

- Boʻy 2 yoshgacha yotqizib, keyin tik oʻlchanadi. Tik oʻlchov taxminan 0,7 sm kam chiqadi [3]. Jadval ham 24-oyda shunday almashadi, shuning uchun qator bir oz sakraydi.
- Chaqaloq yechintirib, katta bola yengil kiyimda tortiladi. Uy tarozisi aniq boʻlmasligi mumkin [3].
- Bosh aylanasi qoshdan sal yuqorida, quloqlar ustidan va ensaning eng chiqqan joyidan oʻlchanadi [5].
- Muddatidan oldin tugʻilgan bolada toʻgʻrilangan yosh ishlatiladi, 24 yoki 36 oygacha [5].

## 5. Onaga qanday koʻrsatish

- AQShda oʻtkazilgan soʻrovda ota-onalarning 56 foizi «persentil» soʻzining maʼnosini toʻgʻri belgilagan [8].
- Boshqa sharhda oʻsish grafigini tushunmaydigan ona va parvarishlovchilar ulushi uchdan birdan toʻrtdan uchgacha boʻlgan [9].
- Grafik koʻrinishi tushunishga kuchli taʼsir qiladi [10].

Qaror: persentil va grafik yoʻq. Oddiy oraliq beriladi: «7,4–12,1 kg».

## 6. Nima kiritilmadi

| Oʻlcham | Sabab |
|---|---|
| Yelka (bilak) aylanasi | Ovqat yetishmasligini aniqlash uchun, uyda kerak emas |
| Koʻkrak aylanasi | JSST standarti yoʻq |
| Tana vazni indeksi (BMI) | Hisoblash va talqin kerak, uni shifokor qiladi |
| Bolaning oʻz oʻlchovini kiritish | Soʻralmagan, alohida mahsulot qarori |

## 7. Raqamlar qanday tekshirildi

1. JSST ning rasmiy xlsx jadvallari yuklandi, qoʻlda bitta raqam ham yozilmadi (`skriptlar/olchamlar.py`).
2. Har qiymat jadvaldagi L, M, S formulasi bilan qayta hisoblandi: eng katta farq 0,0505, yaʼni faqat yaxlitlash.
3. Mustaqil nusxalar bilan solishtirildi: 0–60 oy va 0–13 hafta `pygrowup` jadvallari bilan (1134 qiymat), 61–107 oy JSST ning PDF jadvallari bilan (564 qiymat). Farq yoʻq.
4. Bitta joyda raqam kamayadi: qizlarda vaznning yuqori chegarasi 60-oyda 24,9, 61-oyda 24,8 kg. Bu xato emas, 2006-yil standartidan 2007-yil maʼlumotnomasiga oʻtish.

## 8. Ochiq savollar

- **Litsenziya.** JSST jadvallari notijoriy foydalanish uchun manba koʻrsatilib ishlatiladi. Ilova pullik boʻlsa yoki reklama qoʻyilsa, JSST ruxsati kerak. JSST logotipi ishlatilmaydi.
- **Pediatr koʻradigan joylar:** «Shifokorga qachon?» matni, bosh aylanasi izohi, muddatidan oldin tugʻilgan bola jumlasi, 145-buyruq.

## Manbalar

1. WHO Child Growth Standards: https://www.who.int/tools/child-growth-standards; WHO MGRS Group 2006, https://doi.org/10.1111/j.1651-2227.2006.tb02378.x (PubMed: PMID 16817681). Bazada S160.
2. de Onis va hamk. 2007, https://doi.org/10.2471/BLT.07.043497 (PubMed: PMID 18026621). Bazada S161.
3. WHO Training Course on Child Growth Assessment, 2008, B va C modullar: https://iris.who.int/handle/10665/43601. Bazada S162.
4. AAP HealthyChildren, Understanding Growth Charts: https://www.healthychildren.org/English/health-issues/conditions/Glands-Growth-Disorders/Pages/growth-charts-by-the-numbers.aspx. Bazada S163.
5. Dietitians of Canada, Canadian Paediatric Society va hamk. 2010, https://doi.org/10.1093/pch/15.2.84 (PubMed: PMID 21286296). Bazada S164.
6. Natale va Rajagopalan 2014, https://doi.org/10.1136/bmjopen-2013-003735 (PubMed: PMID 24401723). Bazada S165.
7. UNICEF Oʻzbekiston, ovqatlanish tadqiqoti hisoboti, 2019: https://www.unicef.org/uzbekistan/media/2061/file/
8. Ben-Joseph va hamk. 2009, https://doi.org/10.1542/peds.2008-0797 (PubMed: PMID 19786446).
9. Roberfroid va hamk. 2007, https://doi.org/10.1111/j.1365-3156.2007.01890.x (PubMed: PMID 17875018).
10. Senanayake va hamk. 1997, https://doi.org/10.1136/adc.76.4.359 (PubMed: PMID 9166033).
