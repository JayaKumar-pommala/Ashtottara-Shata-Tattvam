# अष्टोत्तरशततत्त्वम्
## The Cosmological and Mathematical Significance of 108

**१०८ — अष्टोत्तरशतम्**

**Integrated mathematical edition · 26 November 2026 · Version 5**  
**Companion:** [अष्टोत्तरशततत्त्वम् — Evidence Ledger](ASHTOTTARA_SHATA_TATTVAM_LEDGER.csv)

### Executive summary

This work brings together the entire investigation initiated by the approximate 108 Sun–Earth and Moon–Earth distance-to-diameter ratios, continuing through the five dimensions of traditional Sanskrit knowledge, the yuga clock, celestial divisions, naming syllables, breath and mantra, the lotus, the sound–space relationship, and the Vedic eight Suns. The central finding is that 108 has exact and intentional uses in particular Sanskrit systems, but their single common origin is not established. The polar solar hypothesis is distinguished from the explicit relationship between Kaśyapa and Mahāmeru.

### Research protocol

- मूलग्रन्थ only: Vedas, Brāhmaṇas, Āraṇyakas, Upaniṣads, epics, Purāṇas, Siddhāntas and other original traditional Sanskrit works where relevant. The Tantra and naming-text leads are explicitly identified as such, not presented as early Vedic Śruti. No commentary is accepted as primary evidence.
- Preserve witnesses, numerical variants, recensions, contexts and chapter numbering separately. Sanskrit excerpts are in Devanagari; translations are working English translations; explanatory equations are editorial unless quoted as a rule.
- A = explicit root-text statement; B = exact mathematical derivation from stated parameters; C = candidate or unresolved textual reading; D = numerical proximity only; X = unsupported/contradicted inference. Context passages are not automatically evidence of 108. Evidence grade and review status are separate.
- No date-fitting to establish an ancient mean constant, no cross-text mixing of incompatible distances, no modern physical-star identifications. Modern ephemeris examples are isolated validation only. Distinguish actual graha mean longitude from śīghrocca, and equal nakṣatra sectors from yogatārā positions.
- Review completion means bounded evaluation, not an exhaustive search of all manuscripts. A closed negative claim may be reopened by better evidence. Previously supplied citations are preserved where available; new numerical checks and selected textual rechecks are explicitly identified.

### गणनाविधिः — Reproducibility within the chapters

Every calculation extension is placed next to its Sanskrit rule or its research question. [Code](code/reproduce.py) and the linked CSV files are machine-readable supporting materials, not a separate appendix. Run `python -m pip install pyswisseph==2.10.3.2` followed by `python code/reproduce.py` from the repository root to regenerate the numerical datasets. Native calculations use only the recorded source constants; modern data use Moshier as validation only. The current edition reproduces the full 2027 hourly scan (8,760 samples), all detected crossings and 108 lunar pāda transits. The previously recorded source and manuscript limitations remain unchanged.

### Contents

| Chapter | Theme |
|---|---|
| 1 | देशः — native astronomical dimensions and orbital measurement |
| 2 | कालः — Vedic year and classical time |
| 3 | ज्योतिषम् — nakṣatra, rāśi, navāṃśa, daśā |
| 4 | ब्रह्माण्डम् — creation, solar names and sacred geography |
| 5 | उपासना — 108 beads, mantras and Upaniṣads |
| 6 | Five-dimensional baseline synthesis |
| 7 | Extended astronomical ratio audit, geometry and validation |
| 8 | Yugas, planetary clock, 108° ayana and 54″ |
| 9 | 108-step circle, nine triangles, naming syllables |
| 10 | 21,600 prāṇas, ajapā and the mālā |
| 11 | Eight-petalled lotus, D9 fixed directions and solar forms |
| 12 | शब्दः खे — sound, space and vāyu |
| 13 | अष्टसूर्याः — eight Suns, abodes and textual mapping |
| 14 | Meru, Dhruva, polar day and seasonal directions |
| 15 | Evidence synthesis, open work and ICRE implications |

---

## १. देशः — Space and astronomical measurement

### 1.1 सूर्यसिद्धान्तः ४.१ — Solar and lunar diameters (D01)

> सार्धानि षट्सहस्राणि योजनानि विवस्वतः ।  
> विष्कम्भो मण्डलस्येन्दोः सहाशीत्या चतुश्शतम् ॥

**Translation:** The diameter of the disc of the Sun is six thousand five hundred yojanas; that of the Moon is four hundred and eighty.

**Explanation:** विष्कम्भ means diameter in this passage. सार्धानि षट्सहस्राणि expresses 6,500 and सहाशीत्या चतुश्शतम् expresses 480. These are the fixed dimensional parameters of this astronomical system, not modern physical measurements. No conversion of the yojana is needed when taking ratios within the same system.

**Evidence:** Direct dimensions; no explicit 108.

### 1.2 सूर्यसिद्धान्तः ४.२–३ — Mean and corrected disc sizes (D01)

> स्फुटस्वभुक्त्या गुणितौ मध्यभुक्त्योद्धृतौ स्फुटौ ।  
> रवेः स्वभगणाभ्यस्तः शशाङ्कभगणोद्धृतः ॥
>
> शशाङ्ककक्षागुणितो भाजितो वाऽर्ककक्षया ।  
> विष्कम्भश्चन्द्रकक्षायां तिथ्याप्ता मानलिप्तिका ॥

**Translation:** The two diameters, multiplied by their respective true daily motions and divided by their mean daily motions, become corrected diameters. The solar diameter is multiplied by its revolution count and divided by the lunar revolution count, or multiplied by the lunar orbit and divided by the solar orbit. The diameter expressed on the lunar orbit, divided by fifteen, gives the disc measurement in arcminutes.

**Explanation:** The text expressly distinguishes मध्यभुक्ति and स्फुटभुक्ति. For a comparison of fixed mean parameters, the correction factor is unity. With the text's lunar orbit of 324,000 yojanas, one arcminute corresponds to 15 yojanas. The lunar mean disc is therefore 480/15 = 32′. The solar mean disc is (6500/15) × (324000/4331500) = 32.413713′.

The result near 108 follows from the roughly half-degree disc sizes. It does not demonstrate that 108 was a deliberate spatial constant.

**Evidence:** Direct computational rule; derived mean disc sizes.

### 1.3 सूर्यसिद्धान्तः १२.८१–८२ — Derivation of orbits (D01)

> कल्पोक्तचन्द्रभगणा गुणिताः शशिकक्षया ।  
> आकाशकक्षा सा ज्ञेया करव्याप्तिस्तथा रवेः ॥
>
> सैव यत्कल्पभगणैर्भक्ता तद्भ्रमणं भवेत् ।  
> कुवासरैर्विभज्याह्नः सर्वेषां प्राग्गतिः स्मृता ॥

**Translation:** The lunar revolutions stated for a kalpa, multiplied by the lunar orbit, give what is called the circumference of space and the reach of the Sun's rays. Dividing that by the revolutions of a body in a kalpa gives its circuit; dividing by the terrestrial days gives the daily eastward motion [in linear measure].

**Explanation:** The text derives an orbit from revolution counts. Using its own lunar orbit and revolution constants, the solar orbit is 324,000 × 57,753,336 / 4,320,000 = 4,331,500.2 yojanas. The stated solar circumference is the rounded value 4,331,500. No assumption of a 108 distance ratio is required.

**Evidence:** Direct orbital derivation, not evidence of a prescribed 108.

### 1.3.1 Complete आकाशकक्षा reconstruction

For the SS rule in 12.81–82, a kalpa contains 1,000 mahāyugas. The lunar circuit is multiplied by the lunar revolution count for the kalpa; dividing by the solar revolution count recovers the solar circuit. Units: yojanas throughout; revolution counts are dimensionless.

- SS: 324,000 × 57,753,336,000 = 18,712,080,864,000,000; dividing by 4,320,000,000 gives 4,331,500.2, rounded to 4,331,500 in the stated table.
- BSS: 324,000 × 57,753,300,000 = 18,712,069,200,000,000; dividing by 4,320,000,000 gives 4,331,497.5. This is a reconstruction using the previously recorded reading of BSS 21.11, not a newly collated edition.
- Āryabhaṭa: 216,000 × 57,753,336 / 4,320,000 = 2,887,666.8. Scaling both revolution counts by 1,000 leaves this ratio unchanged; the scaled sky number is arithmetic only, not a separate claimed textual kalpa rule.

| System | Lunar circuit | Lunar revolutions × 1,000 | Solar revolutions × 1,000 | Product | Solar circuit |
| --- | --- | --- | --- | --- | --- |
| Surya Siddhanta | 324,000 | 57,753,336,000 | 4,320,000,000 | 18712080864000000 | 4,331,500.2 |
| Brahmasphutasiddhanta | 324,000 | 57,753,300,000 | 4,320,000,000 | 18712069200000000 | 4,331,497.5 |
| Aryabhatiya | 216,000 | 57,753,336,000 | 4,320,000,000 | 12474720576000000 | 2,887,666.8 |

[Machine-readable calculation](data/orbital_reconstruction.csv).

### 1.4 सूर्यसिद्धान्तः १२.८४–८६ — Circumference, radius and height (D01)

> कक्षा भूकर्णगुणिता महीमण्डलभाजिता ।  
> तत्कर्णा भूमिकर्णोना ग्रहोच्च्यं स्वं दलीकृताः ॥

Relevant numerical excerpts from १२.८५–८६:

> खत्रयाब्धिद्विदहनाः कक्षा तु हिमदीधितेः ।
>
> ततोऽर्कबुधशुक्राणां खखार्थैकसुरार्णवाः ॥

**Translation:** Multiply an orbit's circumference by the Earth's diameter and divide by the Earth's circumference to obtain its diameter; subtract the Earth's diameter and halve to obtain the body's elevation. The numerical excerpts give the lunar orbit and the common orbit assigned to the Sun, Mercury and Venus respectively.

**Explanation:** The text encodes the lunar circumference as 324,000 and the solar circumference as 4,331,500. It distinguishes the elevation above Earth from the radial distance measured from Earth's centre. In १.५९ the text gives an Earth-circumference rule equivalent to using √10 for π; the same constants may also be compared using ordinary circular geometry. These are alternative conversions of one dataset, not independent witnesses.

| Body | Orbital circumference (yojana) | Diameter (yojana) | Radius/diameter, C/(2πD) | Native √10 conversion |
|---|---:|---:|---:|---:|
| सूर्य | 4,331,500 | 6,500 | 106.0584 | 105.3647 |
| चन्द्र | 324,000 | 480 | 107.4296 | 106.7269 |

For an exact ratio of 108 the respective radial distances would have to be 702,000 and 51,840 yojanas. In circular geometry the equivalent circumference-to-circumference ratio is 216, and the orbital diameter-to-body-radius ratio is 432. None of these equivalent forms is an independent confirmation. No exact 108 appears in these mean results.

