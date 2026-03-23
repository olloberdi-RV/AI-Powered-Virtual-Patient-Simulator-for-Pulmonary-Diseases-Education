PATIENTS = {
    # ─────────────────────────── PNEVMONIYA ───────────────────────────
    "pnevmoniya_boshlangich": {
        "id": "pnevmoniya_boshlangich",
        "name": "Karimov Jahongir",
        "age": 45,
        "gender": "erkak",
        "disease_type": "pnevmoniya",
        "difficulty": "boshlangich",
        "chief_complaints": [
            "Harorat ko'tarilishi (38.9°C)",
            "Quruq yo'tal, so'ngra yiringli balg'am",
            "O'ng tomondan nafas qisishi",
            "Ko'krak og'rig'i (nafas olishda kuchayadi)",
            "Umumiy holsizlik va terlash",
        ],
        "medical_history": (
            "Ilgari o'pka kasalliklari bo'lmagan. 1 hafta avval shamollash "
            "belgilari boshlangan, so'ngra holat yomonlashgan. Chekmaydigan, "
            "spirtli ichimliklar iste'mol qilmaydi."
        ),
        "risk_factors": ["Yaqinda o'tkir respirator kasallik", "Immunitet pasayishi"],
        "physical_exam": {
            "auskultatsiya": (
                "O'ng pastki bo'lakda mayda pufakchali xirillash va "
                "bronxial nafas eshitiladi"
            ),
            "perkussiya": "O'ng pastki bo'lakda tovush qorayishi (perkutor tupiklik)",
            "umumiy_holat": "O'rtacha og'irlikda, terisi issiq va nam, yuzida qizarish",
        },
        "vital_signs": {
            "tana_harorati": "38.9°C",
            "arterial_bosim": "118/76 mm Hg",
            "yurak_urishi": "98 urt/min",
            "nafas_soni": "22 nafas/min",
            "spo2": "95%",
        },
        "lab_results": {
            "uqt": "Leykositlar 14.2×10⁹/L (neytrofiliya 82%), gemoglobin 138 g/L",
            "crp": "87 mg/L (me'yor <5 mg/L)",
            "esr": "42 mm/soat",
            "abg": "pH 7.44, PaO₂ 72 mmHg, PaCO₂ 36 mmHg, HCO₃ 24 mEq/L",
            "balgam_tahlili": (
                "Yiringli balg'am; Gram bo'yash: gram-musbat diplokokklar; "
                "Madaniyat: Streptococcus pneumoniae"
            ),
        },
        "imaging_description": (
            "Ko'krak qafasi rentgeni: O'ng pastki bo'lakda gomogen infiltratsiya, "
            "o'pka naqshining kuchayishi. Plevral suyuqlik belgilari yo'q."
        ),
        "spirometry": None,
        "correct_diagnosis": "Jamiyatda orttirilgan pnevmoniya (o'ng pastki bo'lak)",
        "guideline": "ATS/IDSA jamiyatda orttirilgan pnevmoniya bo'yicha qo'llanma",
    },

    "pnevmoniya_orta": {
        "id": "pnevmoniya_orta",
        "name": "Yusupova Nafisa",
        "age": 65,
        "gender": "ayol",
        "disease_type": "pnevmoniya",
        "difficulty": "orta",
        "chief_complaints": [
            "Past darajali isitma (37.6°C)",
            "Surunkali yo'tal fonida balg'amning ko'payishi",
            "Nafas qisishi kuchayishi",
            "Charchash va ishtahaning yo'qligi",
            "Aqliy chalkashlik (oila aytishicha)",
        ],
        "medical_history": (
            "Arterial gipertenziya (5 yil, amlodipinni qabul qiladi). "
            "2-tip qandli diabet (metformin). 10 kun avval shamollash. "
            "Shu yil gripp vaksinasi olgan."
        ),
        "risk_factors": [
            "65 yosh va undan katta",
            "Arterial gipertenziya",
            "2-tip qandli diabet",
            "Immunosupressiya",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "Ikki tomonlama pastki bo'laklarda mayda va o'rta "
                "pufakchali xirillash, nafas susaygan"
            ),
            "perkussiya": "Ikki tomonlama pastki bo'laklarda tovush qorayishi",
            "umumiy_holat": (
                "Og'ir holat, letargiya, nafas olishda qo'shimcha muskullar ishtirok etadi"
            ),
        },
        "vital_signs": {
            "tana_harorati": "37.6°C",
            "arterial_bosim": "145/88 mm Hg",
            "yurak_urishi": "104 urt/min",
            "nafas_soni": "26 nafas/min",
            "spo2": "91%",
        },
        "lab_results": {
            "uqt": "Leykositlar 18.5×10⁹/L, gemoglobin 112 g/L (kamqonlik)",
            "crp": "168 mg/L",
            "esr": "78 mm/soat",
            "abg": "pH 7.48, PaO₂ 61 mmHg, PaCO₂ 33 mmHg — I toifa nafas yetishmovchiligi",
            "balgam_tahlili": (
                "Ko'p miqdorda leykositlar; madaniyat: Klebsiella pneumoniae"
            ),
        },
        "imaging_description": (
            "Ko'krak qafasi KT: Ikki tomonlama pastki bo'laklarda "
            "konsolidatsiya va shisha-o'tkazuvchan dog'lar (ground-glass opacity). "
            "Oz miqdorda ikki tomonlama plevral suyuqlik."
        ),
        "spirometry": None,
        "correct_diagnosis": (
            "Og'ir jamiyatda orttirilgan pnevmoniya, ikki tomonlama; "
            "I toifa nafas yetishmovchiligi"
        ),
        "guideline": "ATS/IDSA CAP qo'llanmasi, PSI/PORT ballari",
    },

    "pnevmoniya_yuqori": {
        "id": "pnevmoniya_yuqori",
        "name": "Toshmatov Sardor",
        "age": 55,
        "gender": "erkak",
        "disease_type": "pnevmoniya",
        "difficulty": "yuqori",
        "chief_complaints": [
            "Past darajali isitma (37.4°C)",
            "Quruq yo'tal",
            "Bosh og'rig'i va mialgia",
            "Nafas qisishi (engil)",
            "Diareya va ko'ngil aynishi",
        ],
        "medical_history": (
            "2-tip qandli diabet (HbA1c 9.2% — nazorat yomonlashgan). "
            "10 kun avval shamollaganday his qilgan. Sitostatiklar qabul qilmaydi."
        ),
        "risk_factors": [
            "Qandli diabet (yomon nazorat)",
            "Immunosupressiya",
            "Noto'g'ri oziqlanish",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "Chap yuqori bo'lakda nafas susaygan, "
                "mayda pufakchali xirillash"
            ),
            "perkussiya": "Chap yuqori bo'lakda tovush qorayishi",
            "umumiy_holat": (
                "O'rtacha holat, past darajali isitma, atipik klinik manzara"
            ),
        },
        "vital_signs": {
            "tana_harorati": "37.4°C",
            "arterial_bosim": "122/80 mm Hg",
            "yurak_urishi": "88 urt/min",
            "nafas_soni": "20 nafas/min",
            "spo2": "96%",
        },
        "lab_results": {
            "uqt": "Leykositlar 10.8×10⁹/L (normada), limfopeniya",
            "crp": "34 mg/L",
            "esr": "28 mm/soat",
            "abg": "pH 7.42, PaO₂ 82 mmHg — me'yor chegarasida",
            "balgam_tahlili": (
                "Standart madaniyat manfiy; Mycoplasma pneumoniae IgM — musbat"
            ),
        },
        "imaging_description": (
            "Ko'krak qafasi rentgeni: Chap yuqori bo'lakda interstitsal "
            "infiltratsiya, 'xira shisha' ko'rinishi. Bakterial pnevmoniyadan "
            "farqlanishi qiyin."
        ),
        "spirometry": None,
        "correct_diagnosis": (
            "Atipik pnevmoniya (Mycoplasma pneumoniae), "
            "qandli diabet fonida"
        ),
        "guideline": "ATS/IDSA atipik pnevmoniya qo'llanmasi",
    },

    # ─────────────────────────── BRONXIAL ASTMA ───────────────────────────
    "bronxial_astma_boshlangich": {
        "id": "bronxial_astma_boshlangich",
        "name": "Xoliqova Malika",
        "age": 25,
        "gender": "ayol",
        "disease_type": "bronxial_astma",
        "difficulty": "boshlangich",
        "chief_complaints": [
            "Nafas qisishi (ayniqsa kechasi va erta tongda)",
            "Xurrak (vizing) — nafas olishda va chiqarishda",
            "Quruq paroksizmal yo'tal",
            "Ko'krak siqilishi hissi",
        ],
        "medical_history": (
            "Bolalikdan allergik rinit va ekzema bor. Ona va aka astma bilan og'rigan. "
            "Bahorda va yozda pollinoz kuzatiladi. Chekmaydigan."
        ),
        "risk_factors": [
            "Oilaviy astma tarixi",
            "Allergik rinit va atopik ekzema",
            "Pollinoz",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "Ikki tomonlama diffuz xirillash (vizing), ayniqsa ekspiratorda "
                "kuchayadi"
            ),
            "perkussiya": "O'pkada emfizematoz ton, diafragma tushgan",
            "umumiy_holat": "Qoniqarli holat, nafas olishda qiyinchilik seziladi",
        },
        "vital_signs": {
            "tana_harorati": "36.7°C",
            "arterial_bosim": "112/70 mm Hg",
            "yurak_urishi": "92 urt/min",
            "nafas_soni": "20 nafas/min",
            "spo2": "97%",
        },
        "lab_results": {
            "uqt": "Eozinofiliya: 8% (0.6×10⁹/L)",
            "crp": "4 mg/L (me'yor)",
            "esr": "12 mm/soat",
            "abg": "Me'yor doirasida",
            "balgam_tahlili": "Eozinofillar, Kurshman spirallari, Charcot-Leyden kristallari",
        },
        "imaging_description": (
            "Ko'krak qafasi rentgeni: O'pka hajmi biroz katta, "
            "gorizontal qovurg'alar, diafragma yassilashgan. "
            "Infiltratsiya yo'q."
        ),
        "spirometry": {
            "fev1": "68% (me'yordan past)",
            "fvc": "85%",
            "fev1_fvc": "0.65 (obstruksiya)",
            "interpretation": (
                "Bronxodilatator sinov musbat: FEV₁ +320 ml (+18%) — "
                "qaytariladigan obstruksiya"
            ),
        },
        "correct_diagnosis": "Bronxial astma, allergik shakl, nazorat qilinmagan",
        "guideline": "GINA (Global Initiative for Asthma) qo'llanmasi",
    },

    "bronxial_astma_orta": {
        "id": "bronxial_astma_orta",
        "name": "Nazarov Bobur",
        "age": 35,
        "gender": "erkak",
        "disease_type": "bronxial_astma",
        "difficulty": "orta",
        "chief_complaints": [
            "Jismoniy faollik paytida nafas qisishi",
            "Kechasi uyg'otadigan yo'tal (haftada 3-4 marta)",
            "Qadam tashlaganda xurrak eshitilishi",
            "Salbutamol inhaler ko'p ishlatish zaruriyati",
        ],
        "medical_history": (
            "8 yildan beri astma tashxisi. Hozir orta dozada ICS/LABA (flutikazon/"
            "salmeterol) qabul qiladi. Sport bilan shug'ullanadi (yugurish). "
            "Chekmaydigan. Aspirin toqat qiladi."
        ),
        "risk_factors": [
            "Surunkali astma",
            "Jismoniy faollik trigger",
            "ICS/LABA bilan qisman nazorat",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "Dam olish holatida xirillash yo'q; jismoniy faollikdan so'ng "
                "ekspirator xirillash paydo bo'ladi"
            ),
            "perkussiya": "Me'yorga yaqin",
            "umumiy_holat": "Qoniqarli holat, dam olishda tinch",
        },
        "vital_signs": {
            "tana_harorati": "36.6°C",
            "arterial_bosim": "124/78 mm Hg",
            "yurak_urishi": "80 urt/min",
            "nafas_soni": "16 nafas/min",
            "spo2": "98%",
        },
        "lab_results": {
            "uqt": "Eozinofiliya: 5% (0.4×10⁹/L)",
            "crp": "3 mg/L",
            "esr": "8 mm/soat",
            "abg": "Me'yor",
            "balgam_tahlili": "Eozinofillar, shilliq",
        },
        "imaging_description": (
            "Ko'krak qafasi rentgeni: Biroz o'pka hajmi oshgan, "
            "diafragma biroz tushgan. Infiltratsiya yo'q. "
            "Astma bilan mos keladi."
        ),
        "spirometry": {
            "fev1": "74%",
            "fvc": "88%",
            "fev1_fvc": "0.68",
            "interpretation": (
                "O'rtacha obstruksiya; bronxodilatatordan so'ng FEV₁ +14% — "
                "qisman qaytariladigan. EIB sinov musbat."
            ),
        },
        "correct_diagnosis": (
            "Bronxial astma, qisman nazorat qilingan; jismoniy yuklanishga bog'liq bronxospazm"
        ),
        "guideline": "GINA qo'llanmasi, 3-4-qadam terapiyasi",
    },

    "bronxial_astma_yuqori": {
        "id": "bronxial_astma_yuqori",
        "name": "Rahimova Dilnoza",
        "age": 45,
        "gender": "ayol",
        "disease_type": "bronxial_astma",
        "difficulty": "yuqori",
        "chief_complaints": [
            "Og'ir nafas qisishi (dam olishda ham)",
            "Aspirindan so'ng kuchayishi",
            "Yil davomida burun poliplari",
            "Salbutamol effekti yetarli emas",
            "Tez-tez og'ir xuruji (yiliga 3-4 marta)",
        ],
        "medical_history": (
            "15 yillik astma. So'nggi 5 yilda og'irlashdi. "
            "Yuqori doza ICS/LABA va oral prednisolon qabul qiladi. "
            "Aspirin va NSAIDs qabul qilganda simptomlar keskin kuchayadi. "
            "Burun polipektomiyasi (2 marta). Chekmaydigan."
        ),
        "risk_factors": [
            "Aspiringa sezgirlik (Samter triadasi)",
            "Surunkali rinosinusit va burun poliplari",
            "Og'ir nazorat qilinmagan astma",
            "Tizimli kortikosteroid zarurati",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "Ikki tomonlama qo'pol ekspirator va inspirator xirillash, "
                "uzaygan ekspiratsiya"
            ),
            "perkussiya": "Bochkasimon ko'krak, emfizematoz ton",
            "umumiy_holat": (
                "Nafas olishda qiyinchilik, qo'shimcha muskullar ishtirokida, "
                "paradoksal puls"
            ),
        },
        "vital_signs": {
            "tana_harorati": "36.8°C",
            "arterial_bosim": "132/84 mm Hg",
            "yurak_urishi": "110 urt/min",
            "nafas_soni": "28 nafas/min",
            "spo2": "92%",
        },
        "lab_results": {
            "uqt": "Eozinofiliya: 12% (0.95×10⁹/L)",
            "crp": "6 mg/L",
            "esr": "18 mm/soat",
            "abg": "pH 7.38, PaO₂ 68 mmHg, PaCO₂ 42 mmHg — charchash belgilari",
            "balgam_tahlili": "Ko'p eozinofillar, Kurshman spirallari",
        },
        "imaging_description": (
            "Ko'krak qafasi KT: Ikki tomonlama o'pka havo tutishi, "
            "diafragma yassilashgan, bronx devorlarining qalinlashishi, "
            "shilliq tiqinlar. Burun bo'shliqlari — poliplar."
        ),
        "spirometry": {
            "fev1": "42% (og'ir obstruksiya)",
            "fvc": "72%",
            "fev1_fvc": "0.52",
            "interpretation": (
                "Og'ir obstruksiya; bronxodilatatordan so'ng FEV₁ +9% — "
                "minimal qaytariladigan; Samter triadasi bilan mos keladi"
            ),
        },
        "correct_diagnosis": (
            "Og'ir nazorat qilinmagan bronxial astma; aspiringa sezuvchanlik "
            "(Samter triadasi — astma, burun poliplari, aspirin sezgirligi)"
        ),
        "guideline": "GINA og'ir astma qo'llanmasi, biologik terapiya ko'rsatmalari",
    },

    # ─────────────────────────── KOAH ───────────────────────────
    "koah_boshlangich": {
        "id": "koah_boshlangich",
        "name": "Mirzayev Hamid",
        "age": 60,
        "gender": "erkak",
        "disease_type": "koah",
        "difficulty": "boshlangich",
        "chief_complaints": [
            "Surunkali yo'tal (kuniga ertalab balg'am bilan, 3 yildan beri)",
            "Nafas qisishi (jismoniy faollikda, masalan: 1 qavat ko'tarilganda)",
            "Balg'am ishlab chiqarish (shilliq, ko'p)",
            "Charchash",
        ],
        "medical_history": (
            "40 yillik chekish tarixi (1 qadoq/kun). 55 yoshdan nafas qisishi boshlangan. "
            "Ilgari o'pka kasalligi tashxis qilinmagan. "
            "Bronxial astma yo'q. Ishchi kasblari: qurilish."
        ),
        "risk_factors": [
            "Uzoq muddatli chekish (40 paket-yil)",
            "Kasbiy changga ta'sir (qurilish)",
            "Erkak jins",
            "60 yoshdan oshganlik",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "Ikki tomonlama nafas susaygan, ekspirator xirillash, "
                "uzaygan ekspiratsiya"
            ),
            "perkussiya": "Bochkasimon ko'krak, emfizematoz ton, diafragma tushgan",
            "umumiy_holat": (
                "Qoniqarli holat, dudoq bilan nafas chiqarish, biroz siyanoz"
            ),
        },
        "vital_signs": {
            "tana_harorati": "36.5°C",
            "arterial_bosim": "138/86 mm Hg",
            "yurak_urishi": "84 urt/min",
            "nafas_soni": "18 nafas/min",
            "spo2": "94%",
        },
        "lab_results": {
            "uqt": "Gemoglobin 158 g/L (polisitemiya), Ht 50%",
            "crp": "8 mg/L",
            "esr": "15 mm/soat",
            "abg": "pH 7.40, PaO₂ 74 mmHg, PaCO₂ 44 mmHg",
            "balgam_tahlili": "Shilliq, leykositlar kam; madaniyat manfiy",
        },
        "imaging_description": (
            "Ko'krak qafasi rentgeni: O'pka hajmining oshishi, diafragma yassilashgan "
            "va tushgan, ko'krak qafasi kengaygan (bochkasimon), o'pka naqshi kuchaygan. "
            "Emfizema belgilari."
        ),
        "spirometry": {
            "fev1": "62% (II daraja — o'rtacha)",
            "fvc": "78%",
            "fev1_fvc": "0.58 (<0.70 — obstruksiya)",
            "interpretation": (
                "Bronxodilatatordan so'ng FEV₁/FVC <0.70 saqlanadi — "
                "qaytarilmaydigan obstruksiya. GOLD II."
            ),
        },
        "correct_diagnosis": "KOAH (Surunkali obstruktiv o'pka kasalligi), GOLD II",
        "guideline": "GOLD (Global Initiative for Chronic Obstructive Lung Disease) qo'llanmasi",
    },

    "koah_orta": {
        "id": "koah_orta",
        "name": "Umarov Sherzod",
        "age": 55,
        "gender": "erkak",
        "disease_type": "koah",
        "difficulty": "orta",
        "chief_complaints": [
            "Nafas qisishi keskin kuchayishi (3 kundan beri)",
            "Balg'am rangining yashilga o'zgarishi va miqdori ko'payishi",
            "Isitma (37.8°C)",
            "Holsizlik va uyqusizlik",
            "Kundalik faoliyatni bajara olmaslik",
        ],
        "medical_history": (
            "5 yillik KOAH tashxisi. GOLD III. Tio'tropium va formoterol qabul qiladi. "
            "30 yillik chekish (0.75 qadoq/kun). O'tgan yilda 2 marta kasalxonaga yotgan. "
            "Arterial gipertenziya bor."
        ),
        "risk_factors": [
            "Og'ir KOAH (GOLD III)",
            "Surunkali chekish",
            "Tez-tez ziddiyatlanish (yiliga ≥2)",
            "Arterial gipertenziya",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "Ikki tomonlama qo'pol xirillash, nafas susaygan, "
                "uzaygan ekspiratsiya kuchaygan"
            ),
            "perkussiya": "Emfizematoz ton, diafragma tushgan",
            "umumiy_holat": (
                "Og'ir holat, siyanoz bor, qo'shimcha muskullar ishtirokida nafas oladi"
            ),
        },
        "vital_signs": {
            "tana_harorati": "37.8°C",
            "arterial_bosim": "148/92 mm Hg",
            "yurak_urishi": "108 urt/min",
            "nafas_soni": "26 nafas/min",
            "spo2": "88%",
        },
        "lab_results": {
            "uqt": "Leykositlar 13.5×10⁹/L (neytrofiliya), gemoglobin 162 g/L",
            "crp": "64 mg/L",
            "esr": "38 mm/soat",
            "abg": "pH 7.35, PaO₂ 56 mmHg, PaCO₂ 54 mmHg — II toifa nafas yetishmovchiligi",
            "balgam_tahlili": "Yiringli balg'am; Haemophilus influenzae",
        },
        "imaging_description": (
            "Ko'krak qafasi rentgeni: Emfizema fonida ikki tomonlama "
            "o'pka naqshi kuchayishi, diafragma yassilashgan. "
            "Yangi infiltratsiya yo'q (pnevmoniyadan farqlash kerak)."
        ),
        "spirometry": {
            "fev1": "38% (III daraja — og'ir)",
            "fvc": "58%",
            "fev1_fvc": "0.52",
            "interpretation": "GOLD III, og'ir obstruksiya; o'tkir alevlashma davri",
        },
        "correct_diagnosis": (
            "KOAH o'tkir alevlashmasi (bakterial etiology — H. influenzae), "
            "GOLD III; II toifa nafas yetishmovchiligi"
        ),
        "guideline": "GOLD KOAH alevlashma boshqaruvi qo'llanmasi",
    },

    "koah_yuqori": {
        "id": "koah_yuqori",
        "name": "Qodirov Mansur",
        "age": 70,
        "gender": "erkak",
        "disease_type": "koah",
        "difficulty": "yuqori",
        "chief_complaints": [
            "Og'ir nafas qisishi (dam olishda ham)",
            "Oyoqlar shishi (ikki tomonlama)",
            "Qorin hajmining kattalashishi",
            "Ko'krak og'rig'i (o'ng tomonda)",
            "Uyqusizlik va bosh og'riq (kechasi)",
        ],
        "medical_history": (
            "10 yillik KOAH tashxisi, GOLD IV. Surunkali to'r o'pka (cor pulmonale). "
            "45 yillik chekish. Qandli diabet, arterial gipertenziya, surunkali buyrak "
            "kasalligi (CKD 3). Doimiy kislorod terapiyasi (uydagi)."
        ),
        "risk_factors": [
            "Juda og'ir KOAH (GOLD IV)",
            "Uzoq chekish tarixi",
            "Cor pulmonale va o'ng qorincha yetishmovchiligi",
            "Ko'p kasallik (diabet, gipertenziya, CKD)",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "Nafas keskin susaygan, tarqoq xirillash; yurak tonlari bo'g'iq, "
                "trikuspidal soqovning sistol shovqini"
            ),
            "perkussiya": "Emfizematoz ton; jigar kattalashgan (3-4 sm)",
            "umumiy_holat": (
                "Og'ir holat, markaziy va periferik siyanoz, shishlar, "
                "o'ng qorincha yetishmovchiligi belgilari"
            ),
        },
        "vital_signs": {
            "tana_harorati": "36.4°C",
            "arterial_bosim": "152/96 mm Hg",
            "yurak_urishi": "96 urt/min",
            "nafas_soni": "24 nafas/min",
            "spo2": "85% (uyda O₂ bilan ham)",
        },
        "lab_results": {
            "uqt": "Gemoglobin 178 g/L (og'ir polisitemiya), Ht 56%",
            "crp": "22 mg/L",
            "esr": "5 mm/soat (polisitemiya tufayli past)",
            "abg": "pH 7.32, PaO₂ 48 mmHg, PaCO₂ 62 mmHg — giperkapnik nafas yetishmovchiligi",
            "balgam_tahlili": "Shilliq-yiringli; flora aralash",
        },
        "imaging_description": (
            "Ko'krak qafasi rentgeni: Juda katta emfizema, "
            "diafragma keskin tushgan, o'ng qorincha kengaygan (cor pulmonale), "
            "o'pka arteriyasi kengaygan. EKG: o'ng yurak yuklami belgilari (P pulmonale)."
        ),
        "spirometry": {
            "fev1": "22% (IV daraja — juda og'ir)",
            "fvc": "44%",
            "fev1_fvc": "0.46",
            "interpretation": (
                "GOLD IV; bronxodilatator minimal ta'sir qiladi. "
                "Nafas qo'llab-quvvatlash zarur."
            ),
        },
        "correct_diagnosis": (
            "KOAH juda og'ir shakl (GOLD IV), cor pulmonale, "
            "o'ng qorincha yetishmovchiligi; giperkapnik nafas yetishmovchiligi"
        ),
        "guideline": "GOLD IV + cor pulmonale boshqaruvi, NIV ko'rsatmalari",
    },

    # ─────────────────────────── SIL (TB) ───────────────────────────
    "sil_boshlangich": {
        "id": "sil_boshlangich",
        "name": "Ergashev Jasur",
        "age": 30,
        "gender": "erkak",
        "disease_type": "sil",
        "difficulty": "boshlangich",
        "chief_complaints": [
            "3 haftadan ortiq yo'tal (shilliq balg'am bilan)",
            "Kecha terlashi",
            "Tana vazni kamayishi (1 oyda 5 kg)",
            "Holsizlik va ishtahaning yo'qligi",
            "Past darajali isitma (37.2-37.5°C)",
        ],
        "medical_history": (
            "Sil bilan kasallangan qarindoshi bilan yaqin muloqotda bo'lgan (3 oy avval). "
            "BCG vaksinasi bolalikda olgan. Chekmaydigan, spirtli ichimlik iste'mol qilmaydi. "
            "Ijtimoiy ahvoli o'rtacha."
        ),
        "risk_factors": [
            "Sil bilan kasallangan bilan yaqin kontakt",
            "Yoshlik (30 yosh)",
            "Immunitet holatining tekshirilmaganligi",
            "O'rtacha ijtimoiy-iqtisodiy ahvol",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "O'ng yuqori bo'lakda nafas susaygan, mayda pufakchali "
                "xirillash eshitiladi"
            ),
            "perkussiya": "O'ng yuqori bo'lakda tovush biroz o'tmaslashgan",
            "umumiy_holat": "O'rtacha holat, ozib ketgan, terisi rangpar",
        },
        "vital_signs": {
            "tana_harorati": "37.3°C",
            "arterial_bosim": "114/72 mm Hg",
            "yurak_urishi": "86 urt/min",
            "nafas_soni": "18 nafas/min",
            "spo2": "97%",
        },
        "lab_results": {
            "uqt": "Leykositlar 9.8×10⁹/L, limfotsitoz 38%, gemoglobin 124 g/L",
            "crp": "18 mg/L",
            "esr": "52 mm/soat",
            "abg": "Me'yor",
            "balgam_tahlili": (
                "Ziehl-Neelsen bo'yash: kislotaga chidamli tayoqchalar (3+); "
                "GeneXpert: M. tuberculosis aniqlandi, rifampisin sezgir"
            ),
        },
        "imaging_description": (
            "Ko'krak qafasi rentgeni: O'ng yuqori bo'lakda infiltratsion soya, "
            "o'rta zichlikdagi, chegara noaniq. "
            "Sil uchun xarakterli lokalizatsiya."
        ),
        "spirometry": None,
        "correct_diagnosis": "O'pka sili (birlamchi, infiltratsion shakl), o'ng yuqori bo'lak",
        "guideline": "JSST (WHO) sil davolash qo'llanmasi, DOTS strategiyasi",
    },

    "sil_orta": {
        "id": "sil_orta",
        "name": "Xasanova Gulnora",
        "age": 40,
        "gender": "ayol",
        "disease_type": "sil",
        "difficulty": "orta",
        "chief_complaints": [
            "Qon aralash yo'tal (qon yo'tal — gemoptiz)",
            "Og'ir tunda terlash",
            "Nafas qisishi kuchayishi",
            "3 oyda 8 kg vazn yo'qotish",
            "Uzoq davom etgan yo'tal (2 oydan ortiq)",
        ],
        "medical_history": (
            "1 yil avval sil tashxisi qo'yilib, to'liq davolanmagan (3 oyda to'xtatilgan). "
            "Uch bolali, ijtimoiy ahvoli qiyin. Chekmaydigan. "
            "HIV testi hali tekshirilmagan."
        ),
        "risk_factors": [
            "Sil bo'yicha davolanishni to'xtatish",
            "Ijtimoiy qiyinchilik",
            "Qayta faollashtirish xavfi",
            "HIV holati noma'lum",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "Ikki tomonlama yuqori bo'laklarda nafas susaygan, "
                "xirillash; gemoptiz belgilari"
            ),
            "perkussiya": "Ikki tomonlama yuqori bo'laklarda tovush o'tmaslashgan",
            "umumiy_holat": (
                "O'rtacha og'irlikda, ozib ketgan (BMI 17.2), terisi rangpar, "
                "limfadenopatiya"
            ),
        },
        "vital_signs": {
            "tana_harorati": "37.6°C",
            "arterial_bosim": "106/68 mm Hg",
            "yurak_urishi": "94 urt/min",
            "nafas_soni": "22 nafas/min",
            "spo2": "94%",
        },
        "lab_results": {
            "uqt": "Leykositlar 11.2×10⁹/L, gemoglobin 102 g/L (kamqonlik)",
            "crp": "44 mg/L",
            "esr": "86 mm/soat",
            "abg": "PaO₂ 76 mmHg, engil gipoksemiya",
            "balgam_tahlili": (
                "ZN bo'yash: kislotaga chidamli tayoqchalar (2+); "
                "GeneXpert: M. tuberculosis, rifampisin — sezgir; "
                "HIV ELISA — manfiy"
            ),
        },
        "imaging_description": (
            "Ko'krak qafasi KT: Ikki tomonlama yuqori bo'laklarda "
            "infiltratsiya va bo'shliqlar (kaverna), "
            "'daraxt kurtak' belgilari — bronxogen tarqalish. "
            "Sil bo'yicha keng tarqalgan shakl."
        ),
        "spirometry": None,
        "correct_diagnosis": (
            "O'pka sili, ikki tomonlama kavernali shakl; "
            "davolanishdan so'ng qayta avj olish; gemoptiz"
        ),
        "guideline": "JSST sil retreatment protokoli (2HRZES/1HRZE/5HRE)",
    },

    "sil_yuqori": {
        "id": "sil_yuqori",
        "name": "Abdullayev Nodir",
        "age": 50,
        "gender": "erkak",
        "disease_type": "sil",
        "difficulty": "yuqori",
        "chief_complaints": [
            "Doimiy yo'tal, yiringli balg'am",
            "Haftalik qon yo'tal epizodlari",
            "Og'ir nafas qisishi",
            "6 oyda 12 kg vazn yo'qotish",
            "Dorivor preparatlarga ko'nikish (avvalgi davolanish samarasiz)",
        ],
        "medical_history": (
            "3 marta sil davolanishi (birinchi 2004, ikkinchi 2012, uchinchi 2019). "
            "Barcha kurslar to'liq o'tmagan yoki samarasiz. "
            "Hozirgi tekshiruvda ko'p dorivorga chidamli shtamm aniqlangan. "
            "Chekadi (20 yil, 1 qadoq/kun)."
        ),
        "risk_factors": [
            "Ko'p martalik sil davolanishi tarixi",
            "Ko'p dorivorga chidamlilik (MDR-TB)",
            "Davolanishga rioya qilmaslik",
            "Chekish",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "Ikki tomonlama keng tarqalgan xirillash, "
                "amphorik nafas eshitiladi (katta kaverna)"
            ),
            "perkussiya": "Ko'plab joyda tovush o'tmaslashgan",
            "umumiy_holat": (
                "Og'ir holat, kacheksiya (BMI 14.8), parmok kurtaklanishi (baraban tayoqlari)"
            ),
        },
        "vital_signs": {
            "tana_harorati": "38.2°C",
            "arterial_bosim": "102/64 mm Hg",
            "yurak_urishi": "108 urt/min",
            "nafas_soni": "26 nafas/min",
            "spo2": "90%",
        },
        "lab_results": {
            "uqt": "Leykositlar 15.8×10⁹/L, gemoglobin 88 g/L (og'ir kamqonlik)",
            "crp": "120 mg/L",
            "esr": "104 mm/soat",
            "abg": "pH 7.36, PaO₂ 60 mmHg, PaCO₂ 46 mmHg",
            "balgam_tahlili": (
                "ZN: kislotaga chidamli tayoqchalar (3+); "
                "GeneXpert: M. tuberculosis, rifampisin — chidamli (MDR); "
                "DST: izoniazid, rifampisin, etambutol — chidamli"
            ),
        },
        "imaging_description": (
            "Ko'krak qafasi KT: Ikki tomonlama keng tarqalgan infiltratsiya, "
            "ko'plab katta kavernalar, 'daraxt kurtak' belgilari, "
            "plevral qalinlashish. Juda keng tarqalgan o'pka shikastlanishi."
        ),
        "spirometry": {
            "fev1": "35%",
            "fvc": "52%",
            "fev1_fvc": "0.54",
            "interpretation": "Aralash (obstruktiv + restriktiv) buzilishlar",
        },
        "correct_diagnosis": (
            "Ko'p dorivorga chidamli o'pka sili (MDR-TB), "
            "ikki tomonlama fibro-kavernali shakl"
        ),
        "guideline": "JSST MDR-TB davolash qo'llanmasi (bedaquilin asosidagi rejim)",
    },

    # ─────────────────────────── O'PKA SARATONI ───────────────────────────
    "opka_saratoni_boshlangich": {
        "id": "opka_saratoni_boshlangich",
        "name": "Sultonov Ravshan",
        "age": 65,
        "gender": "erkak",
        "disease_type": "opka_saratoni",
        "difficulty": "boshlangich",
        "chief_complaints": [
            "3 oydan ortiq yo'tal (qon aralash)",
            "Ovoz xirilligi",
            "Tana vazni kamayishi (2 oyda 7 kg)",
            "Ko'krak og'rig'i (o'ng tomonda)",
            "Ishtahaning yo'qligi",
        ],
        "medical_history": (
            "45 yillik og'ir chekish (2 qadoq/kun — 90 paket-yil). "
            "Asbestos bilan ishchi asbob sifatida 20 yil ishlagan. "
            "Surunkali bronxit tashxisi (10 yil). Ovoz xirilligi 6 haftadan beri."
        ),
        "risk_factors": [
            "Og'ir chekish (90 paket-yil)",
            "Asbestos ta'siri",
            "Surunkali bronxit",
            "65 yosh erkak",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "O'ng yuqori bo'lakda nafas susaygan, bronxial nafas toni; "
                "o'ng supraklavikular limfadenopatiya"
            ),
            "perkussiya": "O'ng yuqori bo'lakda tovush o'tmaslashgan",
            "umumiy_holat": (
                "O'rtacha og'irlikda, ovoz xiraligacha (nervi vagusning bosimi), "
                "baraban tayoqlari barmoqlar"
            ),
        },
        "vital_signs": {
            "tana_harorati": "36.8°C",
            "arterial_bosim": "136/84 mm Hg",
            "yurak_urishi": "88 urt/min",
            "nafas_soni": "20 nafas/min",
            "spo2": "95%",
        },
        "lab_results": {
            "uqt": "Gemoglobin 118 g/L (normositik kamqonlik)",
            "crp": "32 mg/L",
            "esr": "64 mm/soat",
            "abg": "PaO₂ 80 mmHg, engil gipoksemiya",
            "balgam_tahlili": (
                "Sitologiya: atipik hujayralar (yirik hujayra karsinomasiga shubha)"
            ),
        },
        "imaging_description": (
            "Ko'krak qafasi KT: O'ng yuqori bo'lakda 4.2×3.8 sm o'lchamdagi "
            "qirrali chetli massa, mediastinal limfadenopatiya (N2). "
            "PET-KT: metabolik faollik yuqori. TNM: T2aN2M0 — IIIA bosqich."
        ),
        "spirometry": {
            "fev1": "58%",
            "fvc": "70%",
            "fev1_fvc": "0.62",
            "interpretation": "O'rtacha obstruksiya (surunkali bronxit fonida)",
        },
        "correct_diagnosis": (
            "O'ng o'pka markaziy yirik hujayra karsinomasi, "
            "IIIA bosqich (T2aN2M0); paraneoplastik sindromi yo'q"
        ),
        "guideline": "NCCN o'pka saratoni qo'llanmasi, TNM 8-nashr",
    },

    "opka_saratoni_orta": {
        "id": "opka_saratoni_orta",
        "name": "Nazarova Feruza",
        "age": 60,
        "gender": "ayol",
        "disease_type": "opka_saratoni",
        "difficulty": "orta",
        "chief_complaints": [
            "Nafas qisishi (asta-sekin kuchaygan, 4 oyda)",
            "Quruq yo'tal",
            "Tana vazni kamayishi (3 oyda 6 kg)",
            "Charchash",
            "Ko'krak og'rig'i (chap tomonda)",
        ],
        "medical_history": (
            "10 yil oldin chekishni to'xtatgan (15 yil chekkan, 30 paket-yil). "
            "Passiv chekuvchi (eri chekadi). Oshxona tutuniga ko'p ta'sir qilgan. "
            "EGFR mutatsiyasi tekshirilmagan."
        ),
        "risk_factors": [
            "Passiv chekish",
            "Oshxona tutuni ta'siri",
            "Ayol jins (adenokarsinoma xavfi)",
            "60 yosh",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "Chap pastki bo'lakda nafas susaygan, "
                "plevral ishqalanish shovqini yo'q"
            ),
            "perkussiya": "Chap pastki bo'lakda tovush o'tmaslashgan (plevral suyuqlik)",
            "umumiy_holat": "O'rtacha holat, ozib ketgan, siyanoz yo'q",
        },
        "vital_signs": {
            "tana_harorati": "36.6°C",
            "arterial_bosim": "128/80 mm Hg",
            "yurak_urishi": "82 urt/min",
            "nafas_soni": "20 nafas/min",
            "spo2": "96%",
        },
        "lab_results": {
            "uqt": "Gemoglobin 112 g/L",
            "crp": "28 mg/L",
            "esr": "74 mm/soat",
            "abg": "PaO₂ 78 mmHg",
            "balgam_tahlili": (
                "Plevral suyuqlik sitologiyasi: adenokarsinoma hujayralari; "
                "EGFR mutatsiya: ekson 19 del musbat"
            ),
        },
        "imaging_description": (
            "Ko'krak qafasi KT: Chap pastki bo'lakda 3.1×2.8 sm periferik massa, "
            "spikulyar chegaralar (yulduzsimon), chap plevral effuziya 400 ml. "
            "Mediastinal limfadenopatiya yo'q. TNM: T2aN1M1a — IV bosqich."
        ),
        "spirometry": {
            "fev1": "72%",
            "fvc": "80%",
            "fev1_fvc": "0.74",
            "interpretation": "Me'yorga yaqin, restriktiv komponenti bor (plevral effuziya tufayli)",
        },
        "correct_diagnosis": (
            "Chap o'pka periferik adenokarsinomasi, IV bosqich (M1a — plevral effuziya); "
            "EGFR mutatsiya musbat (ekson 19 del)"
        ),
        "guideline": "NCCN, EGFR inhibitor (osimertinib) ko'rsatmasi",
    },

    "opka_saratoni_yuqori": {
        "id": "opka_saratoni_yuqori",
        "name": "Tursunov Alisher",
        "age": 70,
        "gender": "erkak",
        "disease_type": "opka_saratoni",
        "difficulty": "yuqori",
        "chief_complaints": [
            "Qon natriyining pasayishi (hiponatriyemiya simptomlari: bosh og'rig'i, chalkashlik)",
            "Yuz va qo'llar shishi (SVC sindrom)",
            "Og'ir nafas qisishi",
            "Tana vazni kamayishi (1 oyda 8 kg)",
            "Mushaklar zaifligi",
        ],
        "medical_history": (
            "50 yillik og'ir chekish (3 qadoq/kun — 150 paket-yil). "
            "Kichik hujayra karsinomasi tashxisi 6 oy oldin qo'yilgan. "
            "Xemoterapiya boshlanmagan. Diabetes insipidus belgilari."
        ),
        "risk_factors": [
            "Juda og'ir chekish (150 paket-yil)",
            "Kichik hujayra karsinomasi",
            "Paraneoplastik sindromi (SIADH, Cushingoid)",
            "SVC sindrom",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "Ikki tomonlama nafas susaygan; mediastinal massa belgilari"
            ),
            "perkussiya": "Mediastin kengaygan",
            "umumiy_holat": (
                "Og'ir holat: yuz, bo'yin, qo'llar siyanozi va shishi "
                "(yuqori kovak vena sindrom), chalkashlik"
            ),
        },
        "vital_signs": {
            "tana_harorati": "37.0°C",
            "arterial_bosim": "158/102 mm Hg",
            "yurak_urishi": "104 urt/min",
            "nafas_soni": "24 nafas/min",
            "spo2": "91%",
        },
        "lab_results": {
            "uqt": "Gemoglobin 108 g/L, leykositlar 12.4×10⁹/L",
            "crp": "46 mg/L",
            "esr": "88 mm/soat",
            "abg": "PaO₂ 65 mmHg, gipoksemiya",
            "balgam_tahlili": (
                "Bronxoskopiya: kichik hujayra karsinomasi hujayralari; "
                "Na⁺: 118 mEq/L (og'ir hiponatriyemiya — SIADH); "
                "ADH darajasi oshgan; kortizol yuqori (ektopik ACTH)"
            ),
        },
        "imaging_description": (
            "Ko'krak qafasi KT: Mediastinda katta massa (8×6 sm), "
            "SVC kompressiyasi, ikki tomonlama plevral effuziya, "
            "jigar metastazlari. TNM: T4N3M1c — IV bosqich (keng tarqalgan)."
        ),
        "spirometry": {
            "fev1": "48%",
            "fvc": "60%",
            "fev1_fvc": "0.64",
            "interpretation": "Aralash buzilish; massa kompressiyasi va emfizema",
        },
        "correct_diagnosis": (
            "Kichik hujayra o'pka karsinomasi, keng tarqalgan bosqich; "
            "paraneoplastik sindromi: SIADH (hiponatriyemiya) va ektopik ACTH; "
            "yuqori kovak vena sindrom"
        ),
        "guideline": "NCCN kichik hujayra karsinomasi qo'llanmasi; SVC sindrom boshqaruvi",
    },

    # ─────────────────────────── INTERSTITSIAL ───────────────────────────
    "interstitsial_boshlangich": {
        "id": "interstitsial_boshlangich",
        "name": "Qosimova Barno",
        "age": 55,
        "gender": "ayol",
        "disease_type": "interstitsial",
        "difficulty": "boshlangich",
        "chief_complaints": [
            "Asta-sekin kuchaygan nafas qisishi (2 yildan beri)",
            "Quruq yo'tal (doimiy)",
            "Jismoniy faollikda nafas qisishi",
            "Charchash",
        ],
        "medical_history": (
            "2 yil avval nafas qisishi boshlangan, asta-sekin kuchaygan. "
            "Chekmaydigan. Kasb: uy xo'jaligi (qushlar bilan muloqot yo'q). "
            "Artrit yo'q, autoimmun kasallik tarixi yo'q. "
            "Amiodarone yoki nitrofurantoin qabul qilmaydi."
        ),
        "risk_factors": [
            "55 yoshdan katta ayol",
            "Idiopatik interstitsial pnevmoniya xavfi",
            "Oilaviy IPF tarixi (ota)",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "Ikki tomonlama pastki bo'laklarda 'velcro' (qattiq shishasimon) "
                "xirillash eshitiladi"
            ),
            "perkussiya": "Me'yor",
            "umumiy_holat": (
                "Qoniqarli holat, baraban tayoqlari barmoqlar va tirnoqlar (clubbing)"
            ),
        },
        "vital_signs": {
            "tana_harorati": "36.5°C",
            "arterial_bosim": "124/78 mm Hg",
            "yurak_urishi": "82 urt/min",
            "nafas_soni": "18 nafas/min",
            "spo2": "94% (jismoniy faollikda 88%)",
        },
        "lab_results": {
            "uqt": "Me'yor",
            "crp": "12 mg/L",
            "esr": "28 mm/soat",
            "abg": "PaO₂ 78 mmHg, 6 daqiqalik yurish testida desaturatsiya",
            "balgam_tahlili": (
                "ANA, anti-dsDNA: manfiy; KL-6: 1250 U/ml (oshgan); "
                "SP-D: oshgan"
            ),
        },
        "imaging_description": (
            "Ko'krak qafasi KT (HRCT): Ikki tomonlama pastki bo'laklarda "
            "subplevral 'bali sumi' (honeycomb) va retikulyar naqsh, "
            "traktsion bronxoektaziya. UIP (Usual Interstitial Pneumonia) naqshi — "
            "IPF bilan mos keladi."
        ),
        "spirometry": {
            "fev1": "72%",
            "fvc": "65% (restruksiya)",
            "fev1_fvc": "0.88 (restriktiv)",
            "interpretation": (
                "Restriktiv buzilish (FVC pasaygan, FEV₁/FVC normal/oshgan). "
                "DLCO 52% — diffuziya qobiliyati keskin pasaygan."
            ),
        },
        "correct_diagnosis": (
            "Idiopatik o'pka fibrozisi (IPF), UIP naqshi; "
            "restriktiv nafas buzilishi"
        ),
        "guideline": "ATS/ERS/JRS/ALAT IPF tashxis va davolash qo'llanmasi",
    },

    "interstitsial_orta": {
        "id": "interstitsial_orta",
        "name": "Holmatova Zulfiya",
        "age": 45,
        "gender": "ayol",
        "disease_type": "interstitsial",
        "difficulty": "orta",
        "chief_complaints": [
            "Epizodik nafas qisishi (paroksizmal)",
            "Quruq yo'tal",
            "Isitma (37.5-38°C, ayniqsa uy tozalagandan so'ng)",
            "Charchash va holsizlik",
            "Simptomlarning ish joyidan uzoqlashganda yaxshilanishi",
        ],
        "medical_history": (
            "Uy xo'jaligi, qushlar boqadi (kabutar va to'tiqushlar, 5 yildan beri). "
            "Simptomlar 2 yildan beri, avval epizodik, so'ngra doimiy. "
            "Chekmaydigan. Autoimmun kasallik yo'q."
        ),
        "risk_factors": [
            "Qush antigenlari ta'siri (qushparvar)",
            "Organik changga ta'sir",
            "Antigen bilan takroriy kontakt",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "Ikki tomonlama pastki va o'rta bo'laklarda mayda 'velcro' "
                "xirillash; ba'zan squeaks (chiydash) eshitiladi"
            ),
            "perkussiya": "Me'yor",
            "umumiy_holat": "O'rtacha holat, qoniqarli, baraban tayoqlari yo'q",
        },
        "vital_signs": {
            "tana_harorati": "37.6°C",
            "arterial_bosim": "118/74 mm Hg",
            "yurak_urishi": "88 urt/min",
            "nafas_soni": "20 nafas/min",
            "spo2": "95%",
        },
        "lab_results": {
            "uqt": "Leykositlar 11.5×10⁹/L, limfotsitoz",
            "crp": "26 mg/L",
            "esr": "44 mm/soat",
            "abg": "PaO₂ 76 mmHg",
            "balgam_tahlili": (
                "Kabutar tuyoqi praesipitinlari (IgG antitanalar): musbat (+++); "
                "To'tiqush praesipitinlari: musbat (+); "
                "BAL: limfositoz 60%, CD4/CD8 nisbati <1"
            ),
        },
        "imaging_description": (
            "Ko'krak qafasi HRCT: Ikki tomonlama 'xira shisha' (ground-glass opacity), "
            "centrilobular nodulalar, air trapping. "
            "Subplevral saqlangan. Fibroz belgilari minimal. "
            "HP (Hypersensitivity Pneumonitis) bilan mos."
        ),
        "spirometry": {
            "fev1": "68%",
            "fvc": "70%",
            "fev1_fvc": "0.82",
            "interpretation": (
                "Restriktiv-obstruktiv aralash buzilish. "
                "DLCO 68%. Antigen ta'siridan keyin yomonlashadi."
            ),
        },
        "correct_diagnosis": (
            "Giperergik (gipersensitiv) pnevmonit (qush antigeriga bog'liq); "
            "surunkali shakl"
        ),
        "guideline": "ATS/ERS giperergik pnevmonit qo'llanmasi",
    },

    "interstitsial_yuqori": {
        "id": "interstitsial_yuqori",
        "name": "Bekmurodov Islom",
        "age": 50,
        "gender": "erkak",
        "disease_type": "interstitsial",
        "difficulty": "yuqori",
        "chief_complaints": [
            "Nafas qisishi kuchayishi",
            "Terida qizarish va yaralar (eritema nodosum)",
            "Ko'rish buzilishi",
            "Qo'l va oyoq bo'g'imlarida og'riq",
            "Tunda terlash va isitma",
        ],
        "medical_history": (
            "2 yil avval ko'z shifokori uveit tashxisi qo'ygan (immunosupressor davolanish). "
            "Teri shikastlari (eritema nodosum) 1 yil avval boshlangan. "
            "Chekmaydigan. O'zbek kelib chiqishi."
        ),
        "risk_factors": [
            "Sarkoidoz uchun xarakterli yoshdagi erkak",
            "Ko'p organ shikastlanishi (ko'z, teri, o'pka, bo'g'imlar)",
            "Immunosupressiv davolanish tarixi",
        ],
        "physical_exam": {
            "auskultatsiya": (
                "Ikki tomonlama o'rta va pastki bo'laklarda mayda xirillash"
            ),
            "perkussiya": "Me'yor",
            "umumiy_holat": (
                "O'rtacha holat; terida eritema nodosum, "
                "ikki tomonlama hilar limfadenopatiya palpatsiyada"
            ),
        },
        "vital_signs": {
            "tana_harorati": "37.4°C",
            "arterial_bosim": "126/80 mm Hg",
            "yurak_urishi": "86 urt/min",
            "nafas_soni": "18 nafas/min",
            "spo2": "95%",
        },
        "lab_results": {
            "uqt": "Leykositlar 9.2×10⁹/L, limfopeniya",
            "crp": "38 mg/L",
            "esr": "62 mm/soat",
            "abg": "PaO₂ 80 mmHg",
            "balgam_tahlili": (
                "ACE (angiotensin converting enzyme): 128 U/L (me'yor 20-70, oshgan); "
                "Ca²⁺: 2.8 mmol/L (giperkalsiemiya); "
                "BAL: limfositoz, CD4/CD8 >3.5; "
                "Bronxoskopiya biopsiya: kazeoz bo'lmagan granulomalar — "
                "sarkoidozga xos"
            ),
        },
        "imaging_description": (
            "Ko'krak qafasi KT: Ikki tomonlama hilar va mediastinal limfadenopatiya "
            "(BHL — bilateral hilar lymphadenopathy), peribronxovaskular nodulalar, "
            "ikki tomonlama o'rta va pastki bo'laklarda 'shisha-o'tkazuvchan' soya. "
            "Sarkoidoz II bosqich bilan mos."
        ),
        "spirometry": {
            "fev1": "74%",
            "fvc": "72%",
            "fev1_fvc": "0.86",
            "interpretation": (
                "Restriktiv buzilish (FVC pasaygan). "
                "DLCO 74%. Ko'p organ shikastlanishi bilan murakkab."
            ),
        },
        "correct_diagnosis": (
            "Sarkoidoz, II bosqich (BHL + o'pka infiltratsiyasi); "
            "tizimli shikastlanish: ko'z (uveit), teri (eritema nodosum), "
            "bo'g'imlar (artralgiya), giperkalsiemiya"
        ),
        "guideline": "ATS/ERS/WASOG sarkoidoz tashxis va davolash qo'llanmasi",
    },
}
