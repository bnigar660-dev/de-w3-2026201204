# Həftə 3 — Hesabat

Tələbə ID: 2026201204 · Qrup: M656a2 · Domen: kitabxana

## 1. Domenin təhlili

Kitabxana şəbəkəsinin 3 filialı var: Binəqədi, Nəsimi və Xətai. Oxucu
qeydiyyatdan keçərək bir filiala və plana (standart və ya premium)
bağlanır. Oxucu kitab götürdükdə hər götürmə ayrıca hadisə kimi qeyd olunur:
kim, hansı kitabı, hansı filialda, nə vaxt və neçə ədəd götürüb.
Oxucunun filialı və planı zamanla dəyişə bilər, buna görə tarixçə saxlanılır.
Gəlir götürülən miqdarın kitabın qiymətinə vurulması ilə hesablanır.

**Dənəvərlik:** Fakt cədvəlinin bir sətri = bir oxucunun bir filialda, müəyyən
bir tarixdə bir kitabı götürməsi (miqdarı ilə birlikdə).
## 3. Yükləmə

Data Python və SQLAlchemy ilə (`load.py`) DuckDB-yə yüklənib. Bütün
INSERT sorğuları parametrlidir. `dim_date` bir `INSERT ... SELECT` ilə
`range` funksiyası vasitəsilə 2026-cı il üçün doldurulub.

| Cədvəl | Sətir sayı |
|---|---|
| dim_date | 365 |
| dim_branch | 3 |
| dim_item | 300 |
| dim_person | 800 |
| fact_loan | 25 000 |
## 5b. Hər ayın top-3 kitabı

Reytinq üçün RANK seçilib. Bərabərlik olduqda eyni yer verilir, amma
növbəti nömrə atlanır, buna görə "top-3" siyahısı 3 kitaba yaxın qalır.
DENSE_RANK isə bərabərlik çox olan aylarda siyahını uzadırdı.

## 5d. Heç vaxt götürülməmiş kitablar

Anti-join (`LEFT JOIN ... WHERE f.loan_key IS NULL`) 0 sətir qaytardı.
Yoxlama: `COUNT(DISTINCT item_key)` fact_loan-da 300-dür, yəni bütün
300 kitab ən azı bir dəfə götürülüb. Eyni nəticəni `NOT EXISTS` ilə də
almaq olar.

## 5e. SCD 1 və SCD 2 niyə fərqli rəqəm verir?

Filial üzrə gəlir SCD 2 ilə hesablananda hər götürmə, götürmə tarixində
oxucunun üzv olduğu filialın hesabına yazılır. SCD 1 ilə hesablananda isə
oxucunun yalnız cari filialı götürülür, buna görə dəyişikliyə qədərki
götürmələr də yeni filialın hesabına düşür. Ümumi gəlir eynidir (fərqlərin
cəmi 0-dır), yalnız filiallar arasında bölgü dəyişir: Binəqədi +4362.57
(1.00%), Nəsimi -4847.47 (-0.98%), Xətai +484.90 (0.12%).

Maliyyə direktoru və tarixi hesabat üçün SCD 2 düzgündür, çünki gəlir həmin
dövrdə həmin filialın idi. Filial müdiri üçün isə SCD 1 faydalıdır, çünki
bu gün onun filialına aid oxucu bazasının ümumi gəlirini göstərir.
İndeksi olmayan dim_person.name sütununda `WHERE name = 'oxucu_21'`
axtarışı: indeksdən əvvəl Sequential Scan, 0.0027s; indeksdən sonra
Index Scan, 0.0031s. Plan dəyişdi, amma 844 sətirlik cədvəldə vaxt fərqi
ölçü xətası daxilindədir (indeksli variant hətta bir qədər yavaş çıxdı).
İndeksin faydası böyük cədvəllərdə və seçici süzgəcdə görünür.

## 6. SQL injection

`injection_demo.py` yalnız lokal test bazasında (read_only) filial adı ilə
axtarış funksiyasının iki variantını göstərir.

| Giriş | Sətir birləşdirmə | Parametrli sorğu |
|---|---|---|
| `Xətai` | 248 | 248 |
| `x' OR '1'='1` | 800 | 0 |

Sətir birləşdirmədə giriş SQL kodunun bir hissəsinə çevrilir və `OR '1'='1'`
filial süzgəcini ləğv edir, bütün 800 cari oxucu qayıdır. Parametrli
sorğuda giriş yalnız dəyər kimi ötürülür, ona görə eyni giriş 0 sətir qaytarır.
## 7. Maraqlı məsləhətlər

- **`range` ilə `dim_date`:** DuckDB-nin `range(DATE ..., INTERVAL 1 DAY)`
  funksiyası ilə 365 tarixi dövrsüz, bir `INSERT ... SELECT` ilə yaratdım.
- **Mermaid `erDiagram`:** əl ilə çəkdiyim sxemi `schema.md`-də kodla da
  yazdım, beləcə sxem Git-də versiyalanır və GitHub-da diaqram kimi görünür.