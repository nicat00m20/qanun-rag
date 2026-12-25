# qanun-rag

> Bu sistem hüquqi məsləhət vermir.

## Problem
İşçi və işəgötürən gündəlik dildə sual verir, amma Əmək Məcəlləsində
lazımi maddəni tapmaqda çətinlik çəkir.

## Giriş və çıxış
- Giriş: Azərbaycan dilində mətn sualı
- Çıxış: cavab, maddə nömrəsi, mənbənin tarixi
- Bazada cavab yoxdursa: "tapılmadı"

## Uğur meyarları (ilkin hədəf, baseline-dan sonra dəqiqləşəcək)
| Mərhələ | Metrika | Hədəf |
|---|---|---|
| Axtarış | Recall@5 | >= 0.85 |
| Axtarış | MRR | >= 0.70 |
| Cavab | Maddəyə sadiqlik | >= 0.90 |
| İmtina | Cavabsız suallarda "tapılmadı" | >= 0.80 |

## Əhatədən kənar
Digər qanunlar, hüquqi məsləhət, sənəd hazırlamaq, şəkil və video.

## Əsas risklər
Yanlış maddə, buraxılmış istisna, köhnəlmiş redaksiya.
- Əmək Məcəlləsinin əlavələri hələ bazada deyil.

## Axtarış nəticələri (40 sual)
| Sistem | Recall@5 | MRR |
|---|---|---|
| BM25 (4 hərflik prefiks) | 0.65 | 0.45 |
| multilingual-e5-base | 0.55 | 0.44 |
| Hibrid (RRF) | 0.75 | 0.55 |

Etiketlər pooling ilə yoxlanılıb, hüquqşünas tərəfindən təsdiqlənməyib.
Dəst kiçikdir, rəqəmlər ilkindir.
