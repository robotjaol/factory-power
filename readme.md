# ⚡ Kajian Komprehensif Sistem Kelistrikan Industri
### Pabrik Pengolahan Batu Bara & Minyak Bumi

> **Dokumen teknis indikatif** untuk perencanaan awal (pre-FEED) sistem kelistrikan fasilitas pengolahan energi fosil skala menengah. Semua angka bersifat estimasi berdasarkan standar industri — engineering detail oleh konsultan berlisensi wajib dilakukan sebelum implementasi.

---

## 📋 Informasi Dokumen

| Atribut | Detail |
|---|---|
|
| **Bahasa** | Indonesia |
| **Baseline Fasilitas** | Refinery minyak bumi — 20.000 BOPD (skala menengah) |
| **Total Halaman** | ±30 halaman (11 bab + tabel & diagram) |
| **Standar Utama** | IEC series, SNI 0225 / PUIL 2011, Permen ESDM |

---

## 🗺️ Daftar Isi

```
1.  Pendahuluan & Dasar Perencanaan
2.  Analisis Beban & Kalkulasi Daya
3.  Arsitektur Sistem Suplai Listrik
4.  Switchgear & Peralatan Distribusi
5.  Sistem Proteksi Kelistrikan
6.  Sistem Pembumian & Penangkal Petir
7.  Klasifikasi Area Hazardous & Peralatan Ex-proof
8.  Sistem Emergency & Keandalan Daya
9.  Estimasi Anggaran Biaya (CAPEX)
10. Standar & Regulasi Acuan
11. Ringkasan Eksekutif & Rekomendasi
```

---

## 🔑 Key Metrics Sekilas

| Parameter | Nilai |
|---|---|
| Total Beban Terpasang | **12.800 kW** |
| Maximum Demand | **10.496 kW (~10,5 MW)** |
| Kapasitas Trafo Total | **2 × 10 MVA = 20 MVA** |
| Power Factor Target | **cos φ ≥ 0,90** |
| Target Availability | **99,5%** (~43 jam downtime/tahun) |
| Tegangan Incoming | **150 kV / 70 kV (PLN)** |
| Tegangan Distribusi Primer | **6,3 kV (MV)** |
| Tegangan Distribusi Akhir | **380/220 V (LV)** |
| Estimasi CAPEX Kelistrikan | **± Rp 150 Miliar (all-in)** |

---

## 🏗️ Arsitektur Sistem — Hierarki Daya

```mermaid
flowchart TD
    PLN["🔌 PLN / Grid Nasional\n150 kV atau 70 kV"]
    GIS["⚙️ GIS / Switchgear HV\n2 Bay Incoming"]
    T1["🔧 Trafo Utama #1\n10 MVA — 150/6,3 kV"]
    T2["🔧 Trafo Utama #2\n10 MVA — 150/6,3 kV"]
    MV["⚡ MV Bus 6,3 kV\nSwitchgear + Bus Coupler"]
    TD1["Trafo Dist. #1\n1.250 kVA"]
    TD2["Trafo Dist. #2\n1.250 kVA"]
    TD3["Trafo Dist. #3-6\n1.250 kVA × 4"]
    LV1["LV MDB #1\n380/220 V"]
    LV2["LV MDB #2\n380/220 V"]
    MCC["MCC\nMotor Control Centre"]
    DG["🚨 DG Set Emergency\n2 × 2.000 kVA"]
    UPS["🔋 UPS + Battery\n2 × 500 kVA | 110 VDC"]
    LOAD["⚙️ Beban Proses\nMotor, Heater, Pump, dll"]
    CTRL["🖥️ Sistem Kontrol\nDCS, SCADA, ESD, Instrumen"]

    PLN -->|"Incoming feeder"| GIS
    GIS --> T1
    GIS --> T2
    T1 & T2 -->|"Parallel N-1"| MV
    MV --> TD1
    MV --> TD2
    MV --> TD3
    TD1 --> LV1
    TD2 --> LV2
    LV1 & LV2 --> MCC
    MCC --> LOAD
    DG -->|"ATS < 15 det"| MV
    UPS -->|"0 ms transfer"| CTRL

    style PLN fill:#1F3864,color:#fff
    style GIS fill:#2E75B6,color:#fff
    style T1 fill:#2E75B6,color:#fff
    style T2 fill:#2E75B6,color:#fff
    style MV fill:#C55A11,color:#fff
    style DG fill:#7B1818,color:#fff
    style UPS fill:#1E4620,color:#fff
    style CTRL fill:#1E4620,color:#fff
```

