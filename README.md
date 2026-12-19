# Ethical Hackerlik San’ati — 12 oylik o‘quv qo‘llanma

**Til:** o‘zbekcha  
**Nashr:** Tuzatilgan nashr 1.1 (2026) — **tahririy ko‘rib chiqish talab qilinadi**  
**Hajm:** 320 sahifa, A4  
**Dastur:** 12 oy / 48 hafta, nazariya va amaliyot uchun ajratilgan sahifalar soni teng

## Qo‘llanma

[**PDF: Ethical Hackerlik San’ati — 320 bet**](./Ethical_Hackerlik_Sanati_320_Bet_TUZATILGAN_2026.pdf)

O‘quv materialida Kali Linux, TCP/IP, Nmap, Wireshark, web va API xavfsizligi, Windows/Active Directory, cloud, zararli dasturlarni xavfsiz tahlil qilish, ransomwarega qarshi himoya, SOC/DFIR va amaliy hisobot mavzulari yoritiladi.

## O‘quv dasturi

| Oy | Mavzu | PDF sahifalari |
| --- | --- | --- |
| 1 | Linux va tarmoq asoslari | 9–32 |
| 2 | Nmap, Wireshark, paket tahlili | 33–56 |
| 3 | Pentest metodologiyasi va OSINT | 57–80 |
| 4 | HTTP, autentifikatsiya, web xavfsizligi | 81–104 |
| 5 | Secure coding, API xavfsizligi | 105–128 |
| 6 | Windows, Active Directory, identifikatsiya | 129–152 |
| 7 | Linux hardening, konteyner, cloud | 153–176 |
| 8 | Malware anatomiyasi va reverse engineering | 177–200 |
| 9 | Ransomware, worm, virus, recovery | 201–224 |
| 10 | SOC, SIEM, XDR, detection | 225–248 |
| 11 | Digital forensics va threat intelligence | 249–272 |
| 12 | Professional faoliyat va portfel | 273–296 |

## Holati va sifat nazorati

Bu **tahrir qilinayotgan o‘quv nashri**. PDF haqiqatan 320 sahifadan iborat, ammo 320 sahifa = mukammal 320 sahifalik darslik degani emas. Takrorlangan shablonlar, tahririy qoldiqlar va ayrim mavzuga mos kelmaydigan izohlar mavjud. Batafsil kuzatuvlar: [REVIEW.md](./REVIEW.md).

Hozircha xatolarni ko‘rib chiqmasdan 'professional darajada tekshirilgan' yoki 'to‘liq validatsiyadan o‘tgan' deb taqdim etmang.

## Etik foydalanish

Topshiriqlar faqat shaxsiy/izolyatsiyalangan laboratoriyalar va aniq ruxsat berilgan tizimlarda ishlatilishi kerak. Kitob uchinchi tomon tizimlarini izdan chiqarish yoki zararli dasturlarni tarqatish uchun ruxsat bermaydi.

## Huquqlar

**Litsenziya hali tanlanmagan.** Kitobga ochiq litsenziya avtomatik berilmagan. Uchinchi tomon manbalarining huquqlarini hurmat qiling. Nashr muallifligi va ommaga tarqatish huquqlari yakuniy e’lon oldidan tasdiqlanishi lozim.

## Texnik tekshiruv

`SHA256SUMS.txt` fayldagi PDF nazorat yig‘indisini saqlaydi.

Python 3.11+ bilan repozitoriy ildizida tekshirish:

```bash
python verify_pdf.py
python -m unittest discover -s tests
```

`PDF_SHA256=PASS` faqat fayl baytlari e'lon qilingan nazorat yig‘indisiga mosligini bildiradi; PDF maʼlumotlari, litsenziya va darslik mazmunining tahririy QA holatini o‘zgartirmaydi. Nazorat yig‘indisi imzo emas.