**Source for 1.1–1.4:** [सूर्यसिद्धान्तः — Sanskrit Documents](https://sanskritdocuments.org/~sanskrit/doc_trial/fortransfer/Narayana/sUryasiddhAnta_sa.html).

### 1.5 महाभास्करीयम् ५.२–५ — Mean distances (D02)

Numerical excerpts from ५.२:

> पञ्चाष्टभूतरन्ध्रेषुवेदाः
>
> सप्तपर्वतरामाब्धिगुणसंख्या

**Translation:** These are word-number encodings of the solar and lunar distances, respectively.

**Explanation:** Read the digits in least-significant-first order. The critical edition gives 459,585 and 34,377 yojanas; the diameter parameters are 4,410 and 315. Their ratios are 104.214286 and 109.133333. Another witness reads पञ्चाष्टरन्ध्रभूतेषुवेदाः, which decodes to 455,985 and gives a solar ratio of 103.397959. Preserve the variant rather than harmonizing it. This belongs to the Āryabhaṭa computational family, so the agreement with Āryabhaṭīya is not independent observational evidence.

**Sources:** [Critical edition](https://sa.wikisource.org/wiki/महाभास्करीयम्); [alternate digital witness](https://sa.wikisource.org/wiki/महाभास्करीयम्_(परमेश्वरकृतकर्मदीपिकाव्याख्यासहितम्)). Only base-text readings are used.

### 1.6 भागवतम् ५.२१.१२; ५.२४.२ — Purāṇic measures (D03–D04)

Relevant excerpts:

> चतुस्त्रिंशल्लक्षयोजनान्यष्टशताधिकानि
>
> योजनायुतम् ... द्वादशसहस्रं सोमस्य त्रयोदशसहस्रं राहोः

**Translation:** Thirty-four lakh yojanas plus eight hundred; [the solar extent is] ten thousand yojanas, Soma's twelve thousand, and Rāhu's thirteen thousand.

**Explanation:** The first passage describes the solar chariot's travel in a muhūrta: 3,400,800 yojanas. The second describes disc extents. A path length around a Purāṇic world structure is not automatically an Earth-centred mean radius. Other same-text separations (5.20.43 and 5.22.8) also refer to distinct geometrical quantities. It is not legitimate to combine them with Siddhāntic orbits to manufacture 108.

**Sources:** [5.21](https://srimad-bhagavatam.vidhyamitra.com/5/21/), [5.24.2](https://vedabase.io/en/library/sb/5/24/2/). Sanskrit only.

### 1.7 ब्रह्माण्डपुराणम् पूर्वभागः २१.७–८, ६९ — Body circumference and solar circuit (D04)

Relevant excerpts:

> नवयोजनसाहस्रो विस्तारो भास्करस्य तु ।  
> विस्तारात्त्रिगुणश्चास्य परिणाहस्तु मण्डले ॥
>
> विष्कम्भमण्डलाच्चैव भास्कराद्द्विगुणः शशी ।

**Translation:** The extent of the Sun is nine thousand yojanas; its circumference in the disc is three times its extent. The Moon is twice the Sun in disc diameter.

**Explanation:** Solar diameter 9,000, circumference 27,000; lunar diameter 18,000 under this witness. The reviewed southern solar circuit (21.69) is 94,500,000 yojanas, or 3,500 solar circumferences. It is not 216, and the path has its own cosmological geometry.

**Source:** [ब्रह्माण्डपुराणम्, chapter 21](https://sa.wikisource.org/wiki/ब्रह्माण्डपुराणम्/पूर्वभागः/अध्यायः_२१).

**Dimension conclusion:** Mean dimensions and computational geometry are established. An intended 108 spatial ratio is not established.

## २. कालः — Time and astronomical cycles

### 2.1 गोपथब्राह्मणम् १.५.५ — The year (T03)

Vedic prose excerpt:

> दश च ह वै सहस्राण्यष्टौ च शतानि संवत्सरस्य मुहूर्ता इति ।

**Translation:** There are indeed ten thousand and eight hundred muhūrtas of the year.

**Explanation:** In the schematic year, 360 days × 30 muhūrtas = 10,800 = 108 × 100. The surrounding passage associates the subdivisions of the year with enumerations of the human body. This is a textual correspondence, not proof of a physiological count or an astronomical distance. The factor 108 is an arithmetic reduction of the stated 10,800, not an explicit standalone instruction in this sentence.

**Source:** [Gopatha Brāhmaṇa, 1.5.5](https://sa.wikisource.org/wiki/गोपथब्राह्मणम्).

### 2.2 शतपथब्राह्मणम् १०.४.३.१९–२० — Year and altar (T01, C01)

Vedic prose excerpt:

> दश च सहस्राण्यष्टौ च शतानि भवन्त्येतावन्तो हि संवत्सरस्य मुहूर्ताः ।

**Translation:** They amount to ten thousand and eight hundred, for such is the number of muhūrtas of the year.

**Explanation:** The passage identifies the count of space-filling altar bricks with the muhūrta count of the year. The count of 10,800 and the equivalence between time and the altar are explicit. The division by 100 to obtain 108 is derived. The 360-day year here is a schematic year, not a statement that the observed tropical year lasts exactly 360 days.

**Source:** [Mādhyandina Śatapatha, 10.4.3](https://sa.wikisource.org/wiki/शतपथब्राह्मणम्/काण्डम्_१०/अध्यायः_४/ब्राह्मण_३).

### 2.3 शतपथब्राह्मणम् १०.४.२.२३–२७ — Metres, time and the Moon (T02, C01)

Prose excerpts:

> ता अष्टाशतमेव शतानि पङ्क्तयोऽभवन् ।
>
> दश च सहस्राण्यष्टौ च शतान्यशीतीनामभवन् ।
>
> एष स चन्द्रमाः ।

**Translation:** They amounted to precisely 108 hundreds of paṅktis. They amounted to ten thousand and eight hundred groups of eighty. This is the Moon.

**Explanation:** The passage associates the metrical structure with the year. Each of the two textual groups (Ṛc, and Yajus plus Sāman) is reckoned as 12,000 bṛhatīs, or 432,000 syllables at 36 per bṛhatī. With 40 per paṅkti this is 10,800 paṅktis in each group. Both groups together give 864,000 syllables = 10,800 × 80. The text links the groups of eighty with muhūrtas, and identifies an ascending figure with the Moon. This establishes a structured time–metre–cosmos correspondence, not the Moon's diameter or distance. The first paṅkti count occurs in section 23 and the corresponding count is repeated in 24.

**Source:** [Mādhyandina Śatapatha, 10.4.2](https://sa.wikisource.org/wiki/शतपथब्राह्मणम्/काण्डम्_१०/अध्यायः_४/ब्राह्मण_२).

### 2.4 विष्णुपुराणम् १.३.१२–१३ — Yuga lengths (T04)

Excerpt:

> चत्वारि त्रीणि द्वै चैकं कृतादिषु यथाक्रमम् ।

**Translation:** Four, three, two and one, respectively, for the ages beginning with Kṛta [in thousands of divine years, in context].

**Explanation:** With the corresponding dawn and twilight durations in the following verse, the divine-year counts are 4,800, 3,600, 2,400 and 1,200. Under the conventional 360 human years per divine year, the totals are as follows. The conversion is not stated in this excerpt itself.

| Yuga | Human years | Multiple of 108 |
|---|---:|---:|
| कृत | 1,728,000 | 16,000 |
| त्रेता | 1,296,000 | 12,000 |
| द्वापर | 864,000 | 8,000 |
| कलि | 432,000 | 4,000 |
| Total | 4,320,000 | 40,000 |

The Vāyupurāṇa 57.32 also gives the 4,320,000 total. The factors of 108 in this table are derived, not a causal doctrine stated in the quoted verse.

**Sources:** [Viṣṇupurāṇa 1.3](https://sa.wikisource.org/wiki/विष्णुपुराणम्/प्रथमांशः/अध्यायः_३); [Vāyupurāṇa 57](https://sa.wikisource.org/wiki/वायुपुराणम्/पूर्वार्धम्/अध्यायः_५७).

### 2.5 महाभास्करीयम् ७.१ — Explicit factor of 108 (T05)

Half-verse:

> शतमष्टोत्तरं भानोश्चतुर्भिरयुतैर्हतम् ।

**Translation:** For the Sun, one hundred increased by eight, multiplied by four ten-thousands.

**Word analysis:** शतम् = 100; अष्टोत्तरम् = increased by eight; भानोः = of the Sun; चतुर्भिः = four; अयुतैः = ten-thousands; हतम् = multiplied.

**Explanation:** In the context of युगभगण (revolutions in a yuga), the formula is 108 × 4 × 10,000 = 4,320,000. This is the strongest direct astronomical use of the number 108 identified in the selected study: the author explicitly uses 108 as a numerical factor. It is not a distance, nor does the verse say that the factor was chosen because of its sacred status. Metrical convenience is also possible.

**Source:** [Mahābhāskarīya, chapter 7, verse 1](https://sa.wikisource.org/wiki/महाभास्करीयम्_(परमेश्वरकृतकर्मदीपिकाव्याख्यासहितम्)).

**Dimension conclusion:** 10,800 muhūrtas and the explicit 108 factor in the solar revolution count are established. They do not establish an astronomical origin of the sacred number.

## ३. ज्योतिषम् — Celestial divisions

### 3.1 सूर्यसिद्धान्तः १२.२५ — Twelve and twenty-seven (J01, C04)

> पुनर्द्वादशधात्मानं व्यभजद्राशिसंज्ञकम् ।  
> नक्षत्ररूपिणं भूयः सप्तविंशात्मकं वशी ॥

**Translation:** The sovereign divided himself again into twelve parts called rāśis, and further into twenty-seven forms of nakṣatras.

**Explanation:** The original verse specifies both counts. Under equal divisions of the circle, 12 rāśis give 30° each and 27 nakṣatras give 13°20′ each. The verse does not itself specify four pādas or the number 108; those follow from further rules. This equal-sector scheme should not be substituted for actual principal-star or yogatārā positions.

**Source:** [Sūryasiddhānta 12.25](https://sanskritdocuments.org/~sanskrit/doc_trial/fortransfer/Narayana/sUryasiddhAnta_sa.html).

### 3.2 बृहज्जातकम् १.४ — Nine quarters in each sign (J03)

Relevant half-verse (digital witness reading):

> मेषाश्विप्रथमा नवऋक्षचरणाश्चक्रस्थिता राशयो

**Translation:** The rāśis situated in the circle, beginning with Meṣa and Aśvinī, consist of nine nakṣatra quarters each.

**Explanation:** नव = nine; ऋक्ष = nakṣatra; चरण = quarter. Twelve signs × nine quarters = 108 quarters. A common alternate spelling is नवर्क्षचरणाः. This is a textual rule for the relationship between rāśis and nakṣatra divisions. The 108 count is derived directly from the rule; the half-verse does not use the numeral 108 itself.

**Source:** [Bṛhajjātaka 1.4](https://www.wisdomlib.org/hinduism/book/brihat-jataka-by-varahamihira-sanskrit-english/d/doc1501567.html).

### 3.3 बृहत्पाराशरहोराशास्त्रम् ६.१२ — Navāṃśa (J02)

Excerpt:

> नवांशेशाश्चरे तस्मात्स्थिरे तन्नवमादितः ।  
> उभये तत्पंचमादेरिति

**Translation:** For a movable sign, the navāṃśa lords begin from that sign itself; for a fixed sign, from the ninth from it; for a dual sign, from its fifth.

**Explanation:** A rāśi has nine equal navāṃśas. Each is 30°/9 = 3°20′. The full circle has 12 × 9 = 108 such divisions. The sign-lord assignment is cyclic; this is not a physical distance measurement.

**Sources:** [Chapter 6](https://sa.wikisource.org/wiki/बृहत्पाराशरहोराशास्त्र_06), [chapter 49](https://sa.wikisource.org/wiki/बृहत्पाराशरहोराशास्त्र_49).

### 3.4 बृहत्पाराशरहोराशास्त्रम् ४६.८८ — Nakṣatra-pāda computational rule (J03)

> गततारास्त्रिभिर्भक्ताः शेषं चैव चतुर्गुणम् ।  
> वर्तमानपदेनाढ्यं राशीनामंशको भवेत् ॥

**Translation:** Divide the elapsed nakṣatras by three, multiply the remainder by four and add the current pāda; this gives the corresponding sign-division.

**Explanation:** Let n be the number of elapsed nakṣatras, starting at zero, and p the current quarter (1–4). The text's cyclic sign index is 4(n mod 3) + p. Three nakṣatras contain twelve quarters. In the 27-nakṣatra system, 27 × 4 = 108. This equals 12 × 9. Each division is 200 arcminutes. The two descriptions represent the same angular partition, not two independent proofs of a cosmological law. Earlier verses 46.60–64 enumerate quarters one through four.

**Source:** [BPHS chapter 46](https://sanskritdocuments.org/doc_z_misc_sociology_astrology/par4650.html).

### 3.5 ब्रह्माण्डपुराणम् पूर्वभागः २१.१४५–१४६ — Fractional positions (J04)

Excerpts, preserving the digital witness spacing:

> कृत्तिकानां यदा सूर्यः प्रथमां शगतो भवेत् ।
>
> विशाखानां तदा ज्ञेयश्चतुर्थांश निशाकरः ।

**Translation:** When the Sun is in the first portion of Kṛttikā, the Moon is to be understood as in the fourth portion of Viśākhā.

**Explanation:** The following verse mentions the third portion of Viśākhā. These phrases directly attest fractional nakṣatra locations in the cosmological account. They do not alone define every one of the 108 divisions or fix a historical date. प्रथमां श is segmented as प्रथमांश in the report; no silent change to the witness is made here.

**Source:** [Brahmāṇḍapurāṇa 21](https://sa.wikisource.org/wiki/ब्रह्माण्डपुराणम्/पूर्वभागः/अध्यायः_२१).

### 3.6 बृहत्पाराशरहोराशास्त्रम् ४६.१९–२० — अष्टोत्तरी दशा (J05)

> सूर्यश्चन्द्रः कुजः सौम्यः शनिर्जीवस्तमो भृगुः ।  
> एते दशाधिपा विप्र ज्ञेयाः केतुं विना ग्रहाः ॥
>
> रसाः पञ्चेन्दवो नागाः सप्तचन्द्राश्च खेन्दवः ।  
> गोऽब्जाः सूर्याः कुनेत्राश्च रव्यादीनां दशासमाः ॥

**Translation:** The Sun, Moon, Mars, Mercury, Saturn, Jupiter, Rāhu and Venus are the lords of the periods, excluding Ketu. The durations for these beginning with the Sun are expressed through the following numerical words.

**Explanation:** The word-number encodings give, in the order stated:

| Graha | Years |
|---|---:|
| सूर्य | 6 |
| चन्द्र | 15 |
| कुज | 8 |
| बुध | 17 |
| शनि | 10 |
| गुरु | 19 |
| राहु | 12 |
| शुक्र | 21 |
| Total | **108** |

The scheme is named अष्टोत्तरी in the chapter. This is a conditional astrological period system; it is not a physical orbital cycle of the planets. No link from this 108-year sum to a 108-distance ratio is asserted.

**Source:** [BPHS chapter 46](https://sanskritdocuments.org/doc_z_misc_sociology_astrology/par4650.html).

**Dimension conclusion:** The 108 equal angular divisions and the 108-year Aṣṭottarī scheme are exact within their respective rules. The earliest historical formulation and manuscript chronology are still open.

## ४. ब्रह्माण्डम् — Cosmic structure and sacred geography

### 4.1 ऋग्वेदः १०.१९०.३ — Creation of the celestial worlds (context)

> सूर्याचन्द्रमसौ धाता यथापूर्वमकल्पयत् ।  
> दिवं च पृथिवीं चान्तरिक्षमथो स्वः ॥

**Translation:** The arranger fashioned the Sun and Moon as before, and heaven, Earth, the intervening space, and also svar (the luminous heavenly realm).

**Explanation:** The verse brings the Sun, Moon, Earth and the cosmic regions into a common creation account. यथापूर्वम् means 'as before'. The preceding verse describes the year and day and night. The mantra does not specify numbers, distances or a detailed geometrical layout; it is a cosmological context, not evidence for 108.

**Source:** [Rigveda 10.190.3, Sanskrit text](https://vedshala.org/rigveda/10/190/3).

### 4.2 सूर्यसिद्धान्तः १२.२३–२५ — Creation and celestial division (C04)

Relevant excerpt from १२.२४:

> अग्नीषोमौ भानुचन्द्रौ ततस्त्वङ्गारकादयः ।

**Translation:** Agni and Soma, the Sun and Moon; thereafter those beginning with Mars.

**Explanation:** The passage presents the luminaries and planets in a creation sequence, followed by the twelvefold and twenty-sevenfold divisions quoted in section 3.1. This is a direct connection between the creation account and the celestial divisions. The number 108 and a universal spatial relation are not stated.

**Source:** [Sūryasiddhānta chapter 12](https://sanskritdocuments.org/~sanskrit/doc_trial/fortransfer/Narayana/sUryasiddhAnta_sa.html).

### 4.3 महाभारतम् आरण्यकपर्व ३.३ — 108 solar names (C02, U01)

Selected verses from the solar hymn:

> सूर्योऽर्यमा भगस्त्वष्टा पूषाऽर्कः सविता रविः ।  
> गभस्तिमानजः कालो मृत्युर्धाता प्रभाकरः ॥
>
> पृथिव्यापश्च तेजश्च खं वायुश्च परायणम् ।  
> सोमो बृहस्पतिः शुक्रो बुधोऽङ्गारक एव च ॥

Declaration of count, excerpt from ३.३.२९:

> नाम्नामष्टशतं पुण्यं शक्रेणोक्तं महात्मना ।

**Translation:** Sūrya, Aryaman, Bhaga, Tvaṣṭṛ, Pūṣan, Arka, Savitṛ, Ravi, the radiant one, the unborn, time, death, Dhātṛ and the maker of light; Earth, waters, radiance, space, air and the ultimate refuge; Soma, Bṛhaspati, Śukra, Budha and Aṅgāraka. [This] sacred hundred and eight names were spoken by the great Śakra.

**Explanation:** The hymn includes terrestrial, celestial, divine and temporal categories within the enumeration of Sūrya. Its declaration of 108 names is explicit. This is a particularly relevant bridge between cosmology and devotion, but does not give a distance or diameter. The declared count is not a recension-specific audit of every compound name. Another witness attributes the names to Svayambhū, rather than Śakra; the readings should not be harmonized.

**Sources:** [3.3.29](https://www.wisdomlib.org/hinduism/book/mahabharata-sanskrit/d/doc975198.html); [Southern chapter witness](https://sa.wikisource.org/wiki/महाभारतम्-03-आरण्यकपर्व-003).

### 4.4 देवीभागवतपुराणम् ७.३०.८२–८६ — Sacred locations and Devī forms (C03)

Excerpts:

> सूर्यबिम्बे प्रभा नाम
>
> इमान्यष्ट शतानि स्युः पीठानि जनमेजय ।
>
> नामाष्टशतमुत्तमम्

**Translation:** In the solar disc, [she is] named Prabhā. These are the hundred and eight sacred seats, O Janamejaya. [These are] the excellent hundred and eight names.

**Explanation:** The passage joins sacred locations and manifestations of Devī; one designation is situated in the Sun's disc. The declared total of 108 is explicit, although the number of distinct geographic coordinates has not been independently audited. It does not establish a physical relation of the solar diameter and distance.

**Source:** [Devībhāgavata 7.30](https://sa.wikisource.org/wiki/देवीभागवतपुराणम्/स्कन्धः_०७/अध्यायः_३०).

### 4.5 Year, altar and the Moon (C01)

See sections 2.2–2.3 for the original Śatapatha passages and translations. These are shared textual witnesses, not additional independent attestations. Their explicit equivalence concerns cosmic time, the altar and metrical counts.

**Dimension conclusion:** The selected original texts connect cosmic structures, celestial enumeration and sacred geography. A single 108-based law governing all cosmic geometry is not stated.

## ५. उपासना — Worship and sacred enumeration

### 5.1 शिवपुराणम् वायवीयसंहिता उत्तरभागः १४.४० — Preference for 108 beads (U07)

> अष्टोत्तरशतं माला तत्र स्यादुत्तमोत्तमा ।  
> शतसंख्योत्तमा माला पञ्चाशद्भिस्तु मध्यमा ॥

**Translation:** A mālā of one hundred and eight is the highest of the excellent; one numbering a hundred is excellent, and one with fifty is intermediate.

**Explanation:** The preference for 108 is explicit in the text. Other bead counts are recognized; thus 108 is not a universal requirement for every mālā. The verse does not explain the choice through solar or lunar distances or celestial divisions.

**Edition note:** The linked Sanskrit Wikisource edition numbers this verse 40. The previous report and illustrations cited 39; the locator is corrected here for this particular witness.

**Source:** [Śivapurāṇa, Vāyavīyasaṃhitā, Uttarabhāga 14](https://sa.wikisource.org/wiki/शिवपुराणम्/संहिता_७_(वायवीयसंहिता)/उत्तर_भागः/अध्यायः_१४).

### 5.2 देवीभागवतपुराणम् ११.४.३८–३९ — Rudrākṣa alternatives (U02)

Excerpt:

> अष्टोत्तरशतैर्माला पञ्चाशद्‌भिः षडानन ।  
> अथवा सप्तविंशत्या कृत्वा रुद्राक्षमालिकाम्

**Translation:** O six-faced one, having made a rudrākṣa garland of one hundred and eight, or fifty, or alternatively twenty-seven beads …

**Explanation:** The alternatives are 108, 50 and 27. The continuation mentions wearing and japa. The fifty-bead alternative must not be changed to fifty-four for numerical symmetry. Although 108 = 4 × 27, that arithmetic relation is not supplied as the reason for the choice. A 109th guru bead is not specified in this excerpt.

**Source:** [Devībhāgavata 11.4](https://sa.wikisource.org/wiki/देवीभागवतपुराणम्/स्कन्धः_११/अध्यायः_०४).

### 5.3 रुद्राक्षजाबालोपनिषद् १७ — Sacred thread (U03)

Excerpt:

> अष्टोत्तरशतैर्मालामुपवीतं प्रकल्पयेत् ।

**Translation:** One should prepare a garland of one hundred and eight as an upavīta (sacred thread).

**Explanation:** The passage directly prescribes a 108-bead garland in a wearing context. It is not identical to a rule requiring every mantra to be repeated 108 times.

**Source:** [Rudrākṣajābāla Upaniṣad](https://sanskritdocuments.org/doc_upanishhat/rudrakshajabala.html).

### 5.4 ब्रह्माण्डपुराणम् उत्तरभागः ४३.३१–३२ — Mantra repetitions (U04)

Excerpt:

> अष्टोत्तरशतं मन्त्रं जप्त्वा निद्रामथाविशेत् ।

**Translation:** Having recited the mantra one hundred and eight times, one should then enter sleep.

**Explanation:** The text explicitly prescribes 108 repetitions in this initiation-related context. The next verse prescribes 1,008 in the event of an unfavourable dream. The instruction is therefore a contextual ritual prescription rather than a universal astronomical law.

**Source:** [Brahmāṇḍapurāṇa, Uttarabhāga 43](https://sa.wikisource.org/wiki/ब्रह्माण्डपुराणम्/उत्तरभागः/अध्यायः_४३).

### 5.5 मुक्तिकोपनिषद् १.२९ — The 108 Upaniṣads (U05)

> विदेहमुक्ताविच्छा चेदष्टोत्तरशतं पठ ।  
> तासां क्रम सशान्तिं च श्रुणु वक्ष्यामि तत्त्वतः ॥

**Translation:** If you desire liberation beyond the body, read the hundred and eight. Hear their order together with their peace invocations; I shall explain it truly.

**Explanation:** In the Rāma–Hanumān dialogue, the surrounding passage gives a graduated programme of Upaniṣad study. The following verses enumerate the traditional canon of 108. This is direct evidence for a recognized 108-text canon, not a claim that only 108 Upaniṣads ever existed, nor that the canon dates to the earliest Vedic period. The second line retains the spelling of the linked witness.

**Source:** [Muktikopaniṣad 1.29–40](https://sanskritdocuments.org/doc_upanishhat/muktika.html?lang=sa).

### 5.6 छान्दोग्योपनिषद् ८.६.६; कठोपनिषद् २.३.१६ — Negative control (U06)

Shared excerpt:

> शतं चैका च हृदयस्य नाड्यः ।

**Translation:** There are one hundred and one nāḍīs of the heart.

**Explanation:** The number explicitly stated here is 101, not 108. These texts cannot support the popular claim that the Upaniṣads say there are 108 heart nāḍīs. Any alternate traditional count requires a different, separately verified primary passage. This is included to guard against selective quotation.

**Sources:** [Chāndogya 8](https://sa.wikisource.org/wiki/छान्दोग्योपनिषद्/अध्यायः_८); [Kaṭha 2.3](https://sa.wikisource.org/wiki/कठोपनिषत्/द्वितीयोध्यायः/तृतीयवल्ली).

**Dimension conclusion:** 108 is explicitly prescribed in sacred enumeration, a mālā, mantra recitation, and a traditional canon. The passages do not state that these customs derive from physical astronomical ratios.

## ६. Consolidated evidence and completion status

| Dimension | Status (selected corpus) | Strongest result | Nature of evidence |
|---|---|---|---|
| देशः | Reviewed; proposed ratio not established | Solar and lunar mean disc and orbit rules | Quantitative; proximity to 108 is insufficient |
| कालः | Completed | 10,800 muhūrtas; 108 × 40,000 revolutions | Direct counts and explicit multiplication |
| ज्योतिषम् | Completed | 27 × 4 = 12 × 9 = 108; Aṣṭottarī | Exact derivations from rules |
| ब्रह्माण्डम् | Completed | 108 solar names, Devī pīṭhas, year–altar correspondence | Direct enumerations and correspondences |
| उपासना | Completed | 108 beads, repetitions and Upaniṣads | Direct prescriptions and canon |

### Final synthesis

The original Sanskrit texts establish the deliberate use of 108 in specific astronomical computations, celestial divisions and Hindu sacred practices. Particularly strong examples are महाभास्करीय ७.१, which explicitly multiplies 108 by 40,000, and शिवपुराण १४.४० in the linked witness, which explicitly ranks the 108-bead mālā highest. The 108-part celestial grid is an exact mathematical result of primary-text rules. The 10,800-muhūrta year is an explicit calendrical count and an exact multiple of 108.

These findings must be distinguished from the separate hypothesis that 108 was chosen because the Sun and Moon are approximately 108 respective diameters away. A realistic apparent disc size near half a degree naturally yields such a ratio. The selected original passages do not establish an intentional exact 108 mean distance ratio, its causal link to sacred practice, or a single law unifying the five dimensions (ledger S01). The sacred significance of 108 does not depend on proving that hypothesis.


---

## ७. Expanded astronomical audit — 108 as an observed ratio, not a demonstrated ancient constant

### 7.1 Geometry and terminology

The initial shared illustration describes 108 solar diameters between Earth and Sun and 108 lunar diameters between Earth and Moon on 18 April 2027. It also describes the approximately 400-fold scale relation, equal apparent disc sizes, and total versus annular eclipse geometry. Its disclaimer is crucial: it does not claim the sky is the historical origin of the sacred number.

Let `r` be centre-to-centre distance, `D` a body's diameter, `C` the circumference of a circular approximation to its orbit, and `P` its own circumference. In Sanskrit sources कर्ण may denote a distance or a diameter depending on the operation; कक्षा is a circuit, विष्कम्भ or व्यास a diameter, परिधि a circumference, बिम्बमान a disc measure. ग्रहोच्च्य in SS 12.84 is height above Earth's surface, not centre distance.

For a circular model, C = 2πr and P = πD. If r/D = 108, then:

| Quantity | Target |
|---|---:|
| Radial distance / body diameter | 108 |
| Radial distance / body radius | 216 |
| Orbital diameter / body diameter | 216 |
| Orbital diameter / body radius | 432 |
| Orbital circumference / body circumference | 216 |
| Orbital circumference / body diameter | 216π ≈ 678.584 |

These are equivalent statements, not six independent evidences. An instantaneous Earth–Sun distance is not a whole orbital circumference; multiplying an instantaneous elliptical radius by 2π does not give the actual circumference of the ellipse.

For a sphere the observed angular diameter is θ = 2 asin(D/(2r)). With r/D = 108 the exact spherical-disc value is 31′49.86614″. For a flat disc perpendicular to the line of sight, 2 atan(1/216) gives 31′49.84567″. Small-angle approximation gives 31′49.85932″. The native linear scale 3438 gives 31′50″. A realistic disc near half a degree automatically yields a distance ratio near 108. This is the principal null hypothesis against intentional 108.

### 7.2 Mean systems, not selected dates

| System and conversion | Solar r/D | Lunar r/D | Interpretation |
|---|---:|---:|---|
| सूर्यसिद्धान्त, circular π | 106.058406 | 107.429587 | One dataset |
| सूर्यसिद्धान्त, 3438 linear scale | 106.066 | 107.4375 | Same data; rounded angular scale |
| सूर्यसिद्धान्त, पृथ्वी circumference rule √10 | 105.364659 | 106.726871 | Same data; SS 1.59 + 12.84 |
| आर्यभटीय, circular π | 104.214613 | 109.134818 | Aryabhata family |
| महाभास्करीय, stated distances | 104.214286 | 109.133333 | Same family, not new independent observation |
| महाभास्करीय alternate solar reading | 103.397959 | 109.133333 | Variant retained |
| ब्राह्मस्फुटसिद्धान्त, reconstructed orbit | 105.700588 | 107.429587 | Shared 324,000 lunar circuit convention |
| रोमक, reported mean discs 30′ and 34′ | 114.59156 | 101.11020 | Common small-angle conversion; reading to be checked |

**आर्यभटीय १.६–७ (excerpts):**

> शशिराशयस् ठ चक्रं ते अंशकलायोजनानि यवञगुणास् ।
>
> ञिला भूव्यासोऽर्केन्द्वोर्घ्रिञा गिण ।

Working translation: the angular units of the lunar circuit are related to yojanas by the stated numerical factor; the coded diameters are Earth 1,050, Sun 4,410, Moon 315. With 10 yojanas per arcminute, lunar circumference = 216,000; solar circumference = 216,000 × 57,753,336 / 4,320,000 = 2,887,666.8. The second quotation is an excerpt, not a complete metrical verse. Source: [गीतिका](https://sa.wikisource.org/wiki/आर्यभटीयम्/पादः_१).

**महाभास्करीय ५.४–५ (excerpts from prior transcription):**

> दिग्वेदसागरा भानोरिन्दोस्तिथिहुताशनाः ।
>
> विष्कम्भार्धहतौ व्यासौ स्फुटयोजनभाजितौ ।
> भवतस्तौ कलाव्यासावुष्णशीतलतेजसोः ॥

Working translation: the encoded disc diameters belong to the Sun and Moon; the diameters multiplied by the reference radius and divided by corrected distances give their angular diameters in kalās. This is a native computational route to angular size. Retain the edition-specific wording for future collation; the arithmetic values are from the earlier report, not a new manuscript inspection.

**ब्राह्मस्फुटसिद्धान्त २१.११, ३२ (excerpts previously identified):**

> अम्बरयोजनपरिधिः शशिभगणाः शून्यखखजिनाग्निगुणाः ।
>
> यस्य भगणैर्विभक्तास्तत्कक्षाऽर्को भषष्ट्यंशः ॥
>
> शशिवसुतिथिभिः … यमपक्षशररसैः … शून्यवसुवेदैः ।

Working translation: the lunar revolution count times the encoded lunar circuit gives the celestial circuit; divide by a body's revolutions for its orbit. The diameter codes specify Earth 1,581, Sun 6,522, Moon 480. Reconstruction from lunar revolutions 57,753,300 and solar revolutions 4,320,000 gives C☉ = 4,331,497.5. The reconstruction is inherited from the earlier review; a fresh independent edition collation was not completed in this consolidation. [Source catalogue](https://sa.wikisource.org/wiki/ब्राह्मस्फुटसिद्धान्तः).

**पञ्चसिद्धान्तिका ८.१३, १५:** the earlier discussion reported `मध्यममानं त्रिंशद् भानोः शशिनश्चतुस्त्रिंशत्` (30′ Sun, 34′ Moon) and a mean-to-true daily-motion correction. Preserve as a textual lead; do not call 3438 a native Romaka radius, average the two discs as evidence, or count that average as another witness. A specific edition and verse must be reopened before freezing this reading. The same applies to the proposed Vaṭeśvara lunar-circuit reading `कक्ष्या शशिनो दिग्घा भगणकला` (216,000) and Siddhāntaśiromaṇi orbit-rule quotation: the earlier discussion recorded these as leads, not newly collated here.

### 7.2.1 Full numerical comparison and reverse calculations

For each system let D be the stated body diameter, C the orbit, r the stated or calculated distance, and p the circular conversion constant. The forward and reverse operations are:

- r = C/(2p); R = r/D; error (%) = 100(R/108 − 1).
- Required r for 108 = 108D; required C = 216pD; required D at unchanged r = r/108.
- Required body-circumference ratio = 216; computed ratio = 2R, with the same conversion convention for both circles.
- In the linear 3438 convention p = 21600/(2 × 3438); this is an equivalent linear scale, not a new independent physical circumference. For Romaka only angular values are available; the inverse linear angular criterion is 3437.74677/108 = 31.8309886′; no absolute yojana distance or diameter can be reconstructed independently.
- For the Mahābhāskarīya, r is the stated distance, and C is a derived circular equivalent (not an additional stated constant). The variant is retained.

All rows are numerical rechecks of inputs already recorded in §§1 and 7.2. Source priority remains open for the inherited readings.

| System | Body | Method | D | C | r | R | Error % | 2R |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Surya Siddhanta | Sun | circular | 6,500 | 4,331,500.00 | 689,379.64 | 106.058406 | -1.7978 | 212.1168 |
| Surya Siddhanta | Sun | native sqrt(10) | 6,500 | 4,331,500.00 | 684,870.28 | 105.364659 | -2.4401 | 210.7293 |
| Surya Siddhanta | Sun | native linear 3438 | 6,500 | 4,331,500.00 | 689,430.42 | 106.066218 | -1.7905 | 212.1324 |
| Surya Siddhanta | Moon | circular | 480 | 324,000.00 | 51,566.20 | 107.429587 | -0.5282 | 214.8592 |
| Surya Siddhanta | Moon | native sqrt(10) | 480 | 324,000.00 | 51,228.90 | 106.726871 | -1.1788 | 213.4537 |
| Surya Siddhanta | Moon | native linear 3438 | 480 | 324,000.00 | 51,570.00 | 107.437500 | -0.5208 | 214.8750 |
| Aryabhatiya | Sun | circular | 4,410 | 2,887,666.80 | 459,586.45 | 104.214613 | -3.5050 | 208.4292 |
| Aryabhatiya | Moon | circular | 315 | 216,000.00 | 34,377.47 | 109.134818 | 1.0508 | 218.2696 |
| Mahabhaskariya | Sun | stated distance; circular equivalent | 4,410 | 2,887,657.72 | 459,585.00 | 104.214286 | -3.5053 | 208.4286 |
| Mahabhaskariya | Moon | stated distance; circular equivalent | 315 | 215,997.06 | 34,377.00 | 109.133333 | 1.0494 | 218.2667 |
| Mahabhaskariya | Sun variant | stated distance; circular equivalent | 4,410 | 2,865,038.25 | 455,985.00 | 103.397959 | -4.2611 | 206.7959 |
| Brahmasphutasiddhanta | Sun | circular | 6,522 | 4,331,497.50 | 689,379.24 | 105.700588 | -2.1291 | 211.4012 |
| Brahmasphutasiddhanta | Moon | circular | 480 | 324,000.00 | 51,566.20 | 107.429587 | -0.5282 | 214.8592 |
| Romaka | Sun | common linear angular conversion | — | — | — | 114.591559 | 6.1033 | 229.1831 |
| Romaka | Moon | common linear angular conversion | — | — | — | 101.110199 | -6.3794 | 202.2204 |


| System | Body | Method | Required r | Required C | Required D at stated r |
| --- | --- | --- | --- | --- | --- |
| Surya Siddhanta | Sun | circular | 702,000.00 | 4,410,796.09 | 6,383.1448 |
| Surya Siddhanta | Sun | native sqrt(10) | 702,000.00 | 4,439,837.83 | 6,341.3915 |
| Surya Siddhanta | Sun | native linear 3438 | 702,000.00 | 4,410,471.20 | 6,383.6150 |
| Surya Siddhanta | Moon | circular | 51,840.00 | 325,720.33 | 477.4648 |
| Surya Siddhanta | Moon | native sqrt(10) | 51,840.00 | 327,864.95 | 474.3416 |
| Surya Siddhanta | Moon | native linear 3438 | 51,840.00 | 325,696.34 | 477.5000 |
| Aryabhatiya | Sun | circular | 476,280.00 | 2,992,555.50 | 4,255.4300 |
| Aryabhatiya | Moon | circular | 34,020.00 | 213,753.96 | 318.3099 |
| Mahabhaskariya | Sun | stated distance; circular equivalent | 476,280.00 | 2,992,555.50 | 4,255.4167 |
| Mahabhaskariya | Moon | stated distance; circular equivalent | 34,020.00 | 213,753.96 | 318.3056 |
| Mahabhaskariya | Sun variant | stated distance; circular equivalent | 476,280.00 | 2,992,555.50 | 4,222.0833 |
| Brahmasphutasiddhanta | Sun | circular | 704,376.00 | 4,425,724.93 | 6,383.1411 |
| Brahmasphutasiddhanta | Moon | circular | 51,840.00 | 325,720.33 | 477.4648 |
| Romaka | Sun | common linear angular conversion | — | — | — |
| Romaka | Moon | common linear angular conversion | — | — | — |

**Mean-disc computation (SS 4.2–3):** B☾ = 480/15 = 32′; B☉ = (6500/15)(324000/4331500) = 32.413713494′. At mean motion the correction v_true/v_mean is 1. For the linear 3438 scale the factor required to attain 108 is 31.833333′/B: Sun 0.982094611; Moon 0.994791667. These are inverse search targets only, not observed events or modified native constants.

**Scale comparisons:** SS solar/terrestrial diameters = 6500/1600 = 4.0625; Aryabhata = 4410/1050 = 4.2; BSS = 6522/1581 = 4.125237. Solar/lunar diameters respectively 13.541667, 14 and 13.5875. The relative orbital circumferences are 13.368827, 13.368828 and 13.368819. These are not the modern approximately 400-fold physical scale. SS surface heights for the √10 conversion are 684,870.284 − 800 = 684,070.284 and 51,228.898 − 800 = 50,428.898 yojanas.

[Full native mean and reverse calculations](data/native_mean_geometry.csv).

### 7.3 Exact search targets and false positives

| Quantity | SS Sun | SS Moon |
|---|---:|---:|
| Required distance for exactly 108 | 702,000 | 51,840 |
| Required circular circumference | 4,410,796.086 | 325,720.326 |
| Required diameter if stated orbit held fixed | 6,383.14478 | 477.46483 |
| Stated circumference / own circumference | 212.116811 | 214.859173 |

Search not just अष्टोत्तरशतम् but अष्टाधिकशतम्, अष्टाशतम्, अष्टोत्तरशतगुण, 216 and 432 (including word-number and letter-number encodings), कक्षा, कर्ण, व्यास, विष्कम्भ, बिम्बमान, परिधि, मध्यममान, and 31 कला 50 विकला. An exact value would still require evidence of intended derivation rather than ordinary rounding. The Sun/Earth diameter ratios of SS and the Aryabhata family are 4.0625 and 4.2 respectively, not 108; Sun/Moon diameter ratios around 13–14 are not the modern ≈400.

### 7.4 Purāṇic and epic geometries kept distinct

Earlier passages examined include महाभारत भीष्मपर्व 6.13.42–44 (reported Sun diameter 10,000, Moon 11,000, circumferences 30,000 and 33,000); विष्णुपुराण 2.7.5 (100,000 yojanas Earth-to-solar region, another 100,000 from Sun to Moon); मत्स्यपुराण 124/125/128 in variant chapter numbering (solar and lunar extents); and भागवत 5.21.7 (Mānasottara circuit 95,100,000). These are textual cosmological measures. Do not combine dimensions from one text with radial heights or circuits from another. The 95,100,000 circuit is not the Earth-centred radius; with a 10,000 solar disc and circular assumption its inferred radius/diameter would be ≈1,514, not 108. That calculation is illustrative only because the reference centres differ. The Brahmāṇḍa circuit of 94,500,000 and its own 27,000 solar circumference produce 3,500, not 216. The earlier chapter locators for the epic and Matsya require edition-level verification.

### 7.4.1 ब्रह्माण्डपुराणम् — counterfactual 108 geometry

Using its own threefold circumference rule P = 3D (21.7–8), an exact 108 radial ratio would require r = 108D, orbital diameter 216D, and C = 3 × 216D. The values are not measurements stated in the Purāṇa.

| Body | D | P | Required r | Required orbital diameter | Required C |
| --- | --- | --- | --- | --- | --- |
| Sun | 9,000 | 27,000 | 972,000 | 1,944,000 | 5,832,000 |
| Moon | 18,000 | 54,000 | 1,944,000 | 3,888,000 | 11,664,000 |

The actual previously recorded Brahmāṇḍa solar circuit 94,500,000 / 27,000 = 3,500 solar circumferences; its path is not proven equivalent to an Earth-centred orbital circle. For Bhāgavata, 95,100,000/(2π × 10,000) = 1,513.563509 is merely an illustrative conversion of the Mānasottara circuit. The same-text separation data and epic diameters are preserved in their own contexts. The proposed reverse numbers are search targets, not results to impose on the original text.

[Counterfactual calculation data](data/puranic_counterfactual.csv).

### 7.5 Modern ephemeris validation — in-chapter validation, not textual evidence

Recalculated for this work using Swiss Ephemeris Python 2.10.03, explicitly selecting Moshier (`FLG_MOSEPH`); geocentric apparent distances in AU × 149,597,870.7 km, fixed diameters Sun 1,391,400 km (twice IAU nominal radius), Moon 3,474.8 km (reference mean). Hourly scan of 2027 and numerical crossing refinement. These are reference values, not exact physical diameters of irregular surfaces.

| UTC, 18 Apr 2027 | Solar ratio | Lunar ratio |
|---|---:|---:|
| 00:00 | 107.930516 | 107.700449 |
| 06:00 | 107.937888 | 107.867385 |
| 08:31:13 (crossing) | 107.940985 | 107.940985 |
| 12:00 | 107.945261 | 108.045983 |
| 18:00 | 107.952633 | 108.236177 |
| 24:00 | 107.960006 | 108.437824 |

Conventional reference distances 1 AU and 384,400 km give ratios 107.5161 and 110.6251. The exact-108 distances are 150,271,200 km and 375,278.4 km. The equality in April is near 108 (0.0546% low), not exactly 108; the bodies need not be aligned. The diameter ratio is 400.4259; equal angular diameters require equal distance and diameter scaling, not specifically 108. A chain of 108 lunar diameters occupies 26.97% of one solar diameter. Total/annular eclipse classification additionally requires alignment and observer-specific apparent sizes. Topocentric corrections can change the lunar ratio by up to roughly 1.83 (Earth radius 6,371 km / Moon diameter) versus 0.0046 for the Sun.

Hourly 2027 samples: Sun 105.724148–109.314706; Moon 102.822615–117.015042. These are sampled extrema, not guaranteed bounds for every month. 24 equal-disc crossings were found, of which six round to 108: 10 Apr 107.693321; 18 Apr 107.940985; 5 May 108.433583; 4 Sep 108.439850; 23 Sep 107.908792; 1 Oct 107.646856. Fourteen UTC dates had hourly samples in which both rounded to 108. Earlier exact individual crossing estimates: Moon 18 Apr ≈10:30 UTC; Sun 20 Apr ≈08:33 UTC and 19 Sep ≈22:09 UTC (not simultaneous). These estimates are inherited, not necessary for the main result. No modern ephemeris is part of the production ICRE formulas.

### 7.6 Complete आधुनिक validation calculations — Sun and Moon

**Inputs:** AU = 149,597,870.7 km; nominal solar diameter 1,391,400 km; lunar mean diameter 3,474.8 km. For each sample, multiply the geocentric distance in AU by AU in km and divide by the corresponding diameter. Angular diameter is 2 asin(1/(2R)). Angular separation uses the spherical dot product of the two ecliptic unit vectors: cos ψ = sin β₁ sin β₂ + cos β₁ cos β₂ cos(λ₁−λ₂). All events are computed on the UT Julian-day scale and shown as UTC clock labels to nearest second. This is a model calculation, not a measured event. Moshier apparent positions use the default corrections; `FLG_TRUEPOS` gives the comparison mode. No sidereal conversion is needed for distances or angular separation.

#### 7.6.1 The complete April 18 hourly table

| UTC | Sun km | Moon km | Solar R | Lunar R | Difference | Separation ° |
| --- | --- | --- | --- | --- | --- | --- |
| 2027-04-18 00:00:00 UTC | 150,174,519.47 | 374,237.52 | 107.930516 | 107.700449 | 0.230067 | 142.7266 |
| 2027-04-18 01:00:00 UTC | 150,176,229.19 | 374,331.38 | 107.931744 | 107.727461 | 0.204284 | 143.2601 |
| 2027-04-18 02:00:00 UTC | 150,177,938.90 | 374,426.37 | 107.932973 | 107.754797 | 0.178176 | 143.7931 |
| 2027-04-18 03:00:00 UTC | 150,179,648.60 | 374,522.48 | 107.934202 | 107.782457 | 0.151745 | 144.3258 |
| 2027-04-18 04:00:00 UTC | 150,181,358.30 | 374,619.72 | 107.935431 | 107.810442 | 0.124989 | 144.8580 |
| 2027-04-18 05:00:00 UTC | 150,183,067.99 | 374,718.09 | 107.936659 | 107.838751 | 0.097908 | 145.3899 |
| 2027-04-18 06:00:00 UTC | 150,184,777.69 | 374,817.59 | 107.937888 | 107.867385 | 0.070504 | 145.9213 |
| 2027-04-18 07:00:00 UTC | 150,186,487.38 | 374,918.21 | 107.939117 | 107.896342 | 0.042775 | 146.4523 |
| 2027-04-18 08:00:00 UTC | 150,188,197.07 | 375,019.96 | 107.940346 | 107.925623 | 0.014722 | 146.9829 |
| 2027-04-18 09:00:00 UTC | 150,189,906.76 | 375,122.83 | 107.941575 | 107.955229 | -0.013654 | 147.5129 |
| 2027-04-18 10:00:00 UTC | 150,191,616.45 | 375,226.82 | 107.942803 | 107.985157 | -0.042354 | 148.0426 |
| 2027-04-18 11:00:00 UTC | 150,193,326.15 | 375,331.94 | 107.944032 | 108.015409 | -0.071377 | 148.5717 |
| 2027-04-18 12:00:00 UTC | 150,195,035.84 | 375,438.18 | 107.945261 | 108.045983 | -0.100722 | 149.1004 |
| 2027-04-18 13:00:00 UTC | 150,196,745.54 | 375,545.54 | 107.946490 | 108.076880 | -0.130390 | 149.6285 |
| 2027-04-18 14:00:00 UTC | 150,198,455.25 | 375,654.02 | 107.947718 | 108.108098 | -0.160380 | 150.1561 |
| 2027-04-18 15:00:00 UTC | 150,200,164.95 | 375,763.61 | 107.948947 | 108.139638 | -0.190691 | 150.6832 |
| 2027-04-18 16:00:00 UTC | 150,201,874.67 | 375,874.32 | 107.950176 | 108.171498 | -0.221322 | 151.2097 |
| 2027-04-18 17:00:00 UTC | 150,203,584.39 | 375,986.14 | 107.951405 | 108.203678 | -0.252274 | 151.7356 |
| 2027-04-18 18:00:00 UTC | 150,205,294.11 | 376,099.07 | 107.952633 | 108.236177 | -0.283544 | 152.2610 |
| 2027-04-18 19:00:00 UTC | 150,207,003.84 | 376,213.10 | 107.953862 | 108.268995 | -0.315133 | 152.7857 |
| 2027-04-18 20:00:00 UTC | 150,208,713.58 | 376,328.24 | 107.955091 | 108.302130 | -0.347039 | 153.3098 |
| 2027-04-18 21:00:00 UTC | 150,210,423.33 | 376,444.48 | 107.956320 | 108.335581 | -0.379262 | 153.8332 |
| 2027-04-18 22:00:00 UTC | 150,212,133.09 | 376,561.81 | 107.957549 | 108.369348 | -0.411800 | 154.3560 |
| 2027-04-18 23:00:00 UTC | 150,213,842.85 | 376,680.24 | 107.958777 | 108.403430 | -0.444652 | 154.8781 |
| 2027-04-19 00:00:00 UTC | 150,215,552.62 | 376,799.75 | 107.960006 | 108.437824 | -0.477818 | 155.3994 |

#### 7.6.2 Apparent versus true-position equality

Numerically bracket and bisect the root of R☉−R☾, then compare modes at their own roots.

| Mode | UTC | Sun km | Moon km | Common ratio | Disc arcmin | Separation ° |
| --- | --- | --- | --- | --- | --- | --- |
| apparent | 2027-04-18 08:31:13 UTC | 150,189,086.532 | 375,073.335 | 107.940985002 | 31.84850560 | 147.258689 |
| true | 2027-04-18 08:42:59 UTC | 150,189,422.051 | 375,074.173 | 107.941226140 | 31.84843445 | 147.357266 |

True-position equality is 706.483 seconds later than apparent equality. The approximately 147.26° separation rules out a solar eclipse at the apparent-size equality. Neither crossing equals 108 exactly.

#### 7.6.3 Annual and monthly extrema (hourly samples)

| Window | Body | Minimum ratio | UTC | Maximum ratio | UTC |
| --- | --- | --- | --- | --- | --- |
| annual | sun | 105.724148 | 2027-01-03 03:00:00 UTC | 109.314706 | 2027-07-05 05:00:00 UTC |
| annual | moon | 102.822615 | 2027-01-21 22:00:00 UTC | 117.015042 | 2027-01-07 08:00:00 UTC |
| April | sun | 107.413602 | 2027-04-01 00:00:00 UTC | 108.308490 | 2027-04-30 23:00:00 UTC |
| April | moon | 106.492542 | 2027-04-14 01:00:00 UTC | 116.303150 | 2027-04-27 21:00:00 UTC |

The annual scan contains 8,760 samples (2027 is not a leap year), with the next year boundary used only for detecting crossings. Hourly extrema are sampled, not analytic extrema. The April lunar range is distinct from the whole-year range.

#### 7.6.4 All equal-disc crossings in 2027

| UTC | Common ratio | Sun km | Moon km | Rounds to 108? |
| --- | --- | --- | --- | --- |
| 2027-01-18 10:50:51 UTC | 105.776220453 | 147,177,033.14 | 367,551.21 | No |
| 2027-01-25 07:29:57 UTC | 105.841340830 | 147,267,641.63 | 367,777.49 | No |
| 2027-02-15 21:20:55 UTC | 106.199467858 | 147,765,939.58 | 369,021.91 | No |
| 2027-02-22 14:00:40 UTC | 106.348534317 | 147,973,350.65 | 369,539.89 | No |
| 2027-03-15 16:58:17 UTC | 106.918641245 | 148,766,597.43 | 371,520.89 | No |
| 2027-03-22 08:33:50 UTC | 107.113637445 | 149,037,915.14 | 372,198.47 | No |
| 2027-04-10 00:31:57 UTC | 107.693320947 | 149,844,486.77 | 374,212.75 | Yes |
| 2027-04-18 08:31:13 UTC | 107.940985002 | 150,189,086.53 | 375,073.33 | Yes |
| 2027-05-05 12:39:40 UTC | 108.433582850 | 150,874,487.18 | 376,785.01 | Yes |
| 2027-05-15 12:21:08 UTC | 108.677369833 | 151,213,692.39 | 377,632.12 | No |
| 2027-06-01 15:50:51 UTC | 109.025537178 | 151,698,132.43 | 378,841.94 | No |
| 2027-06-12 10:12:06 UTC | 109.174590507 | 151,905,525.23 | 379,359.87 | No |
| 2027-06-29 12:22:02 UTC | 109.303752456 | 152,085,241.17 | 379,808.68 | No |
| 2027-07-10 12:50:11 UTC | 109.305630185 | 152,087,853.84 | 379,815.20 | No |
| 2027-07-27 18:50:30 UTC | 109.187326847 | 151,923,246.58 | 379,404.12 | No |
| 2027-08-07 14:08:21 UTC | 109.039834176 | 151,718,025.27 | 378,891.62 | No |
| 2027-08-25 07:46:52 UTC | 108.687981883 | 151,228,457.99 | 377,669.00 | No |
| 2027-09-04 10:06:59 UTC | 108.439849534 | 150,883,206.64 | 376,806.79 | Yes |
| 2027-09-23 01:14:14 UTC | 107.908791711 | 150,144,292.79 | 374,961.47 | Yes |
| 2027-10-01 18:21:13 UTC | 107.646856412 | 149,779,836.01 | 374,051.30 | Yes |
| 2027-10-21 23:02:02 UTC | 107.025273291 | 148,914,965.26 | 371,891.42 | No |
| 2027-10-27 17:16:06 UTC | 106.859571001 | 148,684,407.09 | 371,315.64 | No |
| 2027-12-13 18:45:05 UTC | 105.843351948 | 147,270,439.90 | 367,784.48 | No |
| 2027-12-18 14:18:43 UTC | 105.795815550 | 147,204,297.76 | 367,619.30 | No |

#### 7.6.5 All individually exact-108 crossings

These roots are separate from equal-disc crossings. The fixed reference diameters define exact targets of 150,271,200 km and 375,278.4 km. The table lists all sign-changing roots detected from hourly bracketing; it is not a proof that an unsampled tangency cannot occur.

| Body reaching 108 | UTC | Solar R | Lunar R | Difference |
| --- | --- | --- | --- | --- |
| moon | 2027-01-17 01:30:03 UTC | 105.766804282 | 108.000000000 | -2.233195719 |
| moon | 2027-01-26 13:25:43 UTC | 105.856553047 | 107.999999999 | -2.143446952 |
| moon | 2027-02-14 10:34:23 UTC | 106.170095563 | 108.000000000 | -1.829904437 |
| moon | 2027-02-23 15:46:33 UTC | 106.374589552 | 108.000000000 | -1.625410448 |
| moon | 2027-03-14 07:31:24 UTC | 106.878981348 | 108.000000000 | -1.121018653 |
| moon | 2027-03-23 03:14:04 UTC | 107.137215334 | 108.000000000 | -0.862784666 |
| moon | 2027-04-09 13:38:26 UTC | 107.679577479 | 108.000000000 | -0.320422521 |
| moon | 2027-04-18 10:29:31 UTC | 107.943407784 | 108.000000000 | -0.056592216 |
| sun | 2027-04-20 08:32:37 UTC | 108.000000000 | 109.717250559 | -1.717250559 |
| moon | 2027-05-05 21:00:43 UTC | 108.442774679 | 108.000000000 | 0.442774680 |
| moon | 2027-05-14 17:04:45 UTC | 108.659089895 | 108.000000000 | 0.659089895 |
| moon | 2027-06-02 06:59:14 UTC | 109.036162484 | 108.000000000 | 1.036162484 |
| moon | 2027-06-11 11:40:12 UTC | 109.164137282 | 108.000000000 | 1.164137282 |
| moon | 2027-06-30 06:03:16 UTC | 109.306347350 | 107.999999999 | 1.306347350 |
| moon | 2027-07-09 17:03:52 UTC | 109.308131572 | 108.000000001 | 1.308131572 |
| moon | 2027-07-28 11:25:32 UTC | 109.179972166 | 108.000000001 | 1.179972165 |
| moon | 2027-08-06 23:57:46 UTC | 109.049674617 | 108.000000000 | 1.049674617 |
| moon | 2027-08-25 18:54:00 UTC | 108.677555356 | 108.000000000 | 0.677555357 |
| moon | 2027-09-04 04:02:10 UTC | 108.446626828 | 108.000000000 | 0.446626828 |
| sun | 2027-09-19 22:08:46 UTC | 108.000000000 | 111.296273454 | -3.296273454 |
| moon | 2027-09-22 23:13:03 UTC | 107.911255574 | 108.000000000 | -0.088744426 |
| moon | 2027-10-02 00:10:14 UTC | 107.639338675 | 108.000000001 | -0.360661325 |
| moon | 2027-10-20 07:48:32 UTC | 107.073075309 | 108.000000000 | -0.926924691 |
| moon | 2027-10-29 02:12:06 UTC | 106.820413162 | 108.000000000 | -1.179586839 |
| moon | 2027-11-15 03:01:29 UTC | 106.362867214 | 108.000000000 | -1.637132786 |
| moon | 2027-11-23 21:45:11 UTC | 106.171743141 | 108.000000000 | -1.828256859 |
| moon | 2027-12-12 00:08:13 UTC | 105.864764306 | 107.999999999 | -2.135235693 |
| moon | 2027-12-20 23:28:03 UTC | 105.777533120 | 108.000000000 | -2.222466880 |

The two solar exact-108 events do not coincide with any lunar exact-108 event. Of the 24 equal-disc crossings, six round to 108; 14 calendar dates contain hourly samples in which both ratios round to 108. April 18 has the closest equality to 108 in this annual scan.

#### 7.6.6 Remaining scale and observer calculations

- D☉/D☾ = 1,391,400/3,474.8 = 400.425923794. At equality r☉/r☾ = D☉/D☾. 108 lunar diameters = 375,278.4 km, which occupies 26.971281% of the solar diameter. This is a linear chain, not a volume-packing statement.
- Exact spherical apparent angular diameter at 108 = 1,909.86613965″ = 31′49.86613965″. The flat-disc approximation and linear values in §7.1 remain separate.
- For a surface observer |r_topo−r_geo| ≤ Earth radius by the triangle inequality. Using 6,371 km gives a maximal solar ratio change of 0.00457884 and lunar ratio change of 1.83348682. This is a bound, not the change for a particular site. Eclipse type requires local alignment and actual apparent discs, not just geocentric equality.
- Reference 1 AU and 384,400 km produce 107.51607784 and 110.62507195. These are conventional reference distances, not averages of the 2027 samples or a historical source.

**Reproduction and raw data:** [full-year hourly samples](data/2027_hourly.csv), [April 18 samples](data/2027_april18_hourly.csv), [apparent and true equality modes](data/2027_april18_equality_modes.csv), [all equal-disc crossings](data/2027_equal_discs.csv), [exact-108 crossings](data/2027_exact_108_crossings.csv), [validation metadata](data/validation_summary.json), [executable calculation code](code/reproduce.py).

---

## ८. युगम्, ग्रहभगणाः and अयनचलनम् — cycles and the arithmetic of 108

### 8.1 Divine years and four ages

सूर्यसिद्धान्त १.१३–१४ (excerpts):

> मासैर्द्वादशभिर्वर्षं दिव्यं तदह उच्यते ॥
>
> सुरासुराणामन्योन्यमहोरात्रं विपर्ययात् ।
> तत्षष्टिः षड्गुणा दिव्यं वर्षमासुरमेव च ॥

Translation: twelve months form a year, called a divine day; gods and asuras have reversed day/night; sixty times six forms their year. SS 1.15–17 gives the four-yuga duration and 4:3:2:1 apportionment. Manusmṛti 1.69–71 gives the core and transitions, with parallels in the Mahābhārata and Purāṇas. A yuga's dawn and dusk each equal one tenth of its core, NOT one tenth of its total.

| Yuga | Dawn | Core | Dusk | Divine years | Solar years | Solar years / 108 |
|---|---:|---:|---:|---:|---:|---:|
| कृत | 400 | 4,000 | 400 | 4,800 | 1,728,000 | 16,000 |
| त्रेता | 300 | 3,000 | 300 | 3,600 | 1,296,000 | 12,000 |
| द्वापर | 200 | 2,000 | 200 | 2,400 | 864,000 | 8,000 |
| कलि | 100 | 1,000 | 100 | 1,200 | 432,000 | 4,000 |
| Total | 1,000 | 10,000 | 1,000 | 12,000 | 4,320,000 | 40,000 |

Correction to the shared post: core total is 10,000, transitions 2,000, not 10,800 + 1,200. The multiplication by 360 is an explicit classical convention. महाभास्करीय 7.1 explicitly uses 108 × 40,000 (see §2.5); this is stronger than simply observing divisibility.

### 8.2 ग्रहभगण — native mean clock

SS 1.29–34 gives revolution counts. SS 1.53–54 gives elapsed-day multiplication and division by terrestrial days, with reverse motion for nodes. Original excerpts from 1.29–32:

> युगे सूर्यज्ञशुक्राणां खचतुष्करदार्णवाः ।
>
> बुधशीघ्रस्य शून्यर्तुखाद्रित्र्यङ्कनगेन्दवः ।
> बृहस्पतेः खदस्राक्षिवेदषड्वह्नयस्तथा ॥

Translation: Sun, Mercury and Venus have the stated mean revolution count; the latter lines separately encode Mercury's śīghra and Jupiter's revolutions. Do not equate śीघ्रोच्च with a directly observed geocentric planet. Sun, Mercury and Venus have the same mean-longitude count in this model; distinct śīघra variables are part of the corrections.

| Variable | Per mahāyuga | /4 | mod 5 |
|---|---:|---:|---:|
| सूर्य | 4,320,000 | 1,080,000 | 0 |
| चन्द्र | 57,753,336 | 14,438,334 | 1 |
| मङ्गल | 2,296,832 | 574,208 | 2 |
| बुधशीघ्रोच्च | 17,937,060 | 4,484,265 | 0 |
| गुरु | 364,220 | 91,055 | 0 |
| शुक्रशीघ्रोच्च | 7,022,376 | 1,755,594 | 1 |
| शनि | 146,568 | 36,642 | 3 |
| चन्द्रोच्च (excluded) | 488,203 | 122,050.75 | 3 |
| चन्द्रपात (retrograde, excluded) | 232,238 | 58,059.5 | 3 |

The seven primary variables have gcd 4; the gcd of their differences from the solar count is also 4. Thus their shortest positive full-turn recurrence and their relative same-ray recurrence under this mean model are 4,320,000 / 4 = **1,080,000 years = 108 × 10,000**. A literal line including both opposing rays would be a different condition; the same-ray statement is the one tested. This is not the minimum recurrence of the complete ephemeris. If lunar apsis and node are included the gcd becomes 1; the broader kalpa-scale planetary nodes and apsides need separate analysis. Integer revolution counts over a yuga do not prove that the yuga was chosen as a physical least common multiple of observed exact periods.

### 8.2.1 Exact recurrence, excluded variables and literal-line condition

Apply the Euclidean algorithm to the seven revolution integers: gcd(4,320,000,57,753,336)=24; adding Mars reduces this to 8; adding Mercury śīghra reduces it to 4; the remaining counts are divisible by 4. The same gcd of the differences from the solar count is 4, hence both a full-turn return and a relative same-ray conjunction recur every 1,080,000 years in this model. A geometric line without distinguishing opposite rays allows increments of 180°: the relative line repeats after 4,320,000/(2×4) = 540,000 years, not necessarily a conjunction. Neither statement is a true-position calculation.

The node is retrograde, so preserve signed motion.

| Variable | Signed revolutions/yuga | Quarter-cycle revolutions | Signed residual ° | Modulo 360° |
| --- | --- | --- | --- | --- |
| चन्द्रोच्च | 488,203 | 122,050¾ | +270 | 270 |
| चन्द्रपात | −232,238 | −58,059½ | −180 | 180 |

The lunar apsis residual of +270° is also −90° modulo 360. The node residual of −180° equals +180° modulo 360. If the starting values are Makara 270° and Tulā 180° at the SS 1.57–58 reference, then the next quarter-cycle places these two variables at 180° and 0° respectively. GCD(4,488203,232238)=1, so adding these two variables makes the recurrence 4,320,000 years for this subset. It does not prove a complete reset of every kalpa-scale apsis and node.

[Exact revolution and boundary dataset](data/yuga_recurrences.csv); [signed lunar corrections](data/lunar_apsis_node.csv).

### 8.3 Textually anchored yuga boundaries

SS 1.57:

> अस्मिन्कृतयुगस्यान्ते सर्वे मध्यगता ग्रहाः ।
> विना तु पातमन्दोच्चान् मेषादौ तुल्यतामिताः ॥

Translation: At the end of this Kṛtayuga all the mean planets, except the nodes and apsides, attained equality at the beginning of Meṣa. The demonstrative अस्मिन् is retained: do not claim every Kṛta boundary in every historical model is the same observed event. SS 1.58 specifies lunar apsis and node separately (Makara and Tulā at the reference boundary). For the listed seven variables, define λᵢ = 360 × fractional part((t − 1,728,000)Nᵢ/4,320,000).

| Variable | Start Kṛta | End Kṛta | End Tretā | End Dvāpara | End Kali |
|---|---:|---:|---:|---:|---:|
| सूर्य | 0 | 0 | 0 | 0 | 0 |
| चन्द्र | 216 | 0 | 288 | 0 | 216 |
| मङ्गल | 72 | 0 | 216 | 0 | 72 |
| बुधशीघ्रोच्च | 0 | 0 | 0 | 0 | 0 |
| गुरु | 0 | 0 | 0 | 0 | 0 |
| शुक्रशीघ्रोच्च | 216 | 0 | 288 | 0 | 216 |
| शनि | 288 | 0 | 144 | 0 | 288 |

All angles in degrees. Recomputed exactly with rational arithmetic in this consolidation. If an analyst instead anchors the conjunction at the start of Kṛta, a different phase table results: Kṛta end residues 0,144,288,0,0,144,72; Tretā end 0,72,144,0,0,72,216; Dvāpara end same as Kṛta end; Kali end all zero. This is not the stated SS 1.57 epoch. The arbitrary phase should not replace the textual reference.

The four yuga durations are unequal; four equal 1,080,000-year cycles make a mahāyuga but do not coincide with every yuga boundary. Even revolution counts and fractional durations in tenths imply residues in multiples of 72°; the pentagon's interior angle is 108°, but the occupied directions need not include all five vertices. Moon and Venus's śīghra coincide at the nonconjunct boundaries here. No original text located instructs drawing a pentagon or explains 108 through it.

Source for 8.1–8.3: [सूर्यसिद्धान्त chapter 1](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१), especially 1.13–20, 1.29–34, 1.53–58. Manusmṛti comparison is inherited from the prior discussion.

### 8.3.1 Full phase table for the alternative initial phase

The following is the same original revolution data with an arbitrary zero at the beginning of the four ages, for comparison with the shared social-media construction. It must not replace the stated Kṛta-end reference.

| Variable | Start Kṛta | End Kṛta | End Tretā | End Dvāpara | End Kali |
| --- | --- | --- | --- | --- | --- |
| सूर्य | 0° | 0° | 0° | 0° | 0° |
| चन्द्र | 0° | 144° | 72° | 144° | 0° |
| मङ्गल | 0° | 288° | 144° | 288° | 0° |
| बुधशीघ्रोच्च | 0° | 0° | 0° | 0° | 0° |
| गुरु | 0° | 0° | 0° | 0° | 0° |
| शुक्रशीघ्रोच्च | 0° | 144° | 72° | 144° | 0° |
| शनि | 0° | 72° | 216° | 72° | 0° |

The five possible residues are multiples of 72° because 360°/5 = 72°; interior angle of a regular pentagon is (5−2)×180°/5 = 108°, and total interior angles = 540°. The coincidence of Moon and Venus's śīghra prevents five distinct occupied vertices at these boundaries. This is a mathematical construction, not a recovered ritual diagram.

### 8.4 24,000-year hypothesis and ayana

A 24,000-year interval is 1/180 of the classical yuga. Relative to the same initial phase, increments for the seven variables are 0°, 312°, 64°, 120°, 160°, 72°, 96°. Hence it is not a common full-turn recurrence; fractional revolution counts do not make an ephemeris impossible. The modern alternative associated with Śrī Yukteśvar's 1894 work is not admitted as ancient Sanskrit evidence.

सूर्यसिद्धान्त ३.९–१०:

> त्रिंशत्कृत्यो युगे भानां चक्रं प्राक् परिलम्बते ।
> तद्गुणाद् भूदिनैर् भक्ताद् द्युगणाद् यद् अवाप्यते ॥
> तद्दोस् त्रिघ्ना दशाप्तांशा विज्ञेया अयनाभिधाः ।
> तत्संस्कृताद् ग्रहात् क्रान्तिच्छायाचरदलादिकम् ॥

Translation: multiply elapsed days by the indicated cycle count and divide by terrestrial days; the reduced arc multiplied by three and divided by ten yields ayana degrees. Corrected positions are used for declination, shadow and ascensional difference. The numerical compound त्रिंशत्कृत्यो is read in the 600-cycle model as 30 × कृति (20). That decoding and witness priority must be distinguished from the mere presence of the compound.

सोमसिद्धान्त २.३१–३२, NMM 2021 ed., p.49 (inherited searchable transcription; scan not previously retrieved):

> युगे च षट्शतैकत्वे भचक्रं प्राक् च लम्बते ।
> तद्गुणो भूदिनैर्भक्तो द्युगणोऽयनखेचरः ॥
> तच्छुद्धचक्रदोर्लिप्ता द्विशत्याप्तायनांशकाः ।
> संस्कार्या जूकमेषादौ केन्द्रे स्वर्णं ग्रहे किल ॥

Working translation: the stellar circle has the stated cycle count; the elapsed-day ratio defines the ayana argument; the reduced arc in minutes divided by 200 gives ayana degrees, for correction around Tulā and Meṣa. The षट्शत element supports the 600 model, but the compound is unusual; do not invent a settled manuscript reading.

| Quantity | 600-cycle interpretation | Hypothetical 30-cycle test |
|---|---:|---:|
| Cycle years | 7,200 | 144,000 |
| Amplitude | ±27° | ±27° |
| Total angular path, one cycle | 108° | 108° |
| Absolute slope, except reversals | 54″/yr | 2.7″/yr |

At maximum भुजा 90°, 90 × 3/10 = 27°; Soma's 5400′/200 is the same. Path 0→+27→0→−27→0 is 108°, **net displacement zero**. At 600 cycles, 4,320,000/600 = 7,200 years and 108 × 3600/7200 = 54 arcseconds/year (angular, not time seconds). This is a piecewise linear bounded model, not continuous 360° precession; 24,000 years is only the extrapolation of the absolute slope. The 30-cycle alternative is a sensitivity test, not a verified independent manuscript. Source: [SS 3.9–12](https://surya-siddhanta.vidhyamitra.com/3/), [Soma edition](https://www.namami.gov.in/sites/default/files/Prakshika/Somsiddhanta-29-12%20%281%29_0.pdf). The conditional 600 profile can be implemented without changing the frozen production policy; no Swiss comparison should settle philology.

### 8.5 Complete 24,000-year and ayana calculations

For the 24,000-year alternative, divide each yuga count by 180 using exact rational arithmetic. The fractional remainder is multiplied by 360°. All angles are increments from the selected start, not claims of modern physical positions.

| Variable | Exact revolutions in 24,000 yr | Whole turns | Residual ° |
| --- | --- | --- | --- |
| सूर्य | 24000 | 24000 | 0 |
| चन्द्र | 4812778/15 | 320851 | 312 |
| मङ्गल | 574208/45 | 12760 | 64 |
| बुधशीघ्रोच्च | 298951/3 | 99650 | 120 |
| गुरु | 18211/9 | 2023 | 160 |
| शुक्रशीघ्रोच्च | 195066/5 | 39013 | 72 |
| शनि | 12214/15 | 814 | 96 |

For the ayana test, let C be cycles per yuga, T=4,320,000/C, x=(t/T) mod 1. Set A(x)=108x for 0≤x≤¼, A(x)=54−108x for ¼≤x≤¾, and A(x)=108x−108 for ¾≤x<1. This describes the reduced-arc linear rule on a phase convention starting at zero and moving positively. The derivative away from reversals has magnitude 108/T degrees/year. The sign or phase of the actual native epoch is a separate textual question.

| Cycles/yuga | Quarter | Elapsed years | Ayana ° | Cumulative path ° | Absolute arcsec/yr |
| --- | --- | --- | --- | --- | --- |
| 600 | 0 | 0 | 0 | 0 | 54.0 |
| 600 | 1 | 1,800 | 27 | 27 | 54.0 |
| 600 | 2 | 3,600 | 0 | 54 | 54.0 |
| 600 | 3 | 5,400 | -27 | 81 | 54.0 |
| 600 | 4 | 7,200 | 0 | 108 | 54.0 |
| 30 | 0 | 0 | 0 | 0 | 2.7 |
| 30 | 1 | 36,000 | 27 | 27 | 2.7 |
| 30 | 2 | 72,000 | 0 | 54 | 2.7 |
| 30 | 3 | 108,000 | -27 | 81 | 2.7 |
| 30 | 4 | 144,000 | 0 | 108 | 2.7 |

At 600 cycles, 1° takes 3600/54 = 66⅔ years; 27° = 1,800 years; 54° = 3,600 years; 108° = 7,200 years. At the end of a full cycle net displacement is zero, not 108°. Continuous extrapolation of |54″/yr| would give 360×3600/54 = 24,000 years, but it is not the bounded model. The alternative 30-cycle calculation is sensitivity only, not a verified textual witness. [Ayana numerical data](data/ayana_oscillation.csv).

---

## ९. नक्षत्रम्, नवांशः, नक्षत्राक्षरम् — the common 108-step circle

### 9.1 Exact angular geometry and nine lord triangles

The operational rules in §3 are sufficient for the following modern mathematical deductions (not separate primary verses). For λ ∈ [0,360), define k = floor(λ/(10/3)), rāśi = floor(k/9), nakṣatra = floor(k/4), pāda = (k mod 4)+1, navāṃśa sign = k mod 12 (0-based signs from Meṣa). Each step is 200′. Nakṣatra and rāśi major boundaries coincide every lcm(4,9)=36 steps, i.e. 0°, 120°, 240° (Meṣa–Aśvinī, Siṃha–Maghā, Dhanu–Mūla). This is a common longitude grid used for all grahas, not two different physical spheres belonging only to the Sun and Moon.

BPHS 46.12 (earlier transcription):

> कृत्तिकातः समारभ्य त्रिरावृत्य दशाधिपाः ।
> आचंकुरागुशबुकेशुपूर्वा विहगाः क्रमात् ॥

Working translation: starting at Kṛttikā the sequence of daśā lords repeats three times. The nine-lord Vimśottarī sequence yields groups of three equal sectors separated by 120°. These are daśā lords, not the Vedic nakṣatra deities or physical yogatārā coordinates.

| Lord | Nakṣatra 1 | Nakṣatra 2 | Nakṣatra 3 |
|---|---|---|---|
| केतु | अश्विनी | मघा | मूल |
| शुक्र | भरणी | पूर्वफाल्गुनी | पूर्वाषाढा |
| सूर्य | कृत्तिका | उत्तरफाल्गुनी | उत्तराषाढा |
| चन्द्र | रोहिणी | हस्त | श्रवण |
| मङ्गल | मृगशीर्ष | चित्रा | धनिष्ठा |
| राहु | आर्द्रा | स्वाती | शतभिषक् |
| गुरु | पुनर्वसु | विशाखा | पूर्वभाद्रपदा |
| शनि | पुष्य | अनुराधा | उत्तरभाद्रपदा |
| बुध | आश्लेषा | ज्येष्ठा | रेवती |

Source: [BPHS chapters 46–50](https://sanskritdocuments.org/doc_z_misc_sociology_astrology/par4650.html). Nine equilateral triangles are a valid representation of the equal-sector midpoints; no original drawing instruction was identified. The identity 108 = 1¹ × 2² × 3³ = 4 × 27 is valid but 1 is not a prime and its inclusion is decorative; no primary derivation through prime factors located.

### 9.2 Ninefold longitude transformation and eight directions

The traditional navāṃśa rule in §3.3 is equivalent to f(λ)=9λ mod 360°. On a numbered 108-grid the construction connects point k to point 9k mod 108. The continuous chord family has eight cusps (9−1); similar patterns exist for every multiplier m with m−1 cusps. The continuous fixed points satisfy 8λ=0 mod 360, giving k×45° for k=0,…,7. In the discrete grid 8k=0 mod 108 has gcd(8,108)=4 solutions: k=0,27,54,81. The other four continuous fixed directions fall midway between pāda boundaries. Moreover f on the discrete grid has only 12 distinct destination points because gcd(9,108)=9. Thus the 108-chord image is a visualization, not an exact equal-petal directional mandala prescribed by BPHS.

### 9.2.1 Exact chord-envelope derivation and fixed-point distinction

On a unit circle, chord endpoints are (cos θ,sin θ) and (cos mθ,sin mθ). Let a=(m+1)θ/2 and b=(m−1)θ/2. The chord lies on x cos a + y sin a = cos b. With continuous θ, the envelope also satisfies −x sin a + y cos a = −(m−1)/(m+1) sin b (differentiate the first equation with respect to θ). Thus, with u=(cos a,sin a) and v=(−sin a,cos a), the envelope point is cos b u − ((m−1)/(m+1)) sin b v. Differentiation gives E′(θ) = [2m/(m+1)] cos b · v; hence the derivative vanishes where cos b=0 (for m>1), giving m−1 cusps over one turn. For m=9 the generating parameters are θ=(2k+1)π/8, k=0,…,7. At these parameters the envelope points lie at radius 4/5 and in the corresponding eight intermediate directions (up to a common rotation); they are not the fixed endpoints θ=kπ/4, where sin b=0. This is the continuous envelope, not proof that an individual discrete chart has eight physically meaningful lotus petals.

Discrete fixed points: 9k ≡ k (mod 108) ⇒ 8k ≡ 0 (mod 108). Divide by gcd(8,108)=4 to obtain k≡0 (mod 27); k=0,27,54,81. Continuous fixed directions at 45°,135°,225°,315° correspond to half-integer indices 13.5,40.5,67.5,94.5; they are not grid boundaries. Since gcd(9,108)=9, 9k mod 108 reaches 12 distinct destinations. Different reference axes (ecliptic, horizon, polar) cannot be identified without a coordinate transformation and textual justification.

Nine nakṣatra triangles: centres at λ=(j+1/2)×360/27; adding 9 or 18 to j adds 120° or 240°. Each side on a unit circle has length 2 sin60°=√3. These are equal-sector centres, not physical stars.

[All 108 discrete grid coordinates and D9 mappings](data/celestial_grid.csv).

### 9.3 Naming according to nakṣatra versus naming by pāda

मानवगृह्यसूत्र, खण्ड 18.2 (excerpt from prior review):

> यशस्यं नामधेयं देवताश्रयं नक्षत्राश्रयम् ।

Translation: an auspicious name associated with a deity or nakṣatra. चरकसंहिता शरीरस्थान 8.50 (excerpt):

> कुमारस्य पिता द्वे नामनी कारयेन्नाक्षत्रिकं नामाभिप्रायिकं च ।

Translation: the father should arrange two names, one nakṣatra-associated and one according to preference. These establish naming associated with the nakṣatra, not yet the full 108-syllable table. These locators are inherited and need a fresh edition check if quoted independently.

मुहूर्तगणपति 7.9 (prior witness):

> अश्विनी तु चुचेचोला लीलूलेलो भरण्यपि ।
> कृत्तिका स्यादईऊए रोहिण्योवाविवु स्मृता ॥

Translation: Aśvinī has चु चे चो ला, Bharaṇī ली लू ले लो, Kṛttikā अ ई ऊ ए, Rohiṇī ओ वा वि वु. 7.14 distinguishes Abhijit and Śravaṇa:

> भेभोजाज्युत्तराषाढा जूजेजोखस्तथाभिजित् ।
> खीखूखेखो श्रवो ज्ञेयो गागीगूगे धनिष्ठिका ॥

Translation: Uttarāṣāḍhā भे भो जा जि, Abhijit जू जे जो ख, Śravaṇa खी खू खे खो, Dhaniṣṭhā गा गी गू गे. Source: [chapter 7](https://vedicpupil.in/hi/library/books/muhurta-ganapati/chapter-7).

अपराजितपृच्छा, सूत्र 44 (searchable p.287):

> अष्टोत्तरशतं वर्णाः (नक्षत्र चरणोद्भवाः ।
> सम्भवन्त्यवकहोडाचक्रानुक्रमतः किल) ॥

Working translation: 108 syllables arise from nakṣatra quarters in the sequence of the Avakahoḍā diagram. The parentheses are editorially significant and preserved; the list also contains Abhijit. Source: [digital witness](https://jainqq.org/explore/008438/287). Scan collation remains open. A 28-name list with four assignments each gives 112, not the 108 equal-grid assignments. The modern post's claim that two sources agree on 103/108 and differ only in vowel length cannot be reproduced without identifying both witnesses. Neither source proves physical acoustic sounds originate in the stars.

### 9.4 Conventional 27-nakṣatra naming table (not a critical edition)

| नक्षत्रम् | १ | २ | ३ | ४ |
|---|---|---|---|---|
| अश्विनी | चू | चे | चो | ला |
| भरणी | ली | लू | ले | लो |
| कृत्तिका | अ | ई | उ | ए |
| रोहिणी | ओ | वा | वी | वू |
| मृगशीर्ष | वे | वो | का | की |
| आर्द्रा | कू | घ | ङ | छ |
| पुनर्वसु | के | को | हा | ही |
| पुष्य | हू | हे | हो | डा |
| आश्लेषा | डी | डू | डे | डो |
| मघा | मा | मी | मू | मे |
| पूर्वफाल्गुनी | मो | टा | टी | टू |
| उत्तरफाल्गुनी | टे | टो | पा | पी |
| हस्त | पू | ष | ण | ठ |
| चित्रा | पे | पो | रा | री |
| स्वाती | रू | रे | रो | ता |
| विशाखा | ती | तू | ते | तो |
| अनुराधा | ना | नी | नू | ने |
| ज्येष्ठा | नो | या | यी | यू |
| मूल | ये | यो | भा | भी |
| पूर्वाषाढा | भू | धा | फा | ढा |
| उत्तराषाढा | भे | भो | जा | जी |
| श्रवण | खी | खू | खे | खो |
| धनिष्ठा | गा | गी | गू | गे |
| शतभिषक् | गो | सा | सी | सू |
| पूर्वभाद्रपदा | से | सो | दा | दी |
| उत्तरभाद्रपदा | दू | थ | झ | ञ |
| रेवती | दे | दो | चा | ची |

This is the conventional example from the conversation, not a claim that every witness agrees or that every assignment is unique across all systems. Some traditions give Ju, Je, Jo, Gha for Śravaṇa; keep that separate rather than moving Abhijit entries silently.

### 9.5 Lunar transit validation (modern, not primary evidence)

Recomputed in this consolidation with Moshier 2.10.03 + `SIDM_LAHIRI`, geocentric sidereal Moon, successive roots every 200′ of longitude. Aśvinī entry 22 Nov 2026 05:55:07 IST; return 19 Dec 2026 15:58:13 IST. Elapsed 27.418822 days; minimum/maximum pāda transit 5.288359 and 6.785761 hours; average 6.0931 hours. This verifies the date-specific example under the selected validation profile only. It is distinct from the mean sidereal month, a human's naming practice, and physical stellar positions. No fixed-star coordinates were compared.

### 9.6 All 108 lunar pāda intervals — 22 November to 19 December 2026

The Moon's geocentric sidereal longitude (Lahiri, Moshier) is solved at successive 200′ boundaries. At each root λ = k×(10/3) degrees modulo 360. Entry/exit use IST (UTC+05:30); duration = (JD_exit − JD_entry)×24 hours. Naming syllables are the conventional table in §9.4, not a critical edition. No actual sound emitted by the Moon is implied.

| Step | नक्षत्रम् | पाद | अक्षर | Start ° | Entry IST | Exit IST | Hours |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | अश्विनी | 1 | चू | 0.000000 | 2026-11-22 05:55:07 | 2026-11-22 11:34:04 | 5.649248 |
| 2 | अश्विनी | 2 | चे | 3.333333 | 2026-11-22 11:34:04 | 2026-11-22 17:10:26 | 5.605890 |
| 3 | अश्विनी | 3 | चो | 6.666667 | 2026-11-22 17:10:26 | 2026-11-22 22:44:19 | 5.564876 |
| 4 | अश्विनी | 4 | ला | 10.000000 | 2026-11-22 22:44:19 | 2026-11-23 04:15:54 | 5.526352 |
| 5 | भरणी | 1 | ली | 13.333333 | 2026-11-23 04:15:54 | 2026-11-23 09:45:20 | 5.490448 |
| 6 | भरणी | 2 | लू | 16.666667 | 2026-11-23 09:45:20 | 2026-11-23 15:12:46 | 5.457271 |
| 7 | भरणी | 3 | ले | 20.000000 | 2026-11-23 15:12:46 | 2026-11-23 20:38:23 | 5.426917 |
| 8 | भरणी | 4 | लो | 23.333333 | 2026-11-23 20:38:23 | 2026-11-24 02:02:21 | 5.399459 |
| 9 | कृत्तिका | 1 | अ | 26.666667 | 2026-11-24 02:02:21 | 2026-11-24 07:24:51 | 5.374961 |
| 10 | कृत्तिका | 2 | ई | 30.000000 | 2026-11-24 07:24:51 | 2026-11-24 12:46:03 | 5.353467 |
| 11 | कृत्तिका | 3 | उ | 33.333333 | 2026-11-24 12:46:03 | 2026-11-24 18:06:09 | 5.335012 |
| 12 | कृत्तिका | 4 | ए | 36.666667 | 2026-11-24 18:06:09 | 2026-11-24 23:25:20 | 5.319614 |
| 13 | रोहिणी | 1 | ओ | 40.000000 | 2026-11-24 23:25:20 | 2026-11-25 04:43:46 | 5.307282 |
| 14 | रोहिणी | 2 | वा | 43.333333 | 2026-11-25 04:43:46 | 2026-11-25 10:01:39 | 5.298011 |
| 15 | रोहिणी | 3 | वी | 46.666667 | 2026-11-25 10:01:39 | 2026-11-25 15:19:09 | 5.291785 |
| 16 | रोहिणी | 4 | वू | 50.000000 | 2026-11-25 15:19:09 | 2026-11-25 20:36:28 | 5.288580 |
| 17 | मृगशीर्ष | 1 | वे | 53.333333 | 2026-11-25 20:36:28 | 2026-11-26 01:53:46 | 5.288359 |
| 18 | मृगशीर्ष | 2 | वो | 56.666667 | 2026-11-26 01:53:46 | 2026-11-26 07:11:14 | 5.291076 |
| 19 | मृगशीर्ष | 3 | का | 60.000000 | 2026-11-26 07:11:14 | 2026-11-26 12:29:02 | 5.296673 |
| 20 | मृगशीर्ष | 4 | की | 63.333333 | 2026-11-26 12:29:02 | 2026-11-26 17:47:21 | 5.305084 |
| 21 | आर्द्रा | 1 | कू | 66.666667 | 2026-11-26 17:47:21 | 2026-11-26 23:06:19 | 5.316235 |
| 22 | आर्द्रा | 2 | घ | 70.000000 | 2026-11-26 23:06:19 | 2026-11-27 04:26:07 | 5.330038 |
| 23 | आर्द्रा | 3 | ङ | 73.333333 | 2026-11-27 04:26:07 | 2026-11-27 09:46:54 | 5.346398 |
| 24 | आर्द्रा | 4 | छ | 76.666667 | 2026-11-27 09:46:54 | 2026-11-27 15:08:49 | 5.365211 |
| 25 | पुनर्वसु | 1 | के | 80.000000 | 2026-11-27 15:08:49 | 2026-11-27 20:32:00 | 5.386361 |
| 26 | पुनर्वसु | 2 | को | 83.333333 | 2026-11-27 20:32:00 | 2026-11-28 01:56:35 | 5.409726 |
| 27 | पुनर्वसु | 3 | हा | 86.666667 | 2026-11-28 01:56:35 | 2026-11-28 07:22:41 | 5.435174 |
| 28 | पुनर्वसु | 4 | ही | 90.000000 | 2026-11-28 07:22:41 | 2026-11-28 12:50:27 | 5.462562 |
| 29 | पुष्य | 1 | हू | 93.333333 | 2026-11-28 12:50:27 | 2026-11-28 18:19:57 | 5.491744 |
| 30 | पुष्य | 2 | हे | 96.666667 | 2026-11-28 18:19:57 | 2026-11-28 23:51:18 | 5.522563 |
| 31 | पुष्य | 3 | हो | 100.000000 | 2026-11-28 23:51:18 | 2026-11-29 05:24:36 | 5.554857 |
| 32 | पुष्य | 4 | डा | 103.333333 | 2026-11-29 05:24:36 | 2026-11-29 10:59:54 | 5.588461 |
| 33 | आश्लेषा | 1 | डी | 106.666667 | 2026-11-29 10:59:54 | 2026-11-29 16:37:18 | 5.623203 |
| 34 | आश्लेषा | 2 | डू | 110.000000 | 2026-11-29 16:37:18 | 2026-11-29 22:16:50 | 5.658909 |
| 35 | आश्लेषा | 3 | डे | 113.333333 | 2026-11-29 22:16:50 | 2026-11-30 03:58:33 | 5.695405 |
| 36 | आश्लेषा | 4 | डो | 116.666667 | 2026-11-30 03:58:33 | 2026-11-30 09:42:30 | 5.732516 |
| 37 | मघा | 1 | मा | 120.000000 | 2026-11-30 09:42:30 | 2026-11-30 15:28:42 | 5.770070 |
| 38 | मघा | 2 | मी | 123.333333 | 2026-11-30 15:28:42 | 2026-11-30 21:17:11 | 5.807895 |
| 39 | मघा | 3 | मू | 126.666667 | 2026-11-30 21:17:11 | 2026-12-01 03:07:56 | 5.845827 |
| 40 | मघा | 4 | मे | 130.000000 | 2026-12-01 03:07:56 | 2026-12-01 09:00:57 | 5.883708 |
| 41 | पूर्वफाल्गुनी | 1 | मो | 133.333333 | 2026-12-01 09:00:57 | 2026-12-01 14:56:14 | 5.921387 |
| 42 | पूर्वफाल्गुनी | 2 | टा | 136.666667 | 2026-12-01 14:56:14 | 2026-12-01 20:53:46 | 5.958723 |
| 43 | पूर्वफाल्गुनी | 3 | टी | 140.000000 | 2026-12-01 20:53:46 | 2026-12-02 02:53:30 | 5.995584 |
| 44 | पूर्वफाल्गुनी | 4 | टू | 143.333333 | 2026-12-02 02:53:30 | 2026-12-02 08:55:24 | 6.031853 |
| 45 | उत्तरफाल्गुनी | 1 | टे | 146.666667 | 2026-12-02 08:55:24 | 2026-12-02 14:59:27 | 6.067423 |
| 46 | उत्तरफाल्गुनी | 2 | टो | 150.000000 | 2026-12-02 14:59:27 | 2026-12-02 21:05:35 | 6.102204 |
| 47 | उत्तरफाल्गुनी | 3 | पा | 153.333333 | 2026-12-02 21:05:35 | 2026-12-03 03:13:45 | 6.136117 |
| 48 | उत्तरफाल्गुनी | 4 | पी | 156.666667 | 2026-12-03 03:13:45 | 2026-12-03 09:23:54 | 6.169102 |
| 49 | हस्त | 1 | पू | 160.000000 | 2026-12-03 09:23:54 | 2026-12-03 15:35:58 | 6.201113 |
| 50 | हस्त | 2 | ष | 163.333333 | 2026-12-03 15:35:58 | 2026-12-03 21:49:53 | 6.232118 |
| 51 | हस्त | 3 | ण | 166.666667 | 2026-12-03 21:49:53 | 2026-12-04 04:05:37 | 6.262101 |
| 52 | हस्त | 4 | ठ | 170.000000 | 2026-12-04 04:05:37 | 2026-12-04 10:23:05 | 6.291062 |
| 53 | चित्रा | 1 | पे | 173.333333 | 2026-12-04 10:23:05 | 2026-12-04 16:42:13 | 6.319011 |
| 54 | चित्रा | 2 | पो | 176.666667 | 2026-12-04 16:42:13 | 2026-12-04 23:02:59 | 6.345971 |
| 55 | चित्रा | 3 | रा | 180.000000 | 2026-12-04 23:02:59 | 2026-12-05 05:25:18 | 6.371977 |
| 56 | चित्रा | 4 | री | 183.333333 | 2026-12-05 05:25:18 | 2026-12-05 11:49:07 | 6.397069 |
| 57 | स्वाती | 1 | रू | 186.666667 | 2026-12-05 11:49:07 | 2026-12-05 18:14:24 | 6.421295 |
| 58 | स्वाती | 2 | रे | 190.000000 | 2026-12-05 18:14:24 | 2026-12-06 00:41:05 | 6.444708 |
| 59 | स्वाती | 3 | रो | 193.333333 | 2026-12-06 00:41:05 | 2026-12-06 07:09:07 | 6.467360 |
| 60 | स्वाती | 4 | ता | 196.666667 | 2026-12-06 07:09:07 | 2026-12-06 13:38:29 | 6.489306 |
| 61 | विशाखा | 1 | ती | 200.000000 | 2026-12-06 13:38:29 | 2026-12-06 20:09:07 | 6.510596 |
| 62 | विशाखा | 2 | तू | 203.333333 | 2026-12-06 20:09:07 | 2026-12-07 02:41:00 | 6.531275 |
| 63 | विशाखा | 3 | ते | 206.666667 | 2026-12-07 02:41:00 | 2026-12-07 09:14:05 | 6.551383 |
| 64 | विशाखा | 4 | तो | 210.000000 | 2026-12-07 09:14:05 | 2026-12-07 15:48:20 | 6.570951 |
| 65 | अनुराधा | 1 | ना | 213.333333 | 2026-12-07 15:48:20 | 2026-12-07 22:23:44 | 6.589997 |
| 66 | अनुराधा | 2 | नी | 216.666667 | 2026-12-07 22:23:44 | 2026-12-08 05:00:15 | 6.608531 |
| 67 | अनुराधा | 3 | नू | 220.000000 | 2026-12-08 05:00:15 | 2026-12-08 11:37:50 | 6.626547 |
| 68 | अनुराधा | 4 | ने | 223.333333 | 2026-12-08 11:37:50 | 2026-12-08 18:16:29 | 6.644026 |
| 69 | ज्येष्ठा | 1 | नो | 226.666667 | 2026-12-08 18:16:29 | 2026-12-09 00:56:08 | 6.660933 |
| 70 | ज्येष्ठा | 2 | या | 230.000000 | 2026-12-09 00:56:08 | 2026-12-09 07:36:46 | 6.677219 |
| 71 | ज्येष्ठा | 3 | यी | 233.333333 | 2026-12-09 07:36:46 | 2026-12-09 14:18:20 | 6.692817 |
| 72 | ज्येष्ठा | 4 | यू | 236.666667 | 2026-12-09 14:18:20 | 2026-12-09 21:00:48 | 6.707645 |
| 73 | मूल | 1 | ये | 240.000000 | 2026-12-09 21:00:48 | 2026-12-10 03:44:06 | 6.721603 |
| 74 | मूल | 2 | यो | 243.333333 | 2026-12-10 03:44:06 | 2026-12-10 10:28:10 | 6.734580 |
| 75 | मूल | 3 | भा | 246.666667 | 2026-12-10 10:28:10 | 2026-12-10 17:12:57 | 6.746446 |
| 76 | मूल | 4 | भी | 250.000000 | 2026-12-10 17:12:57 | 2026-12-10 23:58:23 | 6.757061 |
| 77 | पूर्वाषाढा | 1 | भू | 253.333333 | 2026-12-10 23:58:23 | 2026-12-11 06:44:21 | 6.766272 |
| 78 | पूर्वाषाढा | 2 | धा | 256.666667 | 2026-12-11 06:44:21 | 2026-12-11 13:30:47 | 6.773918 |
| 79 | पूर्वाषाढा | 3 | फा | 260.000000 | 2026-12-11 13:30:47 | 2026-12-11 20:17:35 | 6.779830 |
| 80 | पूर्वाषाढा | 4 | ढा | 263.333333 | 2026-12-11 20:17:35 | 2026-12-12 03:04:37 | 6.783836 |
| 81 | उत्तराषाढा | 1 | भे | 266.666667 | 2026-12-12 03:04:37 | 2026-12-12 09:51:45 | 6.785761 |
| 82 | उत्तराषाढा | 2 | भो | 270.000000 | 2026-12-12 09:51:45 | 2026-12-12 16:38:53 | 6.785433 |
| 83 | उत्तराषाढा | 3 | जा | 273.333333 | 2026-12-12 16:38:53 | 2026-12-12 23:25:51 | 6.782684 |
| 84 | उत्तराषाढा | 4 | जी | 276.666667 | 2026-12-12 23:25:51 | 2026-12-13 06:12:29 | 6.777357 |
| 85 | श्रवण | 1 | खी | 280.000000 | 2026-12-13 06:12:29 | 2026-12-13 12:58:39 | 6.769306 |
| 86 | श्रवण | 2 | खू | 283.333333 | 2026-12-13 12:58:39 | 2026-12-13 19:44:09 | 6.758399 |
| 87 | श्रवण | 3 | खे | 286.666667 | 2026-12-13 19:44:09 | 2026-12-14 02:28:49 | 6.744527 |
| 88 | श्रवण | 4 | खो | 290.000000 | 2026-12-14 02:28:49 | 2026-12-14 09:12:28 | 6.727601 |
| 89 | धनिष्ठा | 1 | गा | 293.333333 | 2026-12-14 09:12:28 | 2026-12-14 15:54:56 | 6.707560 |
| 90 | धनिष्ठा | 2 | गी | 296.666667 | 2026-12-14 15:54:56 | 2026-12-14 22:35:59 | 6.684370 |
| 91 | धनिष्ठा | 3 | गू | 300.000000 | 2026-12-14 22:35:59 | 2026-12-15 05:15:28 | 6.658028 |
| 92 | धनिष्ठा | 4 | गे | 303.333333 | 2026-12-15 05:15:28 | 2026-12-15 11:53:11 | 6.628564 |
| 93 | शतभिषक् | 1 | गो | 306.666667 | 2026-12-15 11:53:11 | 2026-12-15 18:28:57 | 6.596042 |
| 94 | शतभिषक् | 2 | सा | 310.000000 | 2026-12-15 18:28:57 | 2026-12-16 01:02:35 | 6.560557 |
| 95 | शतभिषक् | 3 | सी | 313.333333 | 2026-12-16 01:02:35 | 2026-12-16 07:33:55 | 6.522238 |
| 96 | शतभिषक् | 4 | सू | 316.666667 | 2026-12-16 07:33:55 | 2026-12-16 14:02:47 | 6.481245 |
| 97 | पूर्वभाद्रपदा | 1 | से | 320.000000 | 2026-12-16 14:02:47 | 2026-12-16 20:29:03 | 6.437768 |
| 98 | पूर्वभाद्रपदा | 2 | सो | 323.333333 | 2026-12-16 20:29:03 | 2026-12-17 02:52:35 | 6.392021 |
| 99 | पूर्वभाद्रपदा | 3 | दा | 326.666667 | 2026-12-17 02:52:35 | 2026-12-17 09:13:14 | 6.344243 |
| 100 | पूर्वभाद्रपदा | 4 | दी | 330.000000 | 2026-12-17 09:13:14 | 2026-12-17 15:30:55 | 6.294692 |
| 101 | उत्तरभाद्रपदा | 1 | दू | 333.333333 | 2026-12-17 15:30:55 | 2026-12-17 21:45:32 | 6.243643 |
| 102 | उत्तरभाद्रपदा | 2 | थ | 336.666667 | 2026-12-17 21:45:32 | 2026-12-18 03:57:01 | 6.191381 |
| 103 | उत्तरभाद्रपदा | 3 | झ | 340.000000 | 2026-12-18 03:57:01 | 2026-12-18 10:05:18 | 6.138199 |
| 104 | उत्तरभाद्रपदा | 4 | ञ | 343.333333 | 2026-12-18 10:05:18 | 2026-12-18 16:10:22 | 6.084397 |
| 105 | रेवती | 1 | दे | 346.666667 | 2026-12-18 16:10:22 | 2026-12-18 22:12:11 | 6.030273 |
| 106 | रेवती | 2 | दो | 350.000000 | 2026-12-18 22:12:11 | 2026-12-19 04:10:45 | 5.976123 |
| 107 | रेवती | 3 | चा | 353.333333 | 2026-12-19 04:10:45 | 2026-12-19 10:06:05 | 5.922239 |
| 108 | रेवती | 4 | ची | 356.666667 | 2026-12-19 10:06:05 | 2026-12-19 15:58:13 | 5.868902 |

**Checks:** 108 intervals; contiguous start/end roots, elapsed 27.418822101 days; average 6.093071578 h; minimum 5.288359322 h; maximum 6.785760809 h. The summed intervals equal the complete circuit. The dates are for this selected ayanāṃśa and ephemeris backend, not native Siddhāntic positions. Full UT and IST time stamps, Julian dates and boundaries: [108 lunar pāda transit records](data/2026_lunar_pada_transits.csv).

---

## १०. प्राणः, कालः, अजपा and अक्षमाला — 21,600 as a bridge

### 10.1 Time and angular measure

सूर्यसिद्धान्त 1.11–12:

> प्राणादिः कथितो मूर्तस्त्रुट्याद्योऽमूर्तसंज्ञकः ।
> षड्भिः प्राणैर्विनाडी स्यात्तत्षष्ट्या नाडिका स्मृता ॥
> नाडीषष्ट्या तु नाक्षत्रमहोरात्रं प्रकीर्तितम् ।

Translation: measurable time begins with prāṇa, smaller divisions with truṭi; six prāṇas form one vināḍī, sixty of those one nāḍikā; sixty nāḍikās a sidereal day and night. (Last line is an excerpt.)

आर्यभटीय, गीतिका 1.6 (excerpt):

> प्राणेन एति कलां भम् ।

Translation: in one prāṇa the stellar sphere moves one arcminute. The 21,600 prāṇas in a sidereal rotation equal 21,600 arcminutes in 360°; 108 × 200 = 21,600. Half the daily count is 10,800, numerically equal to the schematic annual muhūrta count but different units. A prāṇa is four normalized sidereal seconds; in ordinary mean solar seconds it is roughly 3.989, and actual human breath varies. Uniform equatorial rotation is not the actual uniform rising time of each inclined ecliptic pāda. Sources: [SS 1](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१), [आर्यभटीय 1](https://sa.wikisource.org/wiki/आर्यभटीयम्/पादः_१).

### 10.1.1 Time and angular units, complete arithmetic

60 nāḍikās × 60 vināḍīs × 6 prāṇas = 21,600 prāṇas. 360°×60′ = 21,600′. One step = 360°/108 = 10/3° = 200′. Thus 200 prāṇas per idealized 200′ of equatorial rotation and 108×200 = 21,600. In a normalized sidereal day, 86,400/21,600 = 4 sidereal seconds per prāṇa; 200×4 = 800 seconds = 13 min 20 s. Taking an illustrative mean sidereal day of 86,164.09 ordinary seconds gives 3.98907824 s/prāṇa and 797.8156 s/step. Half the cycle gives 10,800 prāṇas. The Vedic schematic year independently contains 360×30 = 10,800 muhūrtas. The 21,600 ajapā count, if grouped into 108, would be 200 rounds, not a stated prescription in the cited Upaniṣad. None of these conversions equates respiration, physical acoustic waves, or ecliptic rising times.

### 10.2 योगचूडामण्युपनिषद् 32–33

> हंसहंसेत्यमुं मन्त्रं जीवो जपति सर्वदा ।
> षट्शतानि दिवा रात्रौ सहस्राण्येकविंशतिः ॥
> एतत्सङ्ख्यान्वितं मन्त्रं जीवो जपति सर्वदा ।
> अजपा नाम गायत्री योगिनां मोक्षदा सदा ॥

Translation: the being continually recites the mantra हंस; its day-and-night count is 21,600. This is the ajapā Gāyatrī. This is a conventional breath-mantra count, not a measurement of every individual's breathing. The 200 rounds of 108 are an arithmetic grouping, not an explicit prescription in these lines. [Source](https://sanskritdocuments.org/doc_upanishhat/yogachud.html).

### 10.3 हंसोपनिषद् — solar and lunar invocation

Excerpts from the prior discussion: `अहोरात्रयोरेकविंशतिसहस्राणि षट् शतान्यधिकानि भवन्ति` (21,600 in day and night); `सूर्याय सोमाय निरञ्जनाय निराभासाय` (to Sun, Soma, the stainless and unmanifest/without appearance); `एवं कृत्वा हृदये अष्टदले हंसात्मानं ध्यायेत्` (meditate upon Haṃsa in the eight-petalled heart). The directional interpretation is discussed in §11. [Source](https://sa.wikisource.org/wiki/हंसोपनिषद्). The count and the invocation establish a textual bridge of breath, sacred sound, solar/lunar imagery and the lotus. Not an explicit celestial mālā equation.

### 10.4 Additional mālā evidence and independent constructions

**साम्बपुराण 47.14, prior witness:**

> शतमष्टाधिकं चैव चतुः पञ्चाशदेव च ।
> सप्तविंशति सङ्ख्या वा अक्षसङ्ख्योपदिश्यते ॥

Translation: 108, 54 or 27 are prescribed as bead counts. Other witnesses need collation; do not normalize Devībhāgavata's 50 to 54. In solar worship these counts are suggestive of 27×1/2/4, but the verse does not say that is their origin. [Source](https://vishvasa.github.io/purANam/upapurANam/sAmba-purANam/).

**अक्षमालिकोपनिषद्:**

> आदिक्षान्तैरक्षरैरक्षमालामष्टोत्तरशतं स्पृशेत् ।

Translation: touch the rosary 108 times using the letters from अ to क्ष. The surrounding description identifies thread with Brahman, right with Śiva, left with Viṣṇu, face with Sarasvatī, tail with Gāyatrī, knot with Prakṛti, and addresses the mālā as `दिवाप्रवर्तिके रात्रिप्रवर्तिके` (setting day and night in motion) and as embodying all principles, knowledge, powers and deities. It enumerates 50 letter beads plus a summit bead in this procedure; 108 touches are not 108 physical beads. [Source](https://sanskritdocuments.org/doc_upanishhat/akshamalika.html).

**सनत्कुमारतन्त्र 10.4–5** (traditional Tantra, supplementary scope, not Vedic Śruti):

> क्रमोत्क्रमगतैर्माला मातृकार्णैः सबिन्दुकैः ।

Translation: the mālā is formed with the mother letters in forward and reverse order, with bindu. With eight letter classes mentioned nearby, a conditional reconstruction using 50 letters yields 50+50+8=108. The precise counting convention and full wording need collation; this equation is not quoted as a primary verse. [Source](https://sa.wikisource.org/wiki/सनत्कुमारतन्त्रम्). गौतमतन्त्र's reported 108-bead verse is another lead, not a source of an astronomical explanation; locator not secured in the conversation.

**भगवद्गीता 7.7–8:** `मयि सर्वमिदं प्रोतं सूत्रे मणिगणा इव` (all this is strung upon me like beads on a thread); followed by the luminaries and sound (see §12). This supplies cosmic bead imagery, not a one-to-one pāda/bead rule.

A later Swaminarayan teaching explicitly associates 108 beads with 27×4 nakṣatra quarters and the summit bead with Meru; it was noted as living tradition in the discussion. It is not admitted as original ancient Sanskrit evidence, and the precise publication locator needs confirmation. No root text in the bounded review directly derives the 108-bead mālā from the 108 ecliptic steps. The sky-walking interpretation is a symbolic synthesis, not established historical origin.

---

## ११. अष्टदलपद्मम् — eight-petalled lotus, eight fixed directions and solar forms

### 11.1 हंसोपनिषद् — the text's own explanation

Excerpt from §8 (prose, not a metrical verse):

> तस्याष्टधा वृत्तिर्भवति । पूर्वदले पुण्ये मतिः । आग्नेये निद्रालस्यादयो भवन्ति । याम्ये क्रौर्ये मतिः । नैर्ऋते पापे मनीषा । वारुण्यां क्रीडा । वायव्यां गमनादौ बुद्धिः । सौम्ये रतिप्रीतिः । ईशान्ये द्रव्यादानम् । मध्ये वैराग्यम् ।

Translation: its activity is eightfold: in the east the inclination is toward virtue; southeast, sleep and indolence; south, cruelty; southwest, wrongdoing; west, play; northwest, movement; north, affection and enjoyment; northeast, acquisition of wealth; the middle is detachment.

The ensuing passage also specifies `केसरे जाग्रदवस्था । कर्णिकायां स्वप्नम् । लिङ्गे सुषुप्तिः । पद्मत्यागे तुरीयम् ।` — waking in the filaments, dream in the central receptacle, deep sleep in the liṅga, and the fourth state in relinquishing the lotus. This is a model of consciousness. The wider passage connects Haṃsa, the Sun, Soma and daily ajapā. Neither the directional dispositions nor the states of consciousness are identified with a D9 chart. Source: [हंसोपनिषद् §8](https://sa.wikisource.org/wiki/हंसोपनिषद्) (reopened in this review).

### 11.2 मैत्रायण्युपनिषत् ६.१–२ — lotus as celestial space

> असौ वा आदित्यो बहिरात्मान्तरात्मा प्राणः ।

Translation: the Sun is the external Self; prāṇa is the internal Self.

> तत्पुष्करं योऽयमाकाशोऽस्येमाः चतस्रो दिशश्चतस्र उपदिशो दलसंस्था आसम् ।

Translation: that lotus is this space; its four principal directions and four intermediate directions occupy the petals. The surrounding prose describes the Sun, fire, time and prāṇa. In the searchable witness the passage has some orthographic irregularities; this excerpt is not a critical reconstruction. Source: [Maitrī 6.2](https://akshara.ru/upanishads/maitryupanishat/6/2).

This is an explicit original cosmological lotus: eight directions, rather than a metaphor inferred solely from a later diagram. It is evidence for directional symbolism but not a prescription to multiply longitude by nine.

### 11.3 छान्दोग्योपनिषद् ८.१.१–३ — the cosmos within the heart lotus

> अथ यदिदमस्मिन्ब्रह्मपुरे दहरं पुण्डरीकं वेश्म ।

Translation: in this city of Brahman there is a small lotus dwelling. The subsequent description includes:

> उभे अस्मिन्द्यावापृथिवी अन्तरेव समाहिते उभावग्निश्च वायुश्च सूर्याचन्द्रमसावुभौ विद्युन्नक्षत्राणि ।

Translation: in it are contained both heaven and Earth, fire and air, both Sun and Moon, lightning and the nakṣatras. The space within is described as extensive as the outer space. This is a contemplative cosmological correspondence; the petal count and 108 are not stated. Source: [Chāndogya chapter 8](https://sanskritdocuments.org/doc_upanishhat/chhaandogya.html).

### 11.4 साम्बपुराणम् ५३.१ — solar lotus with centre

> प्रथमं चिन्तयेत् पद्ममष्टपत्रं सकर्णिकम् ।
> तन्मध्ये चिन्तयेद्देवं भास्करं रश्मिविग्रहम् ॥

Translation: first contemplate the eight-petalled lotus with its central receptacle; in its middle contemplate Bhāskara, whose form consists of rays. This is **eight petals plus one centre**, not merely eight solar positions in total. The verse does not name the petals as the seven Āraṇyaka Suns. [Primary verse, chapter 53](https://bharatkosha.org/hi/granth/samba-purana-hindi/adhyay/प्रथमं-चिन्तयेत्-पद्ममष्टपत्रं-सकर्णिकम्) (only root text of the bilingual edition is used).

### 11.5 शिवपुराणम् रुद्रसंहिता सृष्टिखण्ड ११.४५–४८ — powers and luminaries

Previously identified excerpt:

> सर्वज्ञत्वं तथैशान्यं कर्णिका सोम उच्यते ।
> सोमस्याधस्तथा सूर्यस्तस्याधः पावकस्त्वयम् ।

Translation: omniscience is assigned to the northeast; the central receptacle is Soma; beneath Soma is the Sun, beneath it fire. The surrounding eight-petal prescription assigns अणिमा, लघिमा, महिमा, प्राप्ति, प्राकाम्य, ईशित्व, वशित्व, सर्वज्ञत्व to the directions. This lotus contains vertical layering at its centre as well as horizontal directional symbolism. Locator inherited from the previous review; exact Sanskrit and assignment order still need fresh collation. Do not identify these powers with eight named Suns.

### 11.6 भविष्योत्तरपुराणान्तर्गत आदित्यहृदयम् १००–१०२ — directional solar names

The earlier chat paraphrased the southwest name as भग and proposed विष्णु for the northeast. The currently retrieved Sanskrit Documents witness actually reads **भर्गम्** and repeats **मित्रम्**. Preserve the reading, rather than replacing a repeated name to obtain eight distinct forms.

> अष्टपत्रलिखेत्पद्मं लिङ्गोमयमण्डले ।
> पूर्वपत्रे लिखेत् सूर्यमाग्नेयं तु रविं न्यसेत् ॥ १०० ॥
> याम्यायां च विवस्वन्तं नैर्ऋत्यां तु भर्गं न्यसेत् ।
> प्रतीच्यां वरुणं विद्याद्वायव्यां मित्रमेव च ॥ १०१ ॥
> आदित्यमुत्तरे पत्रे ईशान्यां मित्रमेव च ।
> मध्ये तु भास्करं विद्यादक्रमेण समर्चयेत् ॥ १०२ ॥

Translation: draw the eight-petalled lotus in the specified maṇḍala; assign Sūrya to east, Ravi to southeast, Vivasvat south, Bharga southwest, Varuṇa west, Mitra northwest, Āditya north, Mitra northeast; Bhāskara in the middle, then worship in order. Opening compound and variant names require edition collation. [Text witness](https://sanskritdocuments.org/doc_z_misc_navagraha/AdityahRRidayabhaviShyottarapurANa.html). Attribution in this circulating stotra is preserved; it is not a fresh demonstration of the antiquity of its recension. The original text as available was consulted, not a ritual survey.

| Relative direction | Solar name in this witness | Angle (east origin, clockwise; editorial) |
|---|---|---:|
| पूर्व | सूर्य | 0° |
| आग्नेय | रवि | 45° |
| दक्षिण / याम्य | विवस्वत् | 90° |
| नैऋत्य | भर्ग | 135° |
| पश्चिम / प्रतीची | वरुण | 180° |
| वायव्य | मित्र | 225° |
| उत्तर | आदित्य | 270° |
| ईशान | मित्र (repeated) | 315° |
| मध्य | भास्कर | — |

The angular labels are editorial; the verse states directions, not degrees. No independently collated primary witness for the proposed northeastern Viṣṇu substitution is secured here. Other Purāṇic solar-lotus rules may assign different names (e.g. solar saṃkrānti observances); they should be treated as separate patterns, not harmonized.

### 11.7 Comparative conclusion

| Witness | Petals | Central or cosmic content |
|---|---|---|
| Haṃsa | 8 mental dispositions/directions | Detachment, states of consciousness |
| Maitrī | 4 principal + 4 intermediate directions | Ākāśa, Sun, time, prāṇa |
| Chāndogya | Not specified | Cosmos within heart lotus |
| Sāmba | 8 | Bhāskara at centre |
| Śiva | 8 powers (prior locator) | Soma, Sun, fire in vertical sequence |
| Bhaviṣyottara-attributed stotra | 8 directional positions | Bhāskara at centre |
| Ninefold longitude map | 8 continuous fixed directions | Mathematical map, not a quoted maṇḍala |

This is an increasingly strong structural analogy, but no source in the present dossier equates the lotus with the ninefold longitude transformation. The 8 fixed points of continuous longitude are ecliptic angles; compass directions are local spatial bearings. Equal spacing does not establish a common coordinate frame. Moreover the eight-petalled solar lotus has a ninth central position whereas the eight Suns of TA 1.7 consist of seven plus Kaśyapa. That cardinality mismatch is evidence against a forced one-to-one mapping.

---

## १२. शब्दः खे — sound, space, vāyu and the limits of physical interpretation

### 12.1 भगवद्गीता ७.८

> रसोऽहमप्सु कौन्तेय प्रभास्मि शशिसूर्ययोः ।
> प्रणवः सर्ववेदेषु शब्दः खे पौरुषं नृषु ॥

Translation: I am taste in waters, the radiance of Moon and Sun, the praṇava in all Vedas, sound in space and vigour in people. खे is the locative of ख. The phrase शब्दः खे establishes an association; it has no verb prescribing propagation through a vacuum. The preceding bead simile 7.7 is cosmic imagery, not a count of beads. [Text, chapter 7](https://sa.wikisource.org/wiki/भगवद्गीता/ज्ञानविज्ञानयोगः).

### 12.2 तैत्तिरीयोपनिषत् २.१ — distinguish space from air

> तस्माद्वा एतस्मादात्मन आकाशः सम्भूतः । आकाशाद्वायुः । वायोरग्निः । अग्नेरापः । अद्भ्यः पृथिवी ।

Translation: from this Self arose space; from space vāyu, from vāyu fire, from fire waters, from waters Earth. The text explicitly distinguishes आकाश and वायु within a creation sequence. It does not supply a physical equation of state. [Source](https://sanskritdocuments.org/doc_upanishhat/taittiriya.html).

### 12.3 भागवतम् ३.२६.३२–३७ — sound as principle and its conveyance

Relevant 3.26.32–33 excerpts previously recorded:

> शब्दमात्रमभूत्तस्मान्नभः श्रोत्रं तु शब्दगम् ।
>
> अर्थाश्रयत्वं शब्दस्य द्रष्टुर्लिङ्गत्वमेव च ।
> तन्मात्रत्वं च नभसो लक्षणं कवयो विदुः ॥

Working translation: the subtle sound principle arises; space and the faculty apprehending sound are associated with it. Sound is connected with meaning, indicates the perceiver/speaker, and is characterized as the subtle principle of space. These are cosmological and epistemic categories, not an acoustic experiment. Read the whole creation passage before taking any fragment as a causal sequence. [3.26.33](https://vedabase.io/en/library/sb/3/26/33/).

3.26.37 (rechecked root text):

> चालनं व्यूहनं प्राप्तिर्नेतृत्वं द्रव्यशब्दयोः ।
> सर्वेन्द्रियाणामात्मत्वं वायोः कर्माभिलक्षणम् ॥

Translation: moving, arranging, reaching, conveying substance and sound, and sustaining the faculties are characteristic operations of vāyu. नेतृत्वं द्रव्यशब्दयोः is directly relevant to conveyance of sound. This supports a distinction between association with space and transport by vāyu, without claiming that the original categories coincide exactly with modern physics. [Primary verse](https://srimad-bhagavatam.vidhyamitra.com/3/26/37/).

### 12.4 वैशेषिकसूत्रम् २.२.३० (numbering varies)

> संयोगाद्विभागाच्च शब्दाच्च शब्दनिष्पत्तिः ।

Translation: sound arises from conjunction, separation and sound. The third category permits successive sound production; the sūtra alone neither states a modern wave equation nor quantifies velocity. The precise sūtra number is edition-dependent and not independently reopened in this consolidation.

### 12.5 Modern explanatory boundary (not primary evidence)

Ordinary mechanical sound propagates in material media (gases, liquids and solids); it cannot travel in a perfect vacuum. Rarefied cosmic gas and solar plasma support pressure and plasma waves under appropriate conditions, not necessarily ordinary audible sound reaching a human ear. Electromagnetic waves can travel in vacuum. Do not substitute शब्दतन्मात्र for pressure waves or electromagnetic radiation. Do not identify the naming syllables of §9 with emitted physical sounds. These limits keep the linguistic, contemplative and acoustic domains distinct.

---

## १३. अष्टसूर्याः — the complete eight-Sun inquiry

### 13.1 तैत्तिरीयारण्यकम् १.७ — named Suns and the axial source

The relevant root text, with Vedic accents omitted for readability, is located at the first praśna (अरुणप्रश्न), anuvāka 7, continuous sections 20–25 in one digital witness. The subdivision 1.7.1–6 is used in earlier discussions. [Accented Sanskrit witness](https://vaidhikadharma.org/taittiriya-aranyaka/prashna-1/) (rechecked); [alternate presentation](https://indike.org/pramana/in.veda.aranyaka.taittiriya.1.7). Only the Sanskrit root text is evidence. Digital punctuation, accent removal and sandhi segmentation are editorial.

1.7.1 (selected clauses):

> आरोगो भ्राजः पटरः पतङ्गः । स्वर्णरो ज्योतिषीमान् विभासः ।
> कश्यपोऽष्टमः । स महामेरुं न जहाति ।

Translation: Āroga, Bhrāja, Paṭara, Pataṅga, Svarṇara, Jyotiṣīmān, Vibhāsa; Kaśyapa is eighth; he does not leave Mahāmeru.

1.7.1–2:

> यस्मिन्त्सूर्या अर्पिताः सप्त साकम् ।
> ते अस्मै सर्वे कश्यपाज्ज्योतिर्लभन्ते ।

Translation: in whom the seven Suns are placed together; they all obtain light from Kaśyapa. The first clause belongs to a mantra addressing Kaśyapa's luminous formation (parallel in TB and AV below); it is not a statement that seven physical stars are inside another star. The surrounding account says Soma brings them out from Kaśyapa, using an artisan analogy. It also reports that teachers identify the seven head-prāṇas with Suns. This is an original-text interpretation within the Āraṇyaka and must not be confused with a modern commentary.

1.7.3–4, selected wording:

> अपश्यमहमेतत्सूर्यमण्डलं परिवर्तमानम् ।
> भ्राजपटरपतङ्गा निहने । तिष्ठन्नातपन्ति ।
> तस्मादिह तप्त्रितपाः । अमुत्रेतरे ।

Translation: I saw this solar disc revolving. Bhrāja, Paṭara and Pataṅga, standing in the lower/hidden region (निहने), radiate heat. Hence the heating group here; the others are elsewhere. The immediately preceding account attributes the revolving-disc statement to Gārgya Prāṇatrāta and includes references to Mahāmeru. The syntax of the intervening clauses warrants philological care; do not silently turn a command or reported speech into precise coordinates. The term निहने supports a lower-region interpretation, but the reference plane is not explicitly Earth's equator or centre. अमुत्र is 'there/elsewhere', not the Sanskrit term ऊर्ध्वम् or उत्तरम्.

1.7.4–6:

> सप्त दिशो नानासूर्याः ।
> दिग्भ्राज ऋतून् करोति ।
> नानालिङ्गत्वादृतूनां नानासूर्यत्वम् । अष्टौ तु व्यवसिता इति ।

Translation: seven directions, different Suns; shining through the directions, he makes the seasons; because seasons have differing characteristics there is a multiplicity of Suns, yet eight are established. The text reports multiple explanations, including priestly identifications and differing named seers' accounts; it does not require interpreting all eight as physical stars. The final expression in 1.7.6 also records a nine-Sun statement attributed in the textual tradition to Sākaṃ Plākṣi; this is a further witness-layer caution, not a ninth entity to be inserted in the earlier eight-name list. The seasonal rationale and numerical variation should not be erased to force a single rigid model.

### 13.2 Solar abodes — तैत्तिरीयारण्यकम् १.१६.१ (continuous §69)

> आरोगस्य स्थाने स्वतेजसा भानि । भ्राजस्य स्थाने स्वतेजसा भानि । पटरस्य स्थाने स्वतेजसा भानि । पतङ्गस्य स्थाने स्वतेजसा भानि । स्वर्णरस्य स्थाने स्वतेजसा भानि । ज्योतिषीमतस्य स्थाने स्वतेजसा भानि । विभासस्य स्थाने स्वतेजसा भानि । कश्यपस्य स्थाने स्वतेजसा भानि ।

Translation: may I shine with my own radiance in each named abode, beginning with Āroga and ending with Kaśyapa. All eight recur in the same order. The mantra explicitly says स्थान, not latitude, elevation, orbital radius, wavelength, or compass bearing. Source: [TA 1, anuvāka 16](https://vaidhikadharma.org/taittiriya-aranyaka/prashna-1/). Note the witness's form ज्योतिषीमतस्य; earlier chat used ज्योतिषीमतः. Both are recorded rather than treating a normalized grammatical form as diplomatic transcription.

### 13.3 Emergence from Kaśyapa — TA 1.8 (continuous §31)

> कश्यपादुदिताः सूर्याः । पापान्निर्मोचन्ति सर्वदा । रोदस्योरन्तर्देशेषु ।

Translation: the Suns arisen from Kaśyapa always release from wrongdoing; in the intervening regions of heaven and Earth … . The intervening-region phrase is part of an account about beings and their fate, so its grammatical attachment must be tested before assigning it to Suns. The earlier conversation quoted पापान्निर्घ्नन्ति; another retrieved text has पापान्निर्मोचन्ति. Record the difference; it does not alter the explicit कश्यपादुदिताः सूर्याः clause. [Source, first praśna](https://vaidhikadharma.org/taittiriya-aranyaka/prashna-1/).

### 13.4 Parallel Vedic mantras

तैत्तिरीयब्राह्मणम् २.७.१५.३ (previous locator):

> यत्ते शिल्पं कश्यप रोचनावत् । इन्द्रियावत्पुष्कलं चित्रभानु । यस्मिन्त्सूर्या अर्पिताः सप्त साकम् । तस्मिन्राजानमधिविश्रयेमम् ॥

Working translation: O Kaśyapa, your luminous, powerful, abundant formation of varied radiance, in which seven Suns are placed together—upon it may we establish this king. The same mantra is reused in TA; it is not independent evidence of seven separate physical objects. अथर्ववेद १३.३.१० parallels it with `यत्ते चन्द्रं कश्यप रोचनावत्` and the same seven-Sun clause. The textual variants (शिल्पम् vs चन्द्रम्, etc.) must be maintained; चन्द्रम् here need not be the proper name of the Moon without grammatical analysis. Earlier reference inherited; not a complete re-collation of AV/TB here.

ऋग्वेद ९.११४.३ (excerpt):

> सप्त दिशो नानासूर्याः सप्त होतार ऋत्विजः । देवा आदित्या ये सप्त ।

Translation: seven directions, various Suns, seven officiating priests, seven divine Ādityas. TA 1.7 repeats the mantra. The seven directions are not individually named in this excerpt; no direct assignments of Āroga etc. follow. [RV 9.114](https://sa.wikisource.org/wiki/ऋग्वेदः_सूक्तं_९.११४).

### 13.5 Two different Vedic lists of eight — do not merge

TA 1.13.2–3, prior locator, gives another enumeration:

> मित्रश्च वरुणश्च । धाता चार्यमा च । अंशश्च भगश्च । इन्द्रश्च विवस्वांश्चेत्येते ।

| Eight Suns (TA 1.7) | Eight Ādityas (TA 1.13; TB 1.1.9 parallel) |
|---|---|
| आरोगः | मित्रः |
| भ्राजः | वरुणः |
| पटरः | धाता |
| पतङ्गः | अर्यमा |
| स्वर्णरः | अंशः |
| ज्योतिषीमान् | भगः |
| विभासः | इन्द्रः |
| कश्यपः | विवस्वान् |

The rows correspond only to enumeration order; they are not asserted equivalences. The second list shares names with some Purāṇic solar lotuses, but this is not an identity of lists. Keep the eight Suns, seven Ādityas, eight Ādityas and twelve-Āditya schemes distinct by witness and context.

### 13.6 What positions are actually supported?

| Solar entity | Direct TA evidence | Candidate placement | Confidence |
|---|---|---|---|
| कश्यपः | Eighth; does not leave Mahāmeru; light source relation | Polar/axial region when compared with SS | Explicit Meru link; cross-text pole inference |
| भ्राजः | Named with Paṭara and Pataṅga at निहने | Lower group | Textually supported; reference plane unknown |
| पटरः | Same | Lower group | Same |
| पतङ्गः | Same | Lower group | Same |
| आरोगः | Named and has an abode | Intermediate / ordinarily visible Sun | Not established by root text |
| स्वर्णरः | Named and has an abode | Upper group | Not established by root text |
| ज्योतिषीमान् | Named and has an abode | Upper group | Not established by root text |
| विभासः | Named and has an abode | Upper group | Not established by root text |

A candidate 1 + 3 + 1 + 3 grouping, discussed earlier, is reproduced as a hypothesis only:

```text
          कश्यपः — महामेरुः (explicit relation)
                         │
     स्वर्णरः   ज्योतिषीमान्   विभासः
          proposed upper group (unverified)
                         │
          आरोगः — proposed intermediate
          reference plane not established
                         │
          भ्राजः   पटरः   पतङ्गः
           निहने — lower-region clause
```

A traditional commentary explains the ordinary Sun as Āroga and places the other three above a route to Meru, but commentary is excluded by the research protocol. Its existence is recorded only to explain why the tempting reconstruction cannot be promoted to a root-text finding. TA root text does not establish the 3+1+3+1 geometry. Neither a horizontal eight-petal diagram nor a seven-petal ring with a central Kaśyapa is literally stated in TA. The latter is only an analogy for the light-source relationship. No modern physical stars are assigned.

---

## १४. मेरुः, ध्रुवः, शिशुमारः and the polar solar day

### 14.1 सूर्यसिद्धान्त १२.३४–४४ — axis and terrestrial latitude

> भूगोलमध्यगो मेरुरुभयत्र विनिर्गतः ।

Translation: Meru goes through the middle of the terrestrial sphere and emerges on both sides (excerpt, 12.34). Verse 12.35 assigns deities above and asuras below. 12.37–42 establishes equatorial cities separated by quarters of the circumference, then places the Meru of the gods a quarter of a circumference north of them.

> ताभ्यश्चोत्तरगो मेरुस्तावानेव सुराश्रयः ।
>
> मेरोरुभयतो मध्ये ध्रुवतारे नभःस्थिते ।
>
> नवतिर्लम्बकांशास्तु मेरावक्षांशकास्तथा ।

Translation: north of them by the same amount is the Meru of the gods; on the two sides of Meru are the polar stars in the sky; at Meru the latitude and related elevation angle are ninety degrees (12.41, 43–44, relevant excerpts; full angle definitions should be consulted). This provides a geometrical north/south polar framework inside SS. [Chapter 12](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१२).

The terrestrial pole is a location on Earth, the celestial pole a direction of the extended rotational axis. The Siddhāntic Meru identification supports an **analogical cross-text polar reading** of TA's Mahāmeru; TA itself does not give 90° latitude or directly equate Kaśyapa with a star at the celestial pole.

### 14.2 Explicit polar-day verse — सूर्यसिद्धान्त १२.६७

> मेरौ मेषादिचक्रार्धे देवाः पश्यन्ति भास्करम् ।
> सकृदेवोदितं तद्वदसुराश्च तुलादिगम् ॥

Translation: at Meru, the gods see the Sun, risen once, throughout the half-circle beginning with Meṣa; similarly the asuras see it throughout the half beginning with Tulā. [Verse 12.67](https://surya-siddhanta.vidhyamitra.com/12/67/) (newly retrieved for this work).

This is direct evidence of the polar solar-day framework: one rising and half a solar circuit visible for each polar side. It complements the divine day/year rule in SS 1.13–14. The half-circles here follow the text's astronomical framework, including ayana correction where relevant; do not automatically equate Uttarāyaṇa (solstice-to-solstice northern motion) with Meṣa-to-Tulā (equinox-to-equinox northern declination). Both span approximately six months but start at different points. The polarity does not allocate the remaining Suns to specific orbital planes.

### 14.2.1 Polar geometry: numerical derivation within the reference frame

A quarter terrestrial circumference subtends 360°/4 = 90°. In the SS geometrical sphere with Earth radius 800 yojanas (1.59), D=1600; circumference using √10 is 1600√10 = 5,059.644 yojanas; equator-to-pole arc = 1,264.911 yojanas in that convention. Ordinary circular π gives 5,026.548 and 1,256.637 respectively, not independent sources. For a geometric sphere, sin h = sin φ sin δ + cos φ cos δ cos H; at φ=+90°, h=δ, at φ=−90°, h=−δ. Thus a Sun with positive declination stays above the ideal northern polar horizon and below the southern one through its daily rotation; the opposite holds for negative declination. At an equinox δ=0. In a uniform circular annual argument, each half-cycle is 180° or half a year; actual duration can differ from exactly 6 calendar months. This is an explanatory coordinate derivation consistent with SS 12.67, not a new textual verse or a physical identity of Kaśyapa. It cannot locate the four unresolved named Suns. The distinct seasonal-direction assignments in §14.7 remain separate.

### 14.3 Vāyu and Brahmāṇḍa — Kaśyapa in Śiśumāra

वायुपुराणम् ५२.९५, ९७–९९ (excerpts):

> पुच्छेऽग्निश्च महेन्द्रश्च मरीचिः कश्यपो ध्रुवः ।
> तारकाः शिशुमारश्च नास्तमेति चतुष्टयम् ॥
>
> ध्रुवेणाधिष्ठिताः सर्वे ध्रुवमेव प्रदक्षिणम् ।
>
> एक एव भ्रमत्येष मेरुपर्वतमूर्द्धनि ।

Working translation: Agni, Mahendra, Marīci/Kaśyapa and Dhruva are named in the tail; a set of four does not set. All under Dhruva's governance circumambulate Dhruva; he alone revolves above the summit of Meru. The numeral four and Marīci/Kaśyapa wording require careful segmentation; Brahmāṇḍa has the patronymic मारीचः कश्यपः in the earlier inspected reading. Preserve this variation rather than declaring five bodies and four stars simultaneously. [Vāyupurāṇa chapter 52](https://sa.wikisource.org/wiki/वायुपुराणम्/पूर्वार्धम्/अध्यायः_५२) (rechecked).

ब्रह्माण्डपुराणम् पूर्वभाग २३.१०४–१०८ (parallel, prior witness): `पुच्छेऽग्निश्च महेन्द्रश्च मारीचः कश्यपो ध्रुवः` and `एक एव भ्रमत्येष मेरुपर्वतमूर्धनि` locate the named polar group and Dhruva's motion above Meru. The two Purāṇas share material and are not independent observational confirmations. The Purāṇic Kaśyapa in a stellar configuration is not expressly declared identical with TA's eighth Sun.

### 14.4 भागवतम् ५.२३ — Dhruva and the coiled celestial form

> कश्यपेन धर्मेण च समकालयुग्भिः ।
>
> यस्य पुच्छाग्रेऽवाक्शिरसः कुण्डलीभूतदेहस्य ध्रुव उपकल्पितः ।

Translation: with Kaśyapa and Dharma, associated in the same time/period; at the tail tip of the downward-headed, coiled form, Dhruva is placed (5.23.1 and 5.23.5, excerpts). The Śiśumāra is a sacred representation of the celestial arrangement. Its layout includes a 28-nakṣatra scheme with Abhijit in the wider chapter, not the same 108-sector naming grid. [5.23](https://vedabase.io/en/library/sb/5/23/). Thus Kaśyapa and Dhruva are distinct named components here. No direct identification with modern stellar catalogues is authorized.

### 14.5 महाभारतम् — circumambulation of the fixed Meru

Earlier Āraṇyakaparvan Meru-description excerpt (verse numbering depends on recension):

> एनं त्वहरहर्मेरुं सूर्याचन्द्रमसौ ध्रुवम् ।
> प्रदक्षिणमुपावृत्य कुरुतः कुरुनन्दन ॥

Translation: day by day the Sun and Moon turn clockwise around this stable Meru. The adjective ध्रुवम् here describes Meru, not necessarily a separate deity. The passage supports the axial/revolving distinction; it does not identify the eight Suns. Exact chapter locator and variant readings require separate epic-witness collation.

### 14.6 विष्णुपुराणम् ६.३.२०–२१ — seven rays become Suns, above and below

> त एव रश्मयः सप्त जायन्ते सप्त भास्कराः ॥
> अधश्चोर्ध्वं च ते दीप्तास्ततः सप्त दिवाकराः ।
> दहन्त्यशेषं त्रैलोक्यं सपातालतलं द्विज ॥

Translation: those seven rays become seven Bhāskaras; blazing above and below, the seven Suns burn the three worlds including Pātāla. This concerns प्रलय, not a routine map of solar abodes. Vāyupurāṇa's dissolution description (earlier chapter 38, vv.143–148 in a particular two-part numbering) also distinguishes upward, downward, transverse and four directions of radiation. Preserve this contextual separation: neither description assigns TA's named three upper Suns. [Viṣṇupurāṇa 6.3](https://sa.wikisource.org/wiki/विष्णुपुराणम्/षष्ठांशः/अध्यायः_३).

### 14.7 Seasonal directions — the missing vertical dimension

तैत्तिरीयसंहिता ४.३.३.१–२ (excerpts from earlier comparison): `प्राची दिशां वसन्त ऋतूनाम्`, `दक्षिणा दिशां ग्रीष्म ऋतूनाम्`, `प्रतीची दिशां वर्षा ऋतूनाम्`, `उदीची दिशां शरद् ऋतूनाम्`, `ऊर्ध्वा दिशां हेमन्तशिशिरावृतूनाम्`. The original associates the four principal directions with spring, summer, rains and autumn, and the upward direction with winter and cold season together. Compare Atharvaveda 15.4, which distributes the six seasons across six directions including ध्रुवा (fixed/earthward) and ऊर्ध्वा (upward).

| Direction | TS 4.3.3 | AV 15.4 |
|---|---|---|
| प्राची | वसन्त | वसन्त |
| दक्षिणा | ग्रीष्म | ग्रीष्म |
| प्रतीची | वर्षा | वर्षा |
| उदीची | शरद् | शरद् |
| ध्रुवा / earthward | Not separately assigned in the quoted TS scheme | हेमन्त |
| ऊर्ध्वा | हेमन्त + शिशिर | शिशिर |

AV 15.6.1–5 excerpts: `स ध्रुवां दिशमनु व्यचलत्` with Earth and fire accompanying; `स ऊर्ध्वां दिशमनु व्यचलत्` with `सूर्यश्च चन्द्रश्च नक्षत्राणि` accompanying. These distinguish terrestrial and celestial directions; do not equate ध्रुवा here with the northern celestial star. Exact pāṭha and numbering inherited; further collation is required to freeze a diplomatic text. The Vedic seasonal explanation of multiplicity in TA 1.7.6 is explicit. Yet no one-to-one mapping of seasons to the eight named Suns is supplied by these two directional tables.

### 14.8 Coordinate frames and the research decision

| Domain | Reference frame | What can be mapped |
|---|---|---|
| SS Meru | Geographical axis and celestial poles | +90°, −90°, polar day/night |
| TA eight Suns | Mahāmeru, here/elsewhere, lower-region wording | Kaśyapa's special role, one named lower group |
| Vāyu/Brahmāṇḍa Śiśumāra | Celestial figure and Dhruva | Named polar association, not modern star IDs |
| TS/AV seasons | Directional ritual-cosmological scheme | Four horizontal plus vertical directions |
| Maitrī lotus | Space and eight directional petals | Four directions + four intermediate |
| Solar Purāṇic lotus | Ritual maṇḍala | Eight petal positions + centre |
| D9 | Ecliptic longitude map | Eight fixed angles continuously; four on discrete 108 grid |

The most defensible synthesis is axial/directional, not a forced equality of coordinates. The eight-Sun question now has substantially clearer constraints. **Do not freeze the exact positions of Āroga, Svarṇara, Jyotiṣīmān and Vibhāsa in ICRE without primary evidence.** The solar-petal mapping remains unestablished. The physical identity of Kaśyapa remains unestablished. The polar relation is stronger than a purely horizontal lotus analogy, but it is not direct astronomical identification across every text.

---

## १५. Evidence hierarchy, cross-dimensional synthesis and remaining work

### 15.1 Strongest exact relationships

| Relationship | Source status | What it does not prove |
|---|---|---|
| 108 × 40,000 = 4,320,000 | Explicit multiplier in महाभास्करीय 7.1 | Origin of all Hindu uses of 108 |
| 27 × 4 = 12 × 9 = 108 | Exact derivation from celestial division rules | Physical locations of 27 stars, or one bead per pāda |
| 10,800 muhūrtas | Explicit annual count and altar correspondence | Exact observed year = 360 days |
| 21,600 prāṇas and arcminutes | Explicit time/angle rules in SS and Aryabhata | Uniform biological breathing, uniform ecliptic rising |
| 21,600 ajapā repetitions | Explicit traditional count | Physical sound emitted in empty space |
| 108 × 10,000 = 1,080,000 | Derived mean angular recurrence | True planetary alignment; every yuga ends in conjunction |
| 4 × 27° = 108° | Conditional on ayana amplitude model | Net 108° precession or continuous 24,000-year prescription |
| 108 sacred names/beads/repetitions/texts | Explicit prescriptions and declarations | Independent audit of every declared list or one historical cause |
| 108 naming syllables | Conventional 27-sector grid; edited Aparājitapṛcchā declaration | All witnesses agree, or 112-entry Abhijit convention equals 108 |
| 8 fixed directions | Exact continuous D9 arithmetic | Ancient D9 lotus prescription |

The sacred number has multiple exact uses. 21,600 is a particularly strong cross-domain numerical bridge, but shared counts are not a demonstrated causal law. The five dimensions are an editorial research framework, not a classification attributed to a Sanskrit verse. The eight Suns and sound-in-space inquiries extend the cosmology and spatial dimensions without being artificially reduced to 108.

### 15.2 Open textual checks carried forward (V3 IDs retained)

| ID | Issue | Closure requirement |
|---|---|---|
| D02 | Mahābhāskarīya mean solar distance variants | Collate manuscripts, keep 459585/455985 separate |
| CL03 | Aparājitapṛcchā parenthesized 108 declaration | Inspect scan and apparatus, reconcile nothing silently |
| CL05 | Alleged 103/108 naming-table match | Identify both original sources and declared normalization |
| CL07 | Sāmba bead-count readings | Compare actual editions |
| CL12 | Ayana 600 reading and Soma compound | Manuscript/printed-page inspection; no fictitious 30-cycle witness |
| CL15 | Earliest attestation of the general pāda rule | Dated witness survey |
| CL16 | Mahābhārata Sūrya 108 names | Enumerate each recension under explicit segmentation |
| CL17 | Devībhāgavata 108 pīṭhas | Enumerate each witness, keep non-geographic loci |
| AX07 | Exact upper/intermediate solar placements | Root passage naming the corresponding Suns and reference plane |
| AX08 | Identity of Kaśyapa across TA and Śiśumāra | Explicit cross-identification, not matching name only |
| LP07 | Ancient lotus–navāṃśa derivation | Original rule connecting ninefold longitude with the directional lotus |
| ML05 | Original bead–pāda equation | Primary prescription explicitly assigning one bead per celestial step |
| LP08 | Directional solar name variants | Collate भर्ग/भग and repeated मित्र vs proposed substitute |
| SP03 | Full textual history of निहने and अमुत्र | Collate wording and grammatical context, establish reference frame |
| GEO04 | Romaka, Vaṭeśvara and Bhāskara II additional constants | Reopen exact witnesses, distinguish root from commentary |

The prior bounded negative findings are not proof of universal absence. Some issues above were re-opened because the user specifically requested further investigation. The ledger distinguishes a review closed as unsupported from a claim verified as true. A complete manuscript survey is not claimed.

### 15.3 ICRE implementation rules

- **ICRE Astro:** retain independent native constants and source profiles for each siddhānta; record mean motion, revolution count, śīghrocca, apsis, node and reference epoch separately. For ayana use a versioned conditional 600-cycle profile; do not conflate it with modern continuous precession.
- **ICRE Core:** keep calendrical time conventions distinct (sidereal day, sāvana day, solar year, schematic year, divine year); keep 108 pādas as equal ecliptic longitude sectors, not a fixed-star proximity metric. No mixing of Purāṇic and Siddhāntic distances.
- **ICRE Jyotisha:** implement pāda, rāśi, D9 and daśā rules with source references. Naming tables must be witness-specific, especially Abhijit/Śravaṇa. The nine-triangle and chord constructions are optional derived visualizations, not ancient prescriptions.
- **Validation only:** Swiss/Moshier, Lahiri/True Citrā where applicable; no Swiss production formula or modern physical-star identification in this work. Report backend and parameters. Never use modern accuracy to determine manuscript priority.
- **Cosmology:** store textual relations as a graph (named entity, source, clause, relation, qualifier, context) rather than forcing coordinates. For instance `कश्यप → महामेरु : न जहाति` is direct; `कश्यप → north polar region` is cross-text inference; `स्वर्णर → upper plane` is unverified.

### 15.3.1 गणनापरीक्षा — Calculation review and revision history

| Earlier incomplete item | Integrated location | Disposition |
|---|---|---|
| All sampled solar/lunar distances | §§7.5–7.6 and 2027 hourly CSV | Recomputed; 8,760 records |
| Apparent versus true positions | §7.6.2 | Recomputed in two modes |
| April monthly extrema and 147° separation | §§7.6.2–3 | Recomputed |
| All exact and equal-disc crossings | §§7.6.4–5 | Recomputed, hourly bracketing |
| Complete celestial orbit calculation | §1.3.1 | Exact input arithmetic; source qualifications retained |
| Mean-system deviation and inverse calculations | §7.2.1 | All systems with available constants; Romaka absolute measures unavailable |
| Purāṇic 108 targets | §7.4.1 | Explicitly counterfactual |
| Apsis, node, recurrence and both epoch phases | §§8.2.1, 8.3.1 | Recomputed exactly |
| 24,000-year fractional revolutions and ayana | §8.5 | Recomputed; 600 reading conditional |
| Eightfold D9 geometry | §9.2.1 | Continuous and discrete distinction |
| All 108 lunar interval calculations | §9.6 | Recomputed; 109 boundary roots |
| Breath and polar numerical derivations | §§10.1.1, 14.2.1 | Integrated; frames distinguished |
| Raw data and runnable program | Chapter links and repository `data/`, `code/` | Included and executed |

Version 5 is a calculation expansion of the exact Version 4 source, not an independent manuscript collation. All 91 earlier ledger entries are retained. New calculation records track mathematical closure separately from textual status. Explicit differences from earlier conversation: timestamp rounding now uses nearest second; the native linear 3438 value and ordinary π values are not treated as independent; literal-line recurrence is distinguished from same-ray recurrence; the full inverse calculation does not fabricate values for Romaka. The earlier Sanskrit quotations are preserved, including open variants, not silently replaced. No new original textual source has been asserted in this revision. Historical origin of 108, exact eight-Sun placements, and the manuscript questions in §15.2 remain unproved.

### 15.4 Final research conclusion

The original Sanskrit corpus gives well-attested intentional uses of 108 in particular astronomical and sacred computations, a precise common angular grid, conventional measures of cosmic time, breath and sound, and rich directional and axial solar cosmology. It does not yet supply a single original verse unifying all these relationships or establishing the sacred number from an exact mean Sun/Moon distance ratio. The mapping of eight Vedic Suns to eight compass petals is not demonstrated. Kaśyapa's unique relationship with Mahāmeru and with the other seven Suns is explicit; the more detailed polar and vertical reconstructions remain hypotheses. This is a stronger, testable conclusion than either dismissing the correspondences or harmonizing all the texts into one physical model.

**Editorial note:** Parts I–V preserve the earlier source companion, with corrections or qualifications in the extended audit. Later sections consolidate the conversation, add recalculated numerical tables, and recheck selected original digital witnesses. Quotations labeled inherited remain leads until their exact editions are independently reopened; chapter numbering varies. Original Sanskrit is in Devanagari without IAST, followed by English working translations and explanations. The file is intentionally text-first, suitable for a Git repository. No commentaries are used to establish claims; source editions containing commentary are admitted only for their separately identifiable root text. This is a comprehensive research record of the conversation, not a new exhaustive manuscript-critical edition.