---

## 🧮 Kalkulasi Daya — Ringkasan

```mermaid
flowchart LR
    A["Connected Load\n12.800 kW"] -->|"× Demand Factor 0,82"| B["Maximum Demand\n10.496 kW"]
    B -->|"÷ cos φ 0,90"| C["kVA Required\n11.662 kVA"]
    C -->|"× 1,20 spare"| D["Kapasitas Trafo\n14.000 kVA"]
    D -->|"Rounded up"| E["Pilihan Final\n2 × 10 MVA"]

    style A fill:#D6E4F0,color:#1F3864
    style B fill:#D6E4F0,color:#1F3864
    style C fill:#FCE4D6,color:#C55A11
    style D fill:#FCE4D6,color:#C55A11
    style E fill:#1F3864,color:#fff
```

### Breakdown Beban Utama

| No | Equipment | Total (kW) | Demand Factor |
|:---:|---|:---:|:---:|
| 1 | Motor pompa crude oil (4 unit × 500 kW) | 2.000 | 0,85 |
| 2 | Motor kompresor udara/gas (3 × 750 kW) | 2.250 | 0,80 |
| 3 | Heater / furnace elektrik (2 × 1.200 kW) | 2.400 | 0,90 |
| 4 | Separator & vessel stirrer (6 × 180 kW) | 1.080 | 0,75 |
| 5 | Distillation column drive (4 × 350 kW) | 1.400 | 0,85 |
| 6 | Motor conveyor / belt feeder (10 × 90 kW) | 900 | 0,70 |
| 7 | Cooling tower & heat exchanger fan | 1.320 | 0,80 |
| 8 | Sistem pencahayaan area pabrik | 450 | 0,95 |
| 9 | HVAC & sistem instrumentasi | 380 | 0,90 |
| 10 | Auxiliary & miscellaneous | 620 | 0,75 |
| | **TOTAL** | **12.800 kW** | **avg 0,82** |

---

## 🛡️ Sistem Proteksi — Layer Defense

```mermaid
flowchart TB
    subgraph HV["🔴 Level HV — 150/70 kV"]
        R87T["Relay 87T\nDifferential Trafo\n⚡ Trip < 50 ms"]
        R5051["Relay 50/51\nOver Current & Earth Fault\n⚡ Trip instan"]
    end

    subgraph MV["🟠 Level MV — 6,3 kV"]
        R87B["Relay 87B\nBus Differential\n⚡ Trip < 30 ms"]
        R51N["Relay 50/51N + 67\nDirectional OC\n⏱ 0,6 detik"]
        R49["Relay 49+46+27\nMotor Protection\n⏱ Thermal trip"]
    end

    subgraph LV["🟡 Level LV — 380 V"]
        ACB["ACB dengan ETU\n⏱ 0,3 detik"]
        MCCB["MCCB\n⏱ Instan / Short delay"]
        RCCB["RCCB 300mA / 30mA\n⚡ Trip instan (leakage)"]
    end

    subgraph EX["🔵 Area Hazardous"]
        EXRCCB["RCCB 30 mA\n+ Ex-rated CB\nATEX/IECEx certified"]
    end

    HV --> MV --> LV
    LV --> EX

    style HV fill:#ffdada,color:#7B1818
    style MV fill:#FCE4D6,color:#C55A11
    style LV fill:#FFF2CC,color:#404040
    style EX fill:#D6E4F0,color:#1F3864
```

### Koordinasi Relay (Time Grading)

| Level | Device | Time Setting | Grading Step |
|---|---|:---:|:---:|
| LV MCB/MCCB (final) | Thermal-magnetic | `< 10 ms` | — |
| LV MDB ACB | ETU (Electronic Trip Unit) | `0,3 s` | +0,3 s |
| MV Feeder Relay 51 | IDMT — IEC Very Inverse | `0,6 s` | +0,3 s |
| MV Incoming Relay | IDMT + High-set | `1,0 s` | +0,4 s |
| Trafo HV Relay 87T | Diferensial — instan | `< 50 ms` | tidak di-grade |

