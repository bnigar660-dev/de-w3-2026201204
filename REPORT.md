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