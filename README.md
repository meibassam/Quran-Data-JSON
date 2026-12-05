# 📖 Quran JSON: 286 Tafsirs + 87 Translations in 62 Languages | القرآن الكريم JSON: تفاسير وترجمات معاني

[![Tafsirs](https://img.shields.io/badge/Tafsirs-286-orange.svg)](./tafsir/) [![Translations](https://img.shields.io/badge/Translations-87-blue.svg)](./translation/) [![Languages](https://img.shields.io/badge/Languages-62-success.svg)](#-languages--اللغات) [![Ayahs](https://img.shields.io/badge/Ayahs-6236-success.svg)](#) [![Format](https://img.shields.io/badge/Format-JSON-lightgrey.svg)](#)

أكبر مجموعة مفتوحة لبيانات القرآن الكريم بصيغة **JSON**: **286 تفسيرا** و**87 ترجمة لمعاني القرآن** بـ **62 لغة**، لكل الآيات الـ 6236 في السور الـ 114، مع تقسيم موضوعي لآيات القرآن. جاهزة لتطبيقات الجوال، ومواقع الويب، والخوادم (Node.js وPython وغيرها)، ومشاريع الذكاء الاصطناعي ومعالجة اللغة.

The largest open **Quran JSON** dataset on GitHub: **286 tafsirs (Quran commentaries / tafseer)** and **87 Quran translations** in **62 languages**, covering all 6,236 ayahs (verses) of the 114 surahs (chapters), plus a topical division of the Quran. Free to use in Quran apps, websites, REST APIs, chatbots, RAG pipelines and NLP / AI datasets. No API key, no database: just JSON files you can fetch directly.

---

## 📦 Contents | المحتويات

| Folder | المحتوى | Content |
|---|---|---|
| [`tafsir/`](./tafsir/) | 286 تفسيرا بـ 34 لغة، ملف لكل سورة | 286 tafsirs in 34 languages, one file per surah |
| [`translation/`](./translation/) | 87 ترجمة لمعاني القرآن بـ 61 لغة، ملف لكل ترجمة | 87 Quran translations in 61 languages, one file per translation |
| [`quran-with-8-tafsirs/`](./quran-with-8-tafsirs/) | بيانات القرآن الكريم كاملًا (114 سورة، 6236 آية) مع 8 تفاسير معتمدة، مهيأة ومنسقة بصيغة JSON لتكون جاهزة للاستخدام المباشر في تطبيقات الجوال، ومواقع الويب، وتطبيقات الخوادم (مثل Node.js) ومشاريع الذكاء الاصطناعي | Full Arabic Quran text with 8 classic Arabic tafsirs, one file per surah |
| [`topical-division/`](./topical-division/) | التقسيم الموضوعي: 1231 موضوعا تغطي كل الآيات، بلونين عام وتفصيلي | Topical division: 1,231 topics covering every ayah, with colour categories |

## 🚀 Quick start | البداية السريعة

No need to clone the whole repository. Fetch only the file you need:

```js
// تفسير ابن كثير لسورة البقرة | Tafsir Ibn Kathir, Surah Al-Baqarah
const tafsir = await (await fetch("https://raw.githubusercontent.com/meibassam/Quran-Data-JSON/main/tafsir/ar/ibn-kathir/002.json")).json();
console.log(tafsir.ayahs["255"]); // آية الكرسي | Ayat al-Kursi

// English translation (QuranEnc: english_saheeh)
const en = await (await fetch("https://raw.githubusercontent.com/meibassam/Quran-Data-JSON/main/translation/en/english_saheeh.json")).json();
console.log(en.ayahs["1:1"]);
```

```python
import requests
BASE = "https://raw.githubusercontent.com/meibassam/Quran-Data-JSON/main"
tafsirs = requests.get(f"{BASE}/tafsir/index.json").json()          # all tafsirs
translations = requests.get(f"{BASE}/translation/index.json").json() # all translations
surah = requests.get(f"{BASE}/quran-with-8-tafsirs/001_al-fatiha.json").json()
```

## 🧩 Data format | شكل البيانات

**`tafsir/<lang>/<tafsir-id>/<NNN>.json`**: one surah of one tafsir (`NNN` = surah number, `001`..`114`). Ayah keys are ayah numbers. Some tafsirs explain a group of ayahs together; the text then sits under the first ayah of the group.

```json
{"tafsir":"تفسير ابن كثير","author":"تفسير ابن كثير","language":"ar","surah":1,"ayahs":{"1":"...","2":"..."}}
```

**`translation/<lang>/<translation-id>.json`**: a full translation. Keys are `surah:ayah`; `notes` holds the translator footnotes when present.

```json
{"meta":{"source":"QuranEnc","title":"English Translation - Noor International Center","language":"en"},"ayahs":{"1:1":"In the name of Allah, ..."},"notes":{}}
```

**`quran-with-8-tafsirs/NNN_surah-name.json`**: Arabic ayah text with 8 tafsirs: التفسير الميسر، تفسير السعدي، تفسير ابن كثير، الوسيط لطنطاوي، تفسير البغوي، تفسير القرطبي، تفسير الطبري، تفسير الجلالين.

```json
{"surah":"الفاتحة","number":1,"ayahs":[{"ayah_number":1,"text":"بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ","tafsir":[{"type":"التفسير الميسر","text":"..."}]}]}
```

Ayah numbering follows the standard Madani mushaf (6,236 ayahs). The indexes [`tafsir/index.json`](./tafsir/index.json) and [`translation/index.json`](./translation/index.json) list every item with its language, name, ayah count and path.

## 🌍 Languages | اللغات

| Language | Native | العربية | Tafsirs | Translations |
|---|---|---|---|---|
| Arabic Quran (`ar`) | العربية | القرآن بالعربية | [118](./tafsir/ar/) | – |
| English Quran (`en`) | English | القرآن بالإنجليزية | [26](./tafsir/en/) | [3](./translation/en/) |
| Afar Quran (`aa`) | Qafaraf | القرآن بالعفرية | – | [1](./translation/aa/) |
| Akan (Asante) Quran (`ak`) | Akan | القرآن بالأكانية | – | [1](./translation/ak/) |
| Albanian Quran (`sq`) | Shqip | القرآن بالألبانية | [2](./tafsir/sq/) | [2](./translation/sq/) |
| Amharic Quran (`am`) | አማርኛ | القرآن بالأمهرية | – | [2](./translation/am/) |
| Assamese Quran (`as`) | অসমীয়া | القرآن بالأسامية | [2](./tafsir/as/) | [1](./translation/as/) |
| Azerbaijani Quran (`az`) | Azərbaycanca | القرآن بالأذرية | [2](./tafsir/az/) | [1](./translation/az/) |
| Bengali (Bangla) Quran (`bn`) | বাংলা | القرآن بالبنغالية | [11](./tafsir/bn/) | [1](./translation/bn/) |
| Bosnian Quran (`bs`) | Bosanski | القرآن بالبوسنية | [2](./tafsir/bs/) | [2](./translation/bs/) |
| Cebuano Quran (`ceb`) | Cebuano | القرآن بالسيبوانية | – | [1](./translation/ceb/) |
| Chinese Quran (`zh`) | 中文 | القرآن بالصينية | [1](./tafsir/zh/) | [2](./translation/zh/) |
| Croatian Quran (`hr`) | Hrvatski | القرآن بالكرواتية | – | [1](./translation/hr/) |
| Dutch Quran (`nl`) | Nederlands | القرآن بالهولندية | – | [1](./translation/nl/) |
| French Quran (`fr`) | Français | القرآن بالفرنسية | [2](./tafsir/fr/) | [2](./translation/fr/) |
| Fula (Fulani) Quran (`ff`) | Fulfulde | القرآن بالفولانية | [2](./tafsir/ff/) | [1](./translation/ff/) |
| Georgian Quran (`ka`) | ქართული | القرآن بالجورجية | – | [1](./translation/ka/) |
| German Quran (`de`) | Deutsch | القرآن بالألمانية | [1](./tafsir/de/) | [2](./translation/de/) |
| Gujarati Quran (`gu`) | ગુજરાતી | القرآن بالغوجاراتية | – | [1](./translation/gu/) |
| Hausa Quran (`ha`) | Hausa | القرآن بالهوسا | – | [1](./translation/ha/) |
| Hindi Quran (`hi`) | हिन्दी | القرآن بالهندية | [2](./tafsir/hi/) | [1](./translation/hi/) |
| Indonesian Quran (`id`) | Bahasa Indonesia | القرآن بالإندونيسية | [16](./tafsir/id/) | [3](./translation/id/) |
| Italian Quran (`it`) | Italiano | القرآن بالإيطالية | [2](./tafsir/it/) | [1](./translation/it/) |
| Japanese Quran (`ja`) | 日本語 | القرآن باليابانية | [2](./tafsir/ja/) | [1](./translation/ja/) |
| Kannada Quran (`kn`) | ಕನ್ನಡ | القرآن بالكنادية | – | [1](./translation/kn/) |
| Khmer (Cambodian) Quran (`km`) | ខ្មែរ | القرآن بالخميرية | [2](./tafsir/km/) | [2](./translation/km/) |
| Kinyarwanda Quran (`rw`) | Ikinyarwanda | القرآن بالكينيارواندية | – | [1](./translation/rw/) |
| Kirundi Quran (`rn`) | Ikirundi | القرآن بالكيروندية | – | [1](./translation/rn/) |
| Kurdish Quran (`ku`) | Kurdî / کوردی | القرآن بالكردية | [4](./tafsir/ku/) | [1](./translation/ku/) |
| Kyrgyz Quran (`ky`) | Кыргызча | القرآن بالقيرغيزية | [2](./tafsir/ky/) | [1](./translation/ky/) |
| Lingala Quran (`ln`) | Lingála | القرآن باللينغالا | – | [1](./translation/ln/) |
| Lithuanian Quran (`lt`) | Lietuvių | القرآن بالليتوانية | – | [1](./translation/lt/) |
| Macedonian Quran (`mk`) | Македонски | القرآن بالمقدونية | – | [1](./translation/mk/) |
| Maguindanao Quran (`mdh`) | Maguindanaon | القرآن بالماجنداناوية | – | [1](./translation/mdh/) |
| Malay Quran (`ms`) | Bahasa Melayu | القرآن بالملايوية | – | [1](./translation/ms/) |
| Malayalam Quran (`ml`) | മലയാളം | القرآن بالمليبارية | [2](./tafsir/ml/) | [1](./translation/ml/) |
| Mossi (Mooré) Quran (`mos`) | Mooré | القرآن بالموسية | – | [1](./translation/mos/) |
| N'Ko Quran (`nqo`) | ߒߞߏ | القرآن بالنكو | – | [1](./translation/nqo/) |
| Oromo Quran (`om`) | Afaan Oromoo | القرآن بالأورومية | – | [2](./translation/om/) |
| Pashto Quran (`ps`) | پښتو | القرآن بالبشتو | [2](./tafsir/ps/) | [1](./translation/ps/) |
| Persian (Farsi) Quran (`fa`) | فارسی | القرآن بالفارسية | [4](./tafsir/fa/) | [1](./translation/fa/) |
| Portuguese Quran (`pt`) | Português | القرآن بالبرتغالية | – | [1](./translation/pt/) |
| Punjabi Quran (`pa`) | ਪੰਜਾਬੀ | القرآن بالبنجابية | – | [1](./translation/pa/) |
| Romanian Quran (`ro`) | Română | القرآن بالرومانية | – | [1](./translation/ro/) |
| Russian Quran (`ru`) | Русский | القرآن بالروسية | [7](./tafsir/ru/) | [7](./translation/ru/) |
| Serbian Quran (`sr`) | Srpski | القرآن بالصربية | [2](./tafsir/sr/) | [1](./translation/sr/) |
| Sinhala Quran (`si`) | සිංහල | القرآن بالسنهالية | [2](./tafsir/si/) | [1](./translation/si/) |
| Somali Quran (`so`) | Soomaali | القرآن بالصومالية | – | [1](./translation/so/) |
| Spanish Quran (`es`) | Español | القرآن بالإسبانية | [14](./tafsir/es/) | [3](./translation/es/) |
| Swahili Quran (`sw`) | Kiswahili | القرآن بالسواحيلية | – | [2](./translation/sw/) |
| Swedish Quran (`sv`) | Svenska | القرآن بالسويدية | – | [1](./translation/sv/) |
| Tagalog (Filipino) Quran (`tl`) | Tagalog | القرآن بالتاغالوغية | [2](./tafsir/tl/) | [1](./translation/tl/) |
| Tajik Quran (`tg`) | Тоҷикӣ | القرآن بالطاجيكية | – | [1](./translation/tg/) |
| Tamil Quran (`ta`) | தமிழ் | القرآن بالتاميلية | [2](./tafsir/ta/) | [3](./translation/ta/) |
| Telugu Quran (`te`) | తెలుగు | القرآن بالتيلوغوية | [2](./tafsir/te/) | [1](./translation/te/) |
| Thai Quran (`th`) | ไทย | القرآن بالتايلاندية | [2](./tafsir/th/) | [1](./translation/th/) |
| Turkish Quran (`tr`) | Türkçe | القرآن بالتركية | [16](./tafsir/tr/) | [3](./translation/tr/) |
| Urdu Quran (`ur`) | اردو | القرآن بالأردية | [24](./tafsir/ur/) | [1](./translation/ur/) |
| Uyghur Quran (`ug`) | ئۇيغۇرچە | القرآن بالأويغورية | [2](./tafsir/ug/) | [1](./translation/ug/) |
| Uzbek Quran (`uz`) | O'zbekcha | القرآن بالأوزبكية | [2](./tafsir/uz/) | [2](./translation/uz/) |
| Vietnamese Quran (`vi`) | Tiếng Việt | القرآن بالفيتنامية | [2](./tafsir/vi/) | [1](./translation/vi/) |
| Yoruba Quran (`yo`) | Yorùbá | القرآن باليوروبا | – | [1](./translation/yo/) |

## 📚 Full list | القائمة الكاملة

<details><summary><b>Arabic</b> · العربية · العربية (118)</summary>

- tafsir: `abu-bakr-jabir-al-jazairi` (Abu Bakr Jabir Al-Jazairi)
- tafsir: `adwa-al-bayan` (Adwa' Al-Bayan)
- tafsir: `al-bahr-al-muhit` (Al-Bahr Al-Muhit)
- tafsir: `al-basit` (Al-Basit)
- tafsir: `al-dur-al-masun-lil-samin-al-halabi` (Al Dur Al Masun Lil Samin Al Halabi)
- tafsir: `al-durr-al-manthur` (Al-Durr Al-Manthur)
- tafsir: `al-i-rab-al-muyassar` (Iraab Al-Muyassar)
- tafsir: `al-jadwal-fi-i-rab-al-quran` (Al Jadwal fi I'rab Al Quran)
- tafsir: `al-kashshaf-al-zamakhshari` (Al-Kashshaf Al-Zamakhshari)
- tafsir: `al-lubab-fi-ulum-al-kitab` (Al Lubab fi Ulum Al Kitab)
- tafsir: `al-muharrar-al-wajiz-ibn-atiyyah` (Al-Muharrar Al-Wajiz Ibn Atiyyah)
- tafsir: `al-muyassar-fi-al-gharib` (Al-Muyassar fi Al-Gharib)
- tafsir: `al-nashr-li-ibn-al-jazari` (Al Nashr li Ibn Al Jazari)
- tafsir: `al-qira-at-al-mawsoo-ah-al-qur-aniyyah` (Al Qira'at Al Mawsoo'ah Al Qur'aniyyah)
- tafsir: `al-wajiz-wahidi` (Al-Wajiz Wahidi)
- tafsir: `alrab-al-quran-li-da-as` (Alrab Al-Quran li-Da'as)
- tafsir: `ar-tafseer-al-qurtubi` (Tafseer Al Qurtubi)
- tafsir: `ar-tafseer-al-saddi` (Tafseer Al Saadi - Arabic)
- tafsir: `ar-tafseer-tahrir-al-tanwir` (Tafsir al-Tahrir wa al-Tanwir)
- tafsir: `ar-tafseer-tanwir-al-miqbas` (Tafseer Tanwir al-Miqbas)
- tafsir: `ar-tafsir-al-baghawi` (Tafseer Al-Baghawi)
- tafsir: `ar-tafsir-al-jalalayn` (Tafsir Jalalayn)
- tafsir: `ar-tafsir-al-jami-al-wajiz` (Tafsir Al-Jami' Al-Wajiz)
- tafsir: `ar-tafsir-al-mukhtasar` (Arabic Al-Mukhtasar in interpreting the Noble Quran)
- tafsir: `ar-tafsir-al-tabari` (Tafsir al-Tabari)
- tafsir: `ar-tafsir-al-tha-alibi` (Tafsir Al-Tha'alibi)
- tafsir: `ar-tafsir-al-tha-alibi-527` (Tafsir Al-Tha'alibi)
- tafsir: `ar-tafsir-al-wasit` (Tafsir Al Wasit)
- tafsir: `ar-tafsir-as-saadi` (Tafsir As-Saadi)
- tafsir: `ar-tafsir-ibn-kathir` (Tafsir Ibn Kathir)
- tafsir: `ar-tafsir-muyassar` (Tafsir Muyassar)
- tafsir: `asseraj-fi-bayan-gharib-alquran` (Asseraj fi Bayan Gharib AlQuran)
- tafsir: `ayah-dependency-graphs` (Ayah Dependency Graphs)
- tafsir: `baghawi` (تفسير البغوي)
- tafsir: `fath-al-bayan-li-al-qanuji` (Fath Al-Bayan li Al-Qanuji)
- tafsir: `fath-al-qadir-al-shawkani` (Fath Al-Qadir Al-Shawkani)
- tafsir: `i-rab-al-quran-li-al-darwish` (I'rab Al Quran li Al Darwish)
- tafsir: `ibn-kathir` (تفسير ابن كثير)
- tafsir: `jalalayn` (تفسير الجلالين)
- tafsir: `jamia-al-bayan-aliji` (Jamia Al-Bayan AlIji)
- tafsir: `mahasin-al-ta-wil-al-qasimi` (Mahasin Al-Ta'wil Al-Qasimi)
- tafsir: `mawsoo-at-al-tafsir-al-ma-thoor` (Mawsoo'at Al-Tafsir Al-Ma'thoor)
- tafsir: `muyassar` (التفسير الميسر)
- tafsir: `nazam-al-durar-al-biqa-i` (Nazam Al-Durar Al-Biqa'i)
- tafsir: `quranhub-ar.abisuaood` (تفسير أبي السعود)
- tafsir: `quranhub-ar.adwabayan` (أضواء البيان)
- tafsir: `quranhub-ar.alusi` (تفسير الألوسي)
- tafsir: `quranhub-ar.asseraj` (السراج في بيان غريب القرآن)
- tafsir: `quranhub-ar.baghawi` (تفسير البغوي)
- tafsir: `quranhub-ar.bahrmuhit` (البحر المحيط)
- tafsir: `quranhub-ar.basit` (البسيط)
- tafsir: `quranhub-ar.biqai` (نظم الدرر للبقاعي)
- tafsir: `quranhub-ar.daas` (إعراب القرآن لدعاس)
- tafsir: `quranhub-ar.durmasun` (الدر المصون للسمين الحلبي)
- tafsir: `quranhub-ar.ibnabihatim` (تفسير ابن أبي حاتم)
- tafsir: `quranhub-ar.ibnabizamanin` (تفسير ابن أبي زمنين)
- tafsir: `quranhub-ar.ibnashur` (تفسير ابن عاشور)
- tafsir: `quranhub-ar.ibnatiyyah` (المحرر الوجيز لابن عطية)
- tafsir: `quranhub-ar.ibnjawzi` (تفسير ابن الجوزي)
- tafsir: `quranhub-ar.ibnjuzay` (تفسير ابن جزي)
- tafsir: `quranhub-ar.ibnkathir` (تفسير ابن كثير)
- tafsir: `quranhub-ar.iji` (جامع البيان للإيجي)
- tafsir: `quranhub-ar.iraabmuyassar` (الإعراب الميسر)
- tafsir: `quranhub-ar.irabdarwish` (إعراب القرآن للدرويش)
- tafsir: `quranhub-ar.jadwal` (الجدول في إعراب القرآن)
- tafsir: `quranhub-ar.jalalayn` (تفسير الجلالين)
- tafsir: `quranhub-ar.jazairy` (أيسر التفاسير لكلام العلي الكبير)
- tafsir: `quranhub-ar.lubab` (اللباب في علوم الكتاب)
- tafsir: `quranhub-ar.maani` (معاني الكلمات)
- tafsir: `quranhub-ar.makhi` (تفسير المكي)
- tafsir: `quranhub-ar.mathoor` (موسوعة التفسير المأثور)
- tafsir: `quranhub-ar.mawardi` (تفسير الماوردي)
- tafsir: `quranhub-ar.mukhtasar` (المختصر في التفسير)
- tafsir: `quranhub-ar.muyassar` (التفسير الميسر المجمع)
- tafsir: `quranhub-ar.muyassarghareeb` (الميسر في الغريب)
- tafsir: `quranhub-ar.nasafi` (تفسير النسفي)
- tafsir: `quranhub-ar.nashrijazari` (النشر لابن الجزري)
- tafsir: `quranhub-ar.osaimi` (تفسير الفاتحة للشيخ صالح العصيمي)
- tafsir: `quranhub-ar.qanuji` (فتح البيان للقنوجي)
- tafsir: `quranhub-ar.qasimi` (محاسن التأويل للقاسمي)
- tafsir: `quranhub-ar.qatayba` (غريب القرآن لابن قتيبة)
- tafsir: `quranhub-ar.qiraat` (القراءات الموسوعة القرآنية)
- tafsir: `quranhub-ar.qurtubi` (تفسير القرطبي)
- tafsir: `quranhub-ar.razi` (تفسير الرازي)
- tafsir: `quranhub-ar.sabouni` (مختصر تفسير ابن كثير)
- tafsir: `quranhub-ar.saddi` (تفسير السعدي)
- tafsir: `quranhub-ar.samani` (تفسير السمعاني)
- tafsir: `quranhub-ar.samarqandi` (تفسير السمرقندي)
- tafsir: `quranhub-ar.shawkani` (تفسير فتح القدير للشوكاني)
- tafsir: `quranhub-ar.suyuti` (الدر المنثور في التفسير بالمأثور)
- tafsir: `quranhub-ar.tabari` (تفسير الطبري)
- tafsir: `quranhub-ar.tadabbur` (تدبر وعمل)
- tafsir: `quranhub-ar.tahlilkalimat` (تحليل كلمات القرآن)
- tafsir: `quranhub-ar.tanwiralmiqbas` (تنوير المقباس من تفسير بن عباس)
- tafsir: `quranhub-ar.thaalibi` (تفسير الثعالبي)
- tafsir: `quranhub-ar.wasit` (التفسير الوسيط)
- tafsir: `quranhub-ar.zamakhshari` (الكشاف للزمخشري)
- tafsir: `qurtubi` (تفسير القرطبي)
- tafsir: `saadi` (تفسير السعدي)
- tafsir: `tabari` (تفسير الطبري)
- tafsir: `tadabbur-wa-amal` (Tadabbur wa 'Amal)
- tafsir: `tafsir-abi-al-su-ood` (Tafsir Abi Al-Suaood)
- tafsir: `tafsir-al-alusi` (Tafsir Al-Alusi)
- tafsir: `tafsir-al-baydawi` (Tafsir Al-Baydawi)
- tafsir: `tafsir-al-mawardi` (Tafsir Al-Mawardi)
- tafsir: `tafsir-al-nasafi` (Tafsir Al-Nasafi)
- tafsir: `tafsir-al-razi` (Tafsir Al-Razi)
- tafsir: `tafsir-al-sam-ani` (Tafsir Al-Sam'ani)
- tafsir: `tafsir-al-samarqandi` (Tafsir Al-Samarqandi)
- tafsir: `tafsir-ibn-abi-hatim` (Tafsir Ibn Abi Hatim)
- tafsir: `tafsir-ibn-abi-zamanin` (Tafsir Ibn Abi Zamanin)
- tafsir: `tafsir-ibn-al-jawzi` (Tafsir Ibn Al-Jawzi)
- tafsir: `tafsir-ibn-al-qayyim` (Tafsir Ibn Al-Qayyim)
- tafsir: `tafsir-ibn-juzay` (Tafsir Ibn Juzay)
- tafsir: `tafsir-ibn-uthaymeen` (Tafsir Ibn Uthaymeen)
- tafsir: `tafsir-makhi` (Tafsir Makhi)
- tafsir: `tahlil-kalimat-al-qur-an` (Tahlil Kalimat al-Qur'an)
- tafsir: `wasit-tantawi` (تفسير الوسيط لطنطاوي)

</details>

<details><summary><b>English</b> · English · الإنجليزية (29)</summary>

- tafsir: `en-al-jalalayn` (Al-Jalalayn)
- tafsir: `en-al-qushairi-tafsir` (Al Qushairi Tafsir)
- tafsir: `en-kashani-tafsir` (Kashani Tafsir)
- tafsir: `en-tafisr-ibn-kathir` (Tafsir Ibn Kathir)
- tafsir: `en-tafsir-al-mukhtasar` (English Al-Mukhtasar)
- tafsir: `en-tafsir-al-tustari` (Tafsir al-Tustari)
- tafsir: `en-tafsir-ibn-abbas` (Tanwîr al-Miqbâs min Tafsîr Ibn ‘Abbâs)
- tafsir: `en-tafsir-maarif-ul-quran` (Maarif-ul-Quran)
- tafsir: `en-tazkirul-quran` (Tazkirul Quran(Maulana Wahiduddin Khan))
- tafsir: `quranhub-en.baghawi` (تفسير البغوي)
- tafsir: `quranhub-en.ibnkathir` (تفسير ابن كثير)
- tafsir: `quranhub-en.jalalayn` (تفسير الجلالين)
- tafsir: `quranhub-en.maarifulquran` (معارف القرآن)
- tafsir: `quranhub-en.mukhtasar` (المختصر في التفسير)
- tafsir: `quranhub-en.muyassar` (التفسير الميسر المجمع)
- tafsir: `quranhub-en.muyassarghareeb` (الميسر في الغريب)
- tafsir: `quranhub-en.osaimi` (تفسير الفاتحة للشيخ صالح العصيمي)
- tafsir: `quranhub-en.qatayba` (غريب القرآن لابن قتيبة)
- tafsir: `quranhub-en.qurtubi` (تفسير القرطبي)
- tafsir: `quranhub-en.saddi` (تفسير السعدي)
- tafsir: `quranhub-en.tabari` (تفسير الطبري)
- tafsir: `quranhub-en.tanwiralmiqbas` (تنوير المقباس من تفسير بن عباس)
- tafsir: `quranhub-en.tazkirulquran` (تذكرة القرآن)
- tafsir: `quranhub-en.wasit` (التفسير الوسيط)
- tafsir: `tafsir-al-jalalayn` (Tafsir Al Jalalayn - English)
- tafsir: `tazkirul-quran-en` (Tazkirul Quran(Maulana Wahiduddin Khan))
- translation: `english_hilali_khan` (English Translation - Hilali and Khan)
- translation: `english_rwwad` (English Translation - Rowwad Translation Center)
- translation: `english_saheeh` (English Translation - Noor International Center)

</details>

<details><summary><b>Afar</b> · Qafaraf · العفرية (1)</summary>

- translation: `afar_hamza` (Afar Translation - Mahmoud Abdulqader Hamza)

</details>

<details><summary><b>Akan (Asante)</b> · Akan · الأكانية (1)</summary>

- translation: `asante_harun` (Akan Translation (Asante) - Harun Ismail)

</details>

<details><summary><b>Albanian</b> · Shqip · الألبانية (4)</summary>

- tafsir: `quranhub-sq.saddi` (تفسير السعدي)
- tafsir: `sq-saadi` (Tafsir As-Saadi)
- translation: `albanian_nahi` (Albanian Translation - Hassan Nahi)
- translation: `albanian_rwwad` (Albanian Translation - Rowwad Translation Center)

</details>

<details><summary><b>Amharic</b> · አማርኛ · الأمهرية (2)</summary>

- translation: `amharic_sadiq` (Amharic Translation - Muhammad Sadiq)
- translation: `amharic_zain` (Amharic Translation - Africa Academy)

</details>

<details><summary><b>Assamese</b> · অসমীয়া · الأسامية (3)</summary>

- tafsir: `assamese-mokhtasar` (Assamese Abridged Explanation of the Quran)
- tafsir: `quranhub-as.mukhtasar` (المختصر في التفسير)
- translation: `assamese_rafeeq` (Assamese Translation - Rafiqul Islam Habibur-Rahman)

</details>

<details><summary><b>Azerbaijani</b> · Azərbaycanca · الأذرية (3)</summary>

- tafsir: `azeri-mokhtasar` (Azeri Mokhtasar)
- tafsir: `quranhub-az.mukhtasar` (المختصر في التفسير)
- translation: `azeri_musayev` (Azerbaijani Translation - Ali Khan Musayev)

</details>

<details><summary><b>Bengali (Bangla)</b> · বাংলা · البنغالية (12)</summary>

- tafsir: `bengali-mokhtasar` (Bengali Abridged Explanation of the Quran)
- tafsir: `bn-tafisr-fathul-majid` (Tafsir Fathul Majid)
- tafsir: `bn-tafseer-ibn-e-kaseer` (Tafseer ibn Kathir)
- tafsir: `bn-tafsir-abu-bakr-zakaria` (Tafsir Abu Bakr Zakaria)
- tafsir: `bn-tafsir-ahsanul-bayaan` (Tafsir Ahsanul Bayaan)
- tafsir: `quranhub-bn.abubakrzakaria` (تفسير أبو بكر زكريا)
- tafsir: `quranhub-bn.ahsanulbayaan` (أحسن البيان)
- tafsir: `quranhub-bn.fathulmajid` (فتح المجيد)
- tafsir: `quranhub-bn.ibnkathir` (تفسير ابن كثير)
- tafsir: `quranhub-bn.mukhtasar` (المختصر في التفسير)
- tafsir: `tafisr-fathul-majid-bn` (Tafsir Fathul Majid)
- translation: `bengali_rwwad` (Bengali Translation - Rowwad Translation Center)

</details>

<details><summary><b>Bosnian</b> · Bosanski · البوسنية (4)</summary>

- tafsir: `bosnian-mokhtasar` (Bosnian Abridged Explanation of the Quran)
- tafsir: `quranhub-bs.mukhtasar` (المختصر في التفسير)
- translation: `bosnian_mihanovich` (Bosnian Translation - Muhammad Mahanovic)
- translation: `bosnian_rwwad` (Bosnian Translation - Rowwad Translation Centre)

</details>

<details><summary><b>Cebuano</b> · Cebuano · السيبوانية (1)</summary>

- translation: `bisayan_rwwad` (Filipino Translation (Bisayan) - Rowwad Translation Center)

</details>

<details><summary><b>Chinese</b> · 中文 · الصينية (3)</summary>

- tafsir: `chinese-mokhtasar` (Chinese Abridged Explanation of the Quran)
- translation: `chinese_makin` (Chinese Translation - Muhammad Makeen)
- translation: `chinese_suliman` (Chinese Translation - Muhammad Suleiman)

</details>

<details><summary><b>Croatian</b> · Hrvatski · الكرواتية (1)</summary>

- translation: `croatian_rwwad` (Croatian Translation - Rowwad Translation Center)

</details>

<details><summary><b>Dutch</b> · Nederlands · الهولندية (1)</summary>

- translation: `dutch_center` (Dutch Translation - Rowwad Translation Center)

</details>

<details><summary><b>French</b> · Français · الفرنسية (4)</summary>

- tafsir: `french-mokhtasar` (French Abridged Explanation of the Quran)
- tafsir: `quranhub-fr.mukhtasar` (المختصر في التفسير)
- translation: `french_montada` (French translation - Noor International Center)
- translation: `french_rashid` (French Translation - Rachid Maach)

</details>

<details><summary><b>Fula (Fulani)</b> · Fulfulde · الفولانية (3)</summary>

- tafsir: `fulani-mokhtasar` (Fulani Mokhtasar)
- tafsir: `quranhub-ff.mukhtasar` (المختصر في التفسير)
- translation: `fulani_rwwad` (Fulani Translation - Rowwad Translation Center)

</details>

<details><summary><b>Georgian</b> · ქართული · الجورجية (1)</summary>

- translation: `georgian_rwwad` (Georgian Translation)

</details>

<details><summary><b>German</b> · Deutsch · الألمانية (3)</summary>

- tafsir: `de-tafsir-al-quran-al-karim` (None)
- translation: `german_bubenheim` (German Translation - Frank Bubenheim)
- translation: `german_rwwad` (German Translation - Rowwad Translation Center)

</details>

<details><summary><b>Gujarati</b> · ગુજરાતી · الغوجاراتية (1)</summary>

- translation: `gujarati_omari` (Gujarati Translation - Rabella Al-Omari)

</details>

<details><summary><b>Hausa</b> · Hausa · الهوسا (1)</summary>

- translation: `hausa_gummi` (Hausa Translation - Abu Bakr Jumi)

</details>

<details><summary><b>Hindi</b> · हिन्दी · الهندية (3)</summary>

- tafsir: `hindi-mokhtasar` (Hindi Mokhtasar)
- tafsir: `quranhub-hi.mukhtasar` (المختصر في التفسير)
- translation: `hindi_omari` (Hindi Translation - Azizul Haq Al-Omari)

</details>

<details><summary><b>Indonesian</b> · Bahasa Indonesia · الإندونيسية (19)</summary>

- tafsir: `id-tafsir-as-saadi` (Tafsir As-Saadi - Indonesian)
- tafsir: `in-tafsir-jalalayn` (Tafsir Jalalayn)
- tafsir: `indonesian-mokhtasar` (Indoniesua Al-Mukhtasar in Interpreting the Noble Quran)
- tafsir: `quranhub-id.baghawi` (تفسير البغوي)
- tafsir: `quranhub-id.ibnkathir` (تفسير ابن كثير)
- tafsir: `quranhub-id.jalalayn` (تفسير الجلالين)
- tafsir: `quranhub-id.mukhtasar` (المختصر في التفسير)
- tafsir: `quranhub-id.muyassar` (التفسير الميسر المجمع)
- tafsir: `quranhub-id.muyassarghareeb` (الميسر في الغريب)
- tafsir: `quranhub-id.osaimi` (تفسير الفاتحة للشيخ صالح العصيمي)
- tafsir: `quranhub-id.qatayba` (غريب القرآن لابن قتيبة)
- tafsir: `quranhub-id.qurtubi` (تفسير القرطبي)
- tafsir: `quranhub-id.saddi` (تفسير السعدي)
- tafsir: `quranhub-id.tabari` (تفسير الطبري)
- tafsir: `quranhub-id.tanwiralmiqbas` (تنوير المقباس من تفسير بن عباس)
- tafsir: `quranhub-id.wasit` (التفسير الوسيط)
- translation: `indonesian_affairs` (Indonesian Translation - Ministry of Religious Affairs)
- translation: `indonesian_complex` (Indonesian Translation - The Complex)
- translation: `indonesian_sabiq` (Indonesian Translation - Sabiq Company)

</details>

<details><summary><b>Italian</b> · Italiano · الإيطالية (3)</summary>

- tafsir: `italian-mokhtasar` (Italian Al-Mukhtasar in interpreting the Noble Quran)
- tafsir: `quranhub-it.mukhtasar` (المختصر في التفسير)
- translation: `ita-hamzarobertopic` (Hamza Roberto Piccardo)

</details>

<details><summary><b>Japanese</b> · 日本語 · اليابانية (3)</summary>

- tafsir: `japanese-mokhtasar` (Japanese Abridged Explanation of the Quran)
- tafsir: `quranhub-ja.mukhtasar` (المختصر في التفسير)
- translation: `japanese_saeedsato` (Japanese Translation - Saeed Sato)

</details>

<details><summary><b>Kannada</b> · ಕನ್ನಡ · الكنادية (1)</summary>

- translation: `kannada_hamza` (Kannada Translation - Hamza Butur)

</details>

<details><summary><b>Khmer (Cambodian)</b> · ខ្មែរ · الخميرية (4)</summary>

- tafsir: `khmer-mokhtasar` (Khmer Abridged Explanation of the Quran)
- tafsir: `quranhub-km.mukhtasar` (المختصر في التفسير)
- translation: `khmer_cambodia` (Khmer Translation - Islamic Community Development Association)
- translation: `khmer_rwwad` (Khmer Translation - Rowwad Translation Center)

</details>

<details><summary><b>Kinyarwanda</b> · Ikinyarwanda · الكينيارواندية (1)</summary>

- translation: `kinyarwanda_assoc` (Kinyarwanda Translation - Rwanda Muslim Association)

</details>

<details><summary><b>Kirundi</b> · Ikirundi · الكيروندية (1)</summary>

- translation: `ikirundi_gehiti` (Kirundi Translation - Yusuf Gahiti)

</details>

<details><summary><b>Kurdish</b> · Kurdî / کوردی · الكردية (5)</summary>

- tafsir: `kurd-tafsir-rebar` (Rebar Kurdish Tafsir)
- tafsir: `kurdish-mokhtasar` (Kurdish Mokhtasar)
- tafsir: `quranhub-ku.mukhtasar` (المختصر في التفسير)
- tafsir: `quranhub-ku.rebar` (تفسير رێبهر)
- translation: `kurdish_bamoki` (Kurdish Translation - Muhammad Salih Bamoki)

</details>

<details><summary><b>Kyrgyz</b> · Кыргызча · القيرغيزية (3)</summary>

- tafsir: `kyrgyz-mokhtasar` (Kyrgyz Mokhtasar)
- tafsir: `quranhub-ky.mukhtasar` (المختصر في التفسير)
- translation: `kyrgyz_hakimov` (Kyrgyz Translation - Shamsuddin Hakimov)

</details>

<details><summary><b>Lingala</b> · Lingála · اللينغالا (1)</summary>

- translation: `lingala_zakaria` (Lingala Translation - Mohammed Balangogo)

</details>

<details><summary><b>Lithuanian</b> · Lietuvių · الليتوانية (1)</summary>

- translation: `lithuanian_rwwad` (Lithuanian Translation - Rowwad Translation Center)

</details>

<details><summary><b>Macedonian</b> · Македонски · المقدونية (1)</summary>

- translation: `macedonian_group` (Macedonian Translation - a group of Macedonian scholars)

</details>

<details><summary><b>Maguindanao</b> · Maguindanaon · الماجنداناوية (1)</summary>

- translation: `maguindanao_rwwad` (Filipino Translation (Maguindanaon) - Rowwad Translation Center)

</details>

<details><summary><b>Malay</b> · Bahasa Melayu · الملايوية (1)</summary>

- translation: `msa-abdullahmuhamma` (Abdullah Muhammad Basmeih)

</details>

<details><summary><b>Malayalam</b> · മലയാളം · المليبارية (3)</summary>

- tafsir: `malayalam-mokhtasar` (Malayalam Abridged Explanation of the Quran)
- tafsir: `quranhub-ml.mukhtasar` (المختصر في التفسير)
- translation: `malayalam_kunhi` (Malayalam Translation - Abdul Hamid Haidar and Kunhi Muhammad)

</details>

<details><summary><b>Mossi (Mooré)</b> · Mooré · الموسية (1)</summary>

- translation: `moore_rwwad` (Moore Translation - Rowwad Translation Center)

</details>

<details><summary><b>N'Ko</b> · ߒߞߏ · النكو (1)</summary>

- translation: `ankobambara_dayyan` (N'ko Translation - Baba Mamadi)

</details>

<details><summary><b>Oromo</b> · Afaan Oromoo · الأورومية (2)</summary>

- translation: `oromo_ababor` (Oromo Translation - Gali Ababor)
- translation: `oromo_rwwad` (Oromo Translation - Rowwad Translation Center)

</details>

<details><summary><b>Pashto</b> · پښتو · البشتو (3)</summary>

- tafsir: `pashto-mokhtasar` (Pashto Mokhtasar)
- tafsir: `quranhub-ps.mukhtasar` (المختصر في التفسير)
- translation: `pashto_rwwad` (Pashto Translation - Rowwad Translation Center)

</details>

<details><summary><b>Persian (Farsi)</b> · فارسی · الفارسية (5)</summary>

- tafsir: `fr-tafsir-as-saadi` (Tafsir As-Saadi - Persian)
- tafsir: `persian-mokhtasar` (Persian Al-Mukhtasar in interpreting the Noble Quran)
- tafsir: `quranhub-fa.mukhtasar` (المختصر في التفسير)
- tafsir: `quranhub-fa.saddi` (تفسير السعدي)
- translation: `persian_ih` (Persian Translation - Rowwad Translation Center)

</details>

<details><summary><b>Portuguese</b> · Português · البرتغالية (1)</summary>

- translation: `portuguese_nasr` (Portuguese Translation - Helmi Nasr)

</details>

<details><summary><b>Punjabi</b> · ਪੰਜਾਬੀ · البنجابية (1)</summary>

- translation: `punjabi_arif` (Punjabi Translation - Arif Haleem)

</details>

<details><summary><b>Romanian</b> · Română · الرومانية (1)</summary>

- translation: `romanian_project` (Romanian Translation - Islam4ro.com)

</details>

<details><summary><b>Russian</b> · Русский · الروسية (14)</summary>

- tafsir: `quranhub-ru.ibnkathir` (تفسير ابن كثير)
- tafsir: `quranhub-ru.mukhtasar` (المختصر في التفسير)
- tafsir: `quranhub-ru.saddi` (تفسير السعدي)
- tafsir: `ru-tafseer-al-saddi` (Tafseer Al Saadi - Russian)
- tafsir: `ru-tafsir-ibne-kahtir` (Tafsir Ibne Kathir)
- tafsir: `russian-mokhtasar` (Russian Al-Mukhtasar)
- tafsir: `tafsir-as-saadi-russian` (Tafsir As-Saadi)
- translation: `rus-abuadel` (Abu Adel)
- translation: `rus-elmirkuliev` (Elmir Kuliev)
- translation: `rus-gordysemyonovic` (Gordy Semyonovich Sablukov)
- translation: `rus-ignatyyulianovi` (Ignaty Yulianovich Krachkovsky)
- translation: `rus-magomednuriosma` (Magomed Nuri Osmanovich Osmanov)
- translation: `rus-ministryofawqaf` (Ministry Of Awqaf, Egypt)
- translation: `rus-vporokhova` (V. Porokhova)

</details>

<details><summary><b>Serbian</b> · Srpski · الصربية (3)</summary>

- tafsir: `quranhub-sr.mukhtasar` (المختصر في التفسير)
- tafsir: `serbian-mokhtasar` (Serbian Mokhtasar)
- translation: `serbian_rwwad` (Serbian Translation - Rowwad Translation Center)

</details>

<details><summary><b>Sinhala</b> · සිංහල · السنهالية (3)</summary>

- tafsir: `quranhub-si.mukhtasar` (المختصر في التفسير)
- tafsir: `sinhalese-mokhtasar` (Sinhalese Mokhtasar)
- translation: `sinhalese_mahir` (Sinhalese Translation - Rowwad Translation Center)

</details>

<details><summary><b>Somali</b> · Soomaali · الصومالية (1)</summary>

- translation: `somali_yacob` (Somali Translation - Abdullah Hasan Yaqoub)

</details>

<details><summary><b>Spanish</b> · Español · الإسبانية (17)</summary>

- tafsir: `quranhub-es.baghawi` (تفسير البغوي)
- tafsir: `quranhub-es.ibnkathir` (تفسير ابن كثير)
- tafsir: `quranhub-es.jalalayn` (تفسير الجلالين)
- tafsir: `quranhub-es.mukhtasar` (المختصر في التفسير)
- tafsir: `quranhub-es.muyassar` (التفسير الميسر المجمع)
- tafsir: `quranhub-es.muyassarghareeb` (الميسر في الغريب)
- tafsir: `quranhub-es.osaimi` (تفسير الفاتحة للشيخ صالح العصيمي)
- tafsir: `quranhub-es.qatayba` (غريب القرآن لابن قتيبة)
- tafsir: `quranhub-es.qurtubi` (تفسير القرطبي)
- tafsir: `quranhub-es.saddi` (تفسير السعدي)
- tafsir: `quranhub-es.tabari` (تفسير الطبري)
- tafsir: `quranhub-es.tanwiralmiqbas` (تنوير المقباس من تفسير بن عباس)
- tafsir: `quranhub-es.wasit` (التفسير الوسيط)
- tafsir: `spanish-mokhtasar` (Spanish Abridged Explanation of the Quran)
- translation: `spanish_garcia` (Spanish Translation - Isa Garcia)
- translation: `spanish_montada_eu` (Spanish Translation - Noor International Center)
- translation: `spanish_montada_latin` (Spanish Translation (Latin American) - issued by Noor International)

</details>

<details><summary><b>Swahili</b> · Kiswahili · السواحيلية (2)</summary>

- translation: `swahili_barawani` (Swahili Translation - Ali Mohsin Al-Barwani)
- translation: `swahili_rwwad` (Swahili Translation - Rowad Translation Center)

</details>

<details><summary><b>Swedish</b> · Svenska · السويدية (1)</summary>

- translation: `swedish_rwwad` (Swedish Translation - Rowad Translation)

</details>

<details><summary><b>Tagalog (Filipino)</b> · Tagalog · التاغالوغية (3)</summary>

- tafsir: `quranhub-tl.mukhtasar` (المختصر في التفسير)
- tafsir: `tagalog-mokhtasar` (Filipino (Tagalog) Al-Mukhtasar in interpreting the Noble Quran)
- translation: `tagalog_rwwad` (Filipino Translation (Tagalog) - Rowwad Translation Center)

</details>

<details><summary><b>Tajik</b> · Тоҷикӣ · الطاجيكية (1)</summary>

- translation: `tajik_arifi` (Tajiki Translation - Rowwad Translation Center)

</details>

<details><summary><b>Tamil</b> · தமிழ் · التاميلية (5)</summary>

- tafsir: `quranhub-ta.mukhtasar` (المختصر في التفسير)
- tafsir: `tamil-mokhtasar` (Tamil Mokhtasar)
- translation: `tamil_baqavi` (Tamil Translation - Abdulhamid Baqawi)
- translation: `tamil_omar` (Tamil Translation - Omar Sharif)
- translation: `tamil_omar_brief` (Tamil Translation - Omar Sharif - Abridged Version)

</details>

<details><summary><b>Telugu</b> · తెలుగు · التيلوغوية (3)</summary>

- tafsir: `quranhub-te.mukhtasar` (المختصر في التفسير)
- tafsir: `telugu-mokhtasar` (Telugu Mokhtasar)
- translation: `telugu_muhammad` (Telugu Translation - Abdurrahim ibn Muhammad)

</details>

<details><summary><b>Thai</b> · ไทย · التايلاندية (3)</summary>

- tafsir: `quranhub-th.mukhtasar` (المختصر في التفسير)
- tafsir: `thai-mokhtasar` (Thai Mokhtasar)
- translation: `thai_rwwad` (Thai Translation - Rowwad Translation Center)

</details>

<details><summary><b>Turkish</b> · Türkçe · التركية (19)</summary>

- tafsir: `quranhub-tr.baghawi` (تفسير البغوي)
- tafsir: `quranhub-tr.ibnkathir` (تفسير ابن كثير)
- tafsir: `quranhub-tr.jalalayn` (تفسير الجلالين)
- tafsir: `quranhub-tr.mukhtasar` (المختصر في التفسير)
- tafsir: `quranhub-tr.muyassar` (التفسير الميسر المجمع)
- tafsir: `quranhub-tr.muyassarghareeb` (الميسر في الغريب)
- tafsir: `quranhub-tr.osaimi` (تفسير الفاتحة للشيخ صالح العصيمي)
- tafsir: `quranhub-tr.qatayba` (غريب القرآن لابن قتيبة)
- tafsir: `quranhub-tr.qurtubi` (تفسير القرطبي)
- tafsir: `quranhub-tr.saddi` (تفسير السعدي)
- tafsir: `quranhub-tr.tabari` (تفسير الطبري)
- tafsir: `quranhub-tr.tanwiralmiqbas` (تنوير المقباس من تفسير بن عباس)
- tafsir: `quranhub-tr.wasit` (التفسير الوسيط)
- tafsir: `tr-tafsir-ibne-kathir` (Tafsir Ibne Kathir)
- tafsir: `turkish-mokhtasar` (Turkish Al-Mukhtasar in Interpreting the Noble Quran)
- tafsir: `turkish-tafsir-as-saadi-turkish` (Tafsir As-Saadi - Turkish)
- translation: `turkish_rwwad` (Turkish Translation - Rowwad Translation Center)
- translation: `turkish_shaban` (Turkish Translation - Shaaban British)
- translation: `turkish_shahin` (Turkish Translation - Dr. Ali Ozek and others)

</details>

<details><summary><b>Urdu</b> · اردو · الأردية (25)</summary>

- tafsir: `quranhub-ur.baghawi` (تفسير البغوي)
- tafsir: `quranhub-ur.bayanulquran` (بيان القرآن)
- tafsir: `quranhub-ur.ibnkathir` (تفسير ابن كثير)
- tafsir: `quranhub-ur.jalalayn` (تفسير الجلالين)
- tafsir: `quranhub-ur.mukhtasar` (المختصر في التفسير)
- tafsir: `quranhub-ur.muyassar` (التفسير الميسر المجمع)
- tafsir: `quranhub-ur.muyassarghareeb` (الميسر في الغريب)
- tafsir: `quranhub-ur.osaimi` (تفسير الفاتحة للشيخ صالح العصيمي)
- tafsir: `quranhub-ur.qatayba` (غريب القرآن لابن قتيبة)
- tafsir: `quranhub-ur.qurtubi` (تفسير القرطبي)
- tafsir: `quranhub-ur.saddi` (تفسير السعدي)
- tafsir: `quranhub-ur.tabari` (تفسير الطبري)
- tafsir: `quranhub-ur.tanwiralmiqbas` (تنوير المقباس من تفسير بن عباس)
- tafsir: `quranhub-ur.tazkirulquran` (تذكرة القرآن)
- tafsir: `quranhub-ur.wasit` (التفسير الوسيط)
- tafsir: `quranhub-ur.zilal` (في ظلال القرآن)
- tafsir: `tafseer-ibn-e-kaseer-urdu` (Tafsir Ibn Kathir)
- tafsir: `tafsir-bayan-ul-quran` (Tafsir Bayan ul Quran)
- tafsir: `tafsir-fe-zalul-quran-syed-qatab` (Fi Zilal al-Quran)
- tafsir: `tazkiru-quran-ur` (Tazkirul Quran(Maulana Wahiduddin Khan))
- tafsir: `ur-tafseer-ibn-e-kaseer` (Tafsir Ibn Kathir)
- tafsir: `ur-tafsir-as-saadi-urdu` (Tafsir As-Saadi - Urdu)
- tafsir: `ur-tafsir-bayan-ul-quran` (Tafsir Bayan ul Quran)
- tafsir: `ur-tazkirul-quran` (Tazkirul Quran(Maulana Wahiduddin Khan))
- translation: `urdu_junagarhi` (Urdu Translation - Muhammad Junagarhi)

</details>

<details><summary><b>Uyghur</b> · ئۇيغۇرچە · الأويغورية (3)</summary>

- tafsir: `quranhub-ug.mukhtasar` (المختصر في التفسير)
- tafsir: `uyghur-mokhtasar` (Uyghur Mokhtasar)
- translation: `uyghur_saleh` (Uyghur Translation - Muhammad Saleh)

</details>

<details><summary><b>Uzbek</b> · O'zbekcha · الأوزبكية (4)</summary>

- tafsir: `quranhub-uz.mukhtasar` (المختصر في التفسير)
- tafsir: `uzbek-mokhtasar` (Uzbek Mokhtasar)
- translation: `uzbek_mansour` (Uzbek Translation - Alaauddin Mansour)
- translation: `uzbek_rwwad` (Uzbek Translation - Rowwad Translation Center)

</details>

<details><summary><b>Vietnamese</b> · Tiếng Việt · الفيتنامية (3)</summary>

- tafsir: `quranhub-vi.mukhtasar` (المختصر في التفسير)
- tafsir: `vietnamese-mokhtasar` (Vietnamese Al-Mukhtasar in interpreting the Noble Quran)
- translation: `vietnamese_rwwad` (Vietnamese Translation - Rowwad Translation Center)

</details>

<details><summary><b>Yoruba</b> · Yorùbá · اليوروبا (1)</summary>

- translation: `yoruba_mikail` (Yoruba Translation - Abu Rahimah Mikael)

</details>

## 🎨 Topical division | التقسيم الموضوعي

[`topical-division/topics.json`](./topical-division/) يقسم آيات القرآن كلها إلى 1231 موضوعا، لكل موضوع السورة ومدى الآيات ونصه وتصنيفه ولونان (7 ألوان عامة و21 لونا تفصيليا)، منقول من كتاب «التفسير الموضوعي للحافظ المتقن». يصلح لتلوين المصحف حسب الموضوعات. Maps every ayah to one of 1,231 topics with colour categories. See [`topical-division/README.md`](./topical-division/README.md).

## 🔗 Sources | المصادر

- Tafsirs: [spa5k/tafsir_api](https://github.com/spa5k/tafsir_api) (quran.com) and QuranHub (Misraj AI).
- Translations: [QuranEnc](https://quranenc.com) (موسوعة القرآن الكريم) and [fawazahmed0/quran-api](https://github.com/fawazahmed0/quran-api).
- Arabic text and 8 tafsirs in `quran-with-8-tafsirs/`: collected and aligned by the repository owner.

## ⭐ Support | الدعم

إن نفعك المستودع فضع له نجمة ⭐ وشاركه، فالنجوم تجعله يظهر لغيرك في البحث. If this dataset helps you, please **star ⭐ and share** it so others can find it. Issues and pull requests are welcome.

## 🔍 Keywords

Quran JSON · Quran API · Quran dataset · Quran database · Holy Quran JSON · Koran JSON · Qur'an JSON · Quraan · Al-Quran · Kuran · Coran · Corão · Alcorão · Corano · Koran Deutsch · Коран · قرآن · قران · کتاب قرآن · 古兰经 · コーラン · 쿠란 · अल-क़ुरआन · কুরআন · Kur'an-ı Kerim · Al-Qur'an terjemahan · Quran tafsir JSON · tafseer JSON · tafsir API · tefsir · tafsiri · tafsiir · Quran translation JSON · Quran translations all languages · multilingual Quran · Quran in every language · Ibn Kathir JSON · Tafsir al-Jalalayn · Tafsir al-Tabari · Tafsir al-Qurtubi · Tafsir as-Saadi · Tafsir al-Muyassar · Quran verses JSON · ayah by ayah · surah JSON · Islamic API · Islamic dataset · Quran NLP · Arabic NLP dataset · Quran RAG · Quran LLM dataset · تفسير القرآن JSON · تفاسير القرآن · ترجمة معاني القرآن · ترجمات القرآن · قاعدة بيانات القرآن · بيانات القرآن · تفسير ابن كثير · تفسير الطبري · تفسير القرطبي · تفسير السعدي · التفسير الميسر · تفسير الجلالين · API القرآن · تطبيقات إسلامية