---

## 🏭 Klasifikasi Area Hazardous

```mermaid
flowchart LR
    subgraph Z0["🔴 ZONE 0\nBahaya TERUS-MENERUS"]
        Z0D["Dalam tangki, vessel\nEx ia WAJIB"]
    end
    subgraph Z1["🟠 ZONE 1\nBahaya PERIODIK"]
        Z1D["Sekitar pompa, flange\nEx d / Ex e / Ex ia"]
    end
    subgraph Z2["🟡 ZONE 2\nBahaya ABNORMAL"]
        Z2D["Area proses umum\nEx nA / Ex ec"]
    end
    subgraph NH["🟢 NON-HAZARDOUS\nAman — Standar"]
        NHD["Control room, office\nPeralatan biasa"]
    end

    Z0 --- Z1 --- Z2 --- NH

    style Z0 fill:#ffdada,color:#7B1818
    style Z1 fill:#FCE4D6,color:#C55A11
    style Z2 fill:#FFF2CC,color:#404040
    style NH fill:#E2EFDA,color:#1E4620
```

| Zona | Frekuensi Bahaya | Proteksi Wajib | Sertifikasi |
|:---:|---|---|:---:|
| **Zone 0** | Terus-menerus | Ex ia (Intrinsic Safety) | IECEx / ATEX |
| **Zone 1** | Periodik (normal ops) | Ex d, Ex e, Ex ia, Ex mb | IECEx / ATEX |
| **Zone 2** | Hanya saat abnormal | Ex nA, Ex ec, Ex ic | IECEx / ATEX |
| **Non-Haz** | Tidak ada | Standard equipment | — |

---

## 🚨 Sistem Emergency & Prioritas Beban

```mermaid
flowchart TD
    FAIL["❌ PLN Padam"]

    FAIL -->|"0 ms"| UPS["🔋 UPS + Battery\n110 VDC / 500 kVA\nZERO transfer time"]
    FAIL -->|"< 15 detik\nAMF otomatis"| DG["🔧 DG Set\n2 × 2.000 kVA\nStart otomatis"]

    UPS --> P1["🔴 PRIORITAS 1 — VITAL\nESD, Fire & Gas, Emergency Light\nTIDAK BOLEH PADAM"]
    DG --> P2["🟠 PRIORITAS 2 — ESSENTIAL\nPompa seal oil, Cooling kritis\nHidup dalam 15 detik"]
    DG --> P3["🟡 PRIORITAS 3 — IMPORTANT\nUnit proses utama, Utilities\nHidup setelah DG stabil"]

    PLN_R["✅ PLN Restore"] -->|"Manual reconnect"| P4["🟢 PRIORITAS 4 — NON-ESSENTIAL\nWorkshop, Office\nBoleh padam saat emergency"]

    style FAIL fill:#ffdada,color:#7B1818
    style UPS fill:#1E4620,color:#fff
    style DG fill:#1F3864,color:#fff
    style P1 fill:#ffdada,color:#7B1818
    style P2 fill:#FCE4D6,color:#C55A11
    style P3 fill:#FFF2CC,color:#404040
    style P4 fill:#E2EFDA,color:#1E4620
    style PLN_R fill:#E2EFDA,color:#1E4620
```

---

## 💰 Ringkasan Anggaran CAPEX

| Kategori | Deskripsi | Estimasi (Rp Juta) |
|:---:|---|:---:|
| **A** | Suplai daya & tegangan tinggi/menengah | 49.700 |
| **B** | Distribusi tegangan rendah & MCC | 21.110 |
| **C** | Sistem proteksi & relay | 11.200 |
| **D** | Sistem emergency & keandalan | 14.020 |
| **E** | Peralatan Ex-proof & hazardous area | 19.560 |
| **F** | Engineering, commissioning & perizinan | 15.100 |
| | **Sub-Total (before tax)** | **~124.290** |
| | PPN 11% + Contingency 10% | ~25.710 |
| | **🔵 TOTAL ALL-IN** | **± 150.000** |

> 💡 Catatan: Harga referensi pasar Indonesia 2024–2025. Variasi ±20–30% tergantung brand, spesifikasi detail, dan kondisi negosiasi.

