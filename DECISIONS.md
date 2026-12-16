# Qərar jurnalı

Tələbə ID: 2026201204 · Domen: kitabxana

## Qərar 1: Fakt cədvəlinin dənəvərliyi

**Qərar:** `fact_loan`-un bir sətri = bir oxucunun bir filialda, müəyyən
tarixdə bir kitabı götürməsi (miqdarı ilə). Hər sətir `events` faylındakı
bir `event_id`-yə uyğundur (25 000 sətir).

**Rədd edilən alternativ:** günlük və ya aylıq aqreqat (məsələn, filial və
gün üzrə cəm).

**Səbəb:** Aqreqat saxlasaydıq, hansı oxucunun hansı kitabı götürdüyünü
itirərdik. Bu isə 5b (ayın top kitabları), 5d (heç götürülməmiş kitablar)
və 5e (oxucunun versiyasına görə gəlir) sorğularını mümkünsüz edərdi.
Atomar dənəvərlikdən istənilən aqreqat sonradan hesablana bilər, əksinə isə
mümkün deyil.

## Qərar 2: Surroqat açar (person_key)

**Qərar:** `dim_person`-da biznes açarı `person_id` ilə yanaşı, ayrıca
surroqat açar `person_key` istifadə olunur. Fakt cədvəli `person_key`-ə
bağlanır.

**Rədd edilən alternativ:** `person_id`-ni birbaşa əsas açar etmək.

**Səbəb:** SCD 2-də eyni oxucunun bir neçə versiyası olur (məsələn,
oxucu 180-in 3 versiyası var), `person_id` isə hamısında eynidir. Əsas açar
unikal olmalıdır və fakt sətri götürmə vaxtı qüvvədə olan konkret versiyaya
bağlanmalıdır. Surroqat açar hər versiyaya ayrıca identifikator verir.
Bundan əlavə, biznes açarı mənbə sistemdən asılıdır, surroqat açar isə
anbarın öz nəzarətindədir.

## Qərar 3: SCD tipi (dim_person)

**Qərar:** Oxucunun filialı və planı SCD tip 2 ilə saxlanılır: hər
dəyişiklikdə köhnə sətir bağlanır (`valid_to`, `is_current = FALSE`), yeni
sətir əlavə olunur. 800 oxucu və 44 dəyişiklikdən 844 versiya yarandı.

**Rədd edilən alternativ:** SCD tip 1 (köhnə dəyərin üzərinə yazmaq).

**Səbəb:** Tip 1 tarixçəni silir, ona görə dəyişiklikdən əvvəlki götürmələr
yeni filialın hesabına düşür. 5e nəticəsi bunu göstərdi: Binəqədi SCD 2-də
440 791.22, SCD 1-də 436 428.65 (fərq 4 362.57). Ümumi gəlir eynidir,
yalnız bölgü dəyişir. Maliyyə və tarixi hesabat üçün "o vaxt nə baş verib"
sualına SCD 2 cavab verir.

**Qeyd:** 44 dəyişikliyin 4-ündə yeni filial və plan əvvəlkilə eyni idi
(generatorun təsadüfi seçimi). Mənbə data belə olduğu üçün bunları
saxladıq, nəticələrə təsiri yoxdur.

## Qərar 4: Cari versiya üçün valid_to = 9999-12-31

**Qərar:** Cari versiyanın `valid_to` dəyəri NULL deyil, `9999-12-31`-dir.

**Rədd edilən alternativ:** `valid_to IS NULL`.

**Səbəb:** `d.full_date BETWEEN v.valid_from AND v.valid_to` birləşməsi
cari versiya üçün də eyni şəkildə işləyir, NULL üçün əlavə `OR` şərti
lazım olardı. Həmçinin `valid_to` sütununa NOT NULL qoymaq mümkün oldu.

## Qərar 5: Verilənlər bazası (DuckDB)

**Qərar:** PostgreSQL əvəzinə DuckDB seçildi.

**Rədd edilən alternativ:** PostgreSQL.

**Səbəb:** PostgreSQL-də `postgres` istifadəçisinin parolu ilə bağlı giriş
problemi yarandı. DuckDB-də server və parol yoxdur, baza bir fayldır, analitik
sorğular üçün uyğundur. Çatışmazlıq: DuckDB indeksli və xarici açarlı
sətirlərin UPDATE-ində məhdudiyyət qoyur. Buna görə `scd2.py`-də faktları
müvəqqəti `fact_backup`-a köçürüb SCD-dən sonra düzgün versiya açarı ilə
geri yükləyirik.

## Qərar 6: Top-3 üçün RANK

**Qərar:** 5b-də `RANK` istifadə olunur.

**Rədd edilən alternativ:** `DENSE_RANK`.

**Səbəb:** `RANK` "top-3" siyahısını 3 kitaba yaxın saxlayır, `DENSE_RANK`
isə bərabərlik çox olanda siyahını uzada bilər (aylıq miqdarlar kiçikdir,
35-47 arası). Dəyişmək lazım olsa, `RANK()` → `DENSE_RANK()` və `rnk` →
`drnk` kifayətdir.