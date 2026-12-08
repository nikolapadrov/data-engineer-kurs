# Planiranje Medallion arhitekture

```
dnevni CSV fajlovi (volume)
        │
        ▼
BRONZE   sirovo, kako je stiglo            100.400 redova
        │  čišćenje po pravilima
        ▼
SILVER   očišćeno, svaka dostava 1×        96.700 redova
        │  grupisanje za posao
        ▼
GOLD     poslovne tabele                   npr. dostave_po_danu
        │
        ▼
izveštaji, dashboard, analitičari

```

---

## 1. Bronze sloj (sirovi podaci - raw)

### Izvori podataka

Izvor podataka su dnevni CSV fajlovi dostava 
- volume / sirovi_fajlovi / dnevno (fajl po danu)
- šifrarnici: kurirske službe i zone dostave

### Dodatne kolone pri učitavanju

`izvorni_fajl` ( _metadata.file_name ) - znamo iz kog fajla je red stigao;
`ucitano_u` ( current_timestamp() ) - znamo kada je red učitan, korisno kod  logovanja ponovnih učitavanja;

### Karakteristike:
- Podaci ostaju onakvi kakvi su stigli - ništa se ne briše, ne popravlja i ne menja im se tip.
- Greške, duplikati, negativne cene itd. namerno ostaju, da bi original uvek bio sačuvan.

---

## 2. Silver sloj (refined)

Silver je sloj kome verujemo: jedan red - jedna ispravna dostava.

Definicija pravila čišćenja i transformacije podataka:
- Bez duplikata svaki `delivery_id` tačno jednom
- Cena nije negativna `delivery_fee >= 0` 
- Predaja nije pre preuzimanja `dropoff_datetime >= pickup_datetime` 
- Broj paketa `package_count` nije prazan niti 0 
- Pređeni put `delivery_distance > 0`

Posle svih pravila od 100.400 sirovih redova ostaje 96.700 dostava.

### Transformacije

U bronze sloju su sve kolone string.
U silver sloju:
  - `pickup_datetime`, `dropoff_datetime` -- timestamp
  - `delivery_fee`, `handling_fee`, `extra_fee`, `order_value`, `delivery_distance` -- decimal/double
  - `package_count`, `courier_id`, `pickup_location_id`, `dropoff_location_id` -- integer

Silver se puni inkrementalno `MERGE`-om iz bronze sloja po ključu `delivery_id`.
Izvor se prethodno deduplicira ( SELECT DISTINCT ).
Punjenje je `idempotentno` - ponovno pokretanje za isti dan ne menja broj redova.

---

## 3. Gold sloj (modeled)

Gold tabele se prave iz silver sloja, nikad direktno iz bronze (da duplikati i
neispravni redovi ne uđu u izveštaje). 
Pošto su male, prave se od nule (`CREATE OR REPLACE TABLE ... AS SELECT`), što ih čini `idempotentnim`.

#### Gold tabela 1: `dostave_po_danu`

Koliko dostava i koliko prometa imamo svakog dana, i koji su dani u nedelji najprometniji?
Granularnost: jedan red = jedan dan (januar 2024 = 31 red). Pitanje je `koliko dnevno`, pa je dan najmanja jedinica koja nam treba.

Dostave po danu - sadržaj:
- `dan` datum preuzimanja ( date(pickup_datetime) )
- `broj_dostava` broj dostava tog dana
- `ukupna_vrednost` zbir `order_value` tog dana (din)
- `prosecno_trajanje_min` prosečno trajanje dostave tog dana

#### Gold tabela 2: `dostave_po_regionu`

Koja kurirska služba kasni više i da li je tako u svakom regionu?
Granularnost: jedan red = jedan region i jedna kurirska služba (npr. 5 regiona × 2 službe = 10 redova). Pitanje poredi službe unutar svakog regiona, pa su nam potrebne obe
dimenzije zajedno.

Dostave po regionu - sadržaj:
- `region` region magacina (iz `zone_dostave`, preko `pickup_location_id`)
- `sluzba` naziv kurirske službe (iz `kurirske_sluzbe`)
- `broj_dostava` broj dostava
- `prosecno_trajanje_min` prosečno trajanje, na jednu decimalu
- `procenat_kasnih` procenat dostava koje traju duže od `obecano_vreme_min`

---