---

## 📐 Standar & Regulasi

```mermaid
mindmap
  root((Standar Acuan))
    IEC Series
      IEC 60076 – Transformator
      IEC 62271 – Switchgear HV/MV
      IEC 60947 – Switchgear LV
      IEC 60079 – Hazardous Area
      IEC 60255 – Relay Proteksi
      IEC 61439 – Panel & MCC
      IEC 61643 – SPD
      IEC 62040 – UPS
      IEC 61000 – EMC
    Indonesia
      SNI 0225 PUIL 2011
      Permen ESDM No.10/2021
      SLO Wajib
      IUPTL
    K3 & Safety
      NFPA 70E
      OSHA Electric Safety
      IECEx Certification
      ATEX Directive
```

---

## 🔄 Alur Tahapan Proyek

```mermaid
gantt
    title Tahapan Pengembangan Sistem Kelistrikan
    dateFormat  YYYY-MM
    section Studi & Perencanaan
    Kajian Awal / Pre-FEED          :done,    a1, 2025-01, 2M
    FEED (Front End Engineering)    :active,  a2, 2025-03, 3M
    Studi Load Flow & Short Circuit :         a3, 2025-04, 2M
    Studi Proteksi & Relay          :         a4, 2025-05, 2M
    Studi Harmonic & Power Quality  :         a5, 2025-06, 1M
    section Detail Engineering
    Detail Engineering (DED)        :         b1, 2025-06, 4M
    Area Classification Study       :         b2, 2025-06, 2M
    Dokumen Perizinan (SLO, PLN)    :         b3, 2025-07, 3M
    section Pengadaan & Konstruksi
    Procurement Equipment           :         c1, 2025-09, 4M
    Instalasi HV/MV                 :         c2, 2025-11, 3M
    Instalasi LV & MCC              :         c3, 2026-01, 3M
    Instalasi Ex-proof & Hazardous  :         c4, 2026-02, 2M
    section Commissioning
    Pre-commissioning & Testing     :         d1, 2026-03, 2M
    Commissioning & SLO Inspection  :         d2, 2026-05, 1M
    Commercial Operation            :milestone,d3, 2026-06, 0M
```

---

## ⚠️ Disclaimer & Keterbatasan Dokumen

> [!WARNING]
> Dokumen ini adalah **kajian teknis indikatif** untuk referensi awal dan diskusi pre-FEED.
>
> **WAJIB** dilakukan studi engineering detail oleh **konsultan kelistrikan berlisensi** (Insinyur PII / Professional Engineer) sebelum implementasi:
> - Studi Load Flow & Short Circuit (software: ETAP / DIgSILENT)
> - Studi Proteksi & Koordinasi Relay
> - Arc Flash Hazard Study (NFPA 70E)
> - Harmonic & Power Quality Study
> - Area Classification Drawing (site-specific)

> [!CAUTION]
> Pengambilan keputusan investasi dan desain teknis **tanpa studi detail** dapat mengakibatkan risiko keselamatan serius dan kerugian finansial.

---

## 📞 Referensi & Bacaan Lanjutan

| Topik | Referensi |
|---|---|
| Transformator | IEC 60076-1 (General), IEC 60076-5 (Short circuit) |
| Proteksi sistem | IEC 60255 series, GEC Alsthom "Network Protection & Automation Guide" |
| Area hazardous | IEC 60079-0 (General), IEC 60079-10-1 (Zone classification) |
| Grounding | IEC 60364-5-54, IEEE Std 80 (Guide for Safety in AC Substation Grounding) |
| Power quality | IEC 61000-2-4 (Compatibility levels for industrial plants) |
| Arc flash | NFPA 70E, IEEE Std 1584 |
| UPS & emergency | IEC 62040 series |
| Regulasi Indonesia | Permen ESDM No.10 Tahun 2021, SNI 0225:2011 (PUIL) |

---

<div align="center">

**⚡ Kajian Sistem Kelistrikan Industri v1.0 — 2025**

*Dokumen dibuat menggunakan standar industri IEC dan regulasi Indonesia.*
*Untuk pertanyaan teknis, konsultasikan dengan Insinyur Kelistrikan berlisensi PII.*

</div>