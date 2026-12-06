# 📖 Quran JSON: 242 Tafsirs + 87 Translations in 62 Languages | القرآن الكريم JSON: تفاسير وترجمات معاني

[![Tafsirs](https://img.shields.io/badge/Tafsirs-242-orange.svg)](./tafsir/) [![Translations](https://img.shields.io/badge/Translations-87-blue.svg)](./translation/) [![Languages](https://img.shields.io/badge/Languages-62-success.svg)](#-languages--اللغات) ![Ayahs](https://img.shields.io/badge/Ayahs-6236-success.svg) ![Format](https://img.shields.io/badge/Format-JSON-lightgrey.svg)

أكبر مجموعة مفتوحة لبيانات القرآن الكريم بصيغة **JSON**: **242 تفسيرا** و**87 ترجمة لمعاني القرآن** بـ **62 لغة**، تغطي السور الـ 114 كلها، مع تقسيم موضوعي لآيات القرآن. جاهزة لتطبيقات الجوال، ومواقع الويب، والخوادم (Node.js وPython وغيرها)، ومشاريع الذكاء الاصطناعي ومعالجة اللغة.

The largest open **Quran JSON** dataset on GitHub: **242 tafsirs (Quran commentaries / tafseer)** and **87 Quran translations** in **62 languages**, covering the 114 surahs (chapters) of the Quran, plus a topical division of the Quran. Free to use in Quran apps, websites, REST APIs, chatbots, RAG pipelines and NLP / AI datasets. No API key, no database: just JSON files you can fetch directly.

---

## 📦 Contents | المحتويات

| Folder | المحتوى | Content |
|---|---|---|
| [`tafsir/`](./tafsir/) | 242 تفسيرا بـ 34 لغة، ملف لكل سورة | 242 tafsirs in 34 languages, one file per surah |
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

**`tafsir/<lang>/<tafsir-id>/<NNN>.json`**: one surah of one tafsir (`NNN` = surah number, `001`..`114`). Every tafsir here covers all 114 surahs (كل تفسير هنا يغطي السور الـ114 كلها). Every translation covers all 6,236 ayahs; a tafsir may not: some books explain only selected ayahs or difficult words, some sources have gaps. The `ayahs` field in the index and the count in the full list below show how many ayahs each tafsir has text for (عدد الآيات التي لها شرح في كل تفسير مذكور في الفهرس وفي القائمة أدناه). Ayah keys are ayah numbers. Some tafsirs explain a group of ayahs together; the text then sits under the first ayah of the group.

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

| Language | Native | In its language · بلغتها | Tafsirs | Translations |
|---|---|---|---|---|
| Arabic Quran (`ar`) | العربية | القرآن بالعربية | [102](./tafsir/ar/) | – |
| English Quran (`en`) | English | Quran in English | [20](./tafsir/en/) | [3](./translation/en/) |
| Afar Quran (`aa`) | Qafaraf | Qur'aan · Qafaraf | – | [1](./translation/aa/) |
| Akan (Asante) Quran (`ak`) | Akan | Kur'an · Akan | – | [1](./translation/ak/) |
| Albanian Quran (`sq`) | Shqip | Kurani në shqip | [2](./tafsir/sq/) | [2](./translation/sq/) |
| Amharic Quran (`am`) | አማርኛ | ቁርኣን በአማርኛ | – | [2](./translation/am/) |
| Assamese Quran (`as`) | অসমীয়া | অসমীয়াত কোৰআন | [2](./tafsir/as/) | [1](./translation/as/) |
| Azerbaijani Quran (`az`) | Azərbaycanca | Quran Azərbaycan dilində | [2](./tafsir/az/) | [1](./translation/az/) |
| Bengali (Bangla) Quran (`bn`) | বাংলা | বাংলায় কুরআন | [8](./tafsir/bn/) | [1](./translation/bn/) |
| Bosnian Quran (`bs`) | Bosanski | Kur'an na bosanskom | [2](./tafsir/bs/) | [2](./translation/bs/) |
| Cebuano Quran (`ceb`) | Cebuano | Quran sa Binisaya | – | [1](./translation/ceb/) |
| Chinese Quran (`zh`) | 中文 | 古兰经 中文 | [1](./tafsir/zh/) | [2](./translation/zh/) |
| Croatian Quran (`hr`) | Hrvatski | Kur'an na hrvatskom | – | [1](./translation/hr/) |
| Dutch Quran (`nl`) | Nederlands | Koran in het Nederlands | – | [1](./translation/nl/) |
| French Quran (`fr`) | Français | Coran en français | [2](./tafsir/fr/) | [2](./translation/fr/) |
| Fula (Fulani) Quran (`ff`) | Fulfulde | Alkur'aana · Fulfulde | [2](./tafsir/ff/) | [1](./translation/ff/) |
| Georgian Quran (`ka`) | ქართული | ყურანი ქართულად | – | [1](./translation/ka/) |
| German Quran (`de`) | Deutsch | Koran auf Deutsch | [1](./tafsir/de/) | [2](./translation/de/) |
| Gujarati Quran (`gu`) | ગુજરાતી | ગુજરાતીમાં કુરાન | – | [1](./translation/gu/) |
| Hausa Quran (`ha`) | Hausa | Alƙur'ani da Hausa | – | [1](./translation/ha/) |
| Hindi Quran (`hi`) | हिन्दी | हिंदी में क़ुरआन | [2](./tafsir/hi/) | [1](./translation/hi/) |
| Indonesian Quran (`id`) | Bahasa Indonesia | Al-Qur'an dalam Bahasa Indonesia | [11](./tafsir/id/) | [3](./translation/id/) |
| Italian Quran (`it`) | Italiano | Corano in italiano | [2](./tafsir/it/) | [1](./translation/it/) |
| Japanese Quran (`ja`) | 日本語 | クルアーン 日本語訳 | [2](./tafsir/ja/) | [1](./translation/ja/) |
| Kannada Quran (`kn`) | ಕನ್ನಡ | ಕನ್ನಡದಲ್ಲಿ ಕುರಾನ್ | – | [1](./translation/kn/) |
| Khmer (Cambodian) Quran (`km`) | ខ្មែរ | គម្ពីរគូរ៉ាន ភាសាខ្មែរ | [2](./tafsir/km/) | [2](./translation/km/) |
| Kinyarwanda Quran (`rw`) | Ikinyarwanda | Korowani mu Kinyarwanda | – | [1](./translation/rw/) |
| Kirundi Quran (`rn`) | Ikirundi | Qur'ani · Ikirundi | – | [1](./translation/rn/) |
| Kurdish Quran (`ku`) | Kurdî / کوردی | Quran bi Kurdî · قورئان بە کوردی | [4](./tafsir/ku/) | [1](./translation/ku/) |
| Kyrgyz Quran (`ky`) | Кыргызча | Куран кыргызча | [2](./tafsir/ky/) | [1](./translation/ky/) |
| Lingala Quran (`ln`) | Lingála | Kurani na Lingala | – | [1](./translation/ln/) |
| Lithuanian Quran (`lt`) | Lietuvių | Koranas lietuviškai | – | [1](./translation/lt/) |
| Macedonian Quran (`mk`) | Македонски | Куран на македонски | – | [1](./translation/mk/) |
| Maguindanao Quran (`mdh`) | Maguindanaon | Qur'an · Maguindanaon | – | [1](./translation/mdh/) |
| Malay Quran (`ms`) | Bahasa Melayu | Al-Quran dalam Bahasa Melayu | – | [1](./translation/ms/) |
| Malayalam Quran (`ml`) | മലയാളം | മലയാളത്തിൽ ഖുർആൻ | [2](./tafsir/ml/) | [1](./translation/ml/) |
| Mossi (Mooré) Quran (`mos`) | Mooré | Kur'aana · Mooré | – | [1](./translation/mos/) |
| N'Ko Quran (`nqo`) | ߒߞߏ | Quran · ߒߞߏ | – | [1](./translation/nqo/) |
| Oromo Quran (`om`) | Afaan Oromoo | Qur'aana Afaan Oromootiin | – | [2](./translation/om/) |
| Pashto Quran (`ps`) | پښتو | قرآن په پښتو | [2](./tafsir/ps/) | [1](./translation/ps/) |
| Persian (Farsi) Quran (`fa`) | فارسی | قرآن به فارسی | [4](./tafsir/fa/) | [1](./translation/fa/) |
| Portuguese Quran (`pt`) | Português | Alcorão em português | – | [1](./translation/pt/) |
| Punjabi Quran (`pa`) | ਪੰਜਾਬੀ | ਪੰਜਾਬੀ ਵਿੱਚ ਕੁਰਆਨ | – | [1](./translation/pa/) |
| Romanian Quran (`ro`) | Română | Coranul în limba română | – | [1](./translation/ro/) |
| Russian Quran (`ru`) | Русский | Коран на русском | [7](./tafsir/ru/) | [7](./translation/ru/) |
| Serbian Quran (`sr`) | Srpski | Kur'an na srpskom | [2](./tafsir/sr/) | [1](./translation/sr/) |
| Sinhala Quran (`si`) | සිංහල | සිංහලෙන් කුර්ආනය | [2](./tafsir/si/) | [1](./translation/si/) |
| Somali Quran (`so`) | Soomaali | Quraanka af Soomaali | – | [1](./translation/so/) |
| Spanish Quran (`es`) | Español | Corán en español | [10](./tafsir/es/) | [3](./translation/es/) |
| Swahili Quran (`sw`) | Kiswahili | Qur'ani kwa Kiswahili | – | [2](./translation/sw/) |
| Swedish Quran (`sv`) | Svenska | Koranen på svenska | – | [1](./translation/sv/) |
| Tagalog (Filipino) Quran (`tl`) | Tagalog | Quran sa Tagalog | [2](./tafsir/tl/) | [1](./translation/tl/) |
| Tajik Quran (`tg`) | Тоҷикӣ | Қуръон бо забони тоҷикӣ | – | [1](./translation/tg/) |
| Tamil Quran (`ta`) | தமிழ் | தமிழில் குர்ஆன் | [2](./tafsir/ta/) | [3](./translation/ta/) |
| Telugu Quran (`te`) | తెలుగు | తెలుగులో ఖురాన్ | [2](./tafsir/te/) | [1](./translation/te/) |
| Thai Quran (`th`) | ไทย | อัลกุรอานภาษาไทย | [2](./tafsir/th/) | [1](./translation/th/) |
| Turkish Quran (`tr`) | Türkçe | Kur'an-ı Kerim Türkçe meali | [12](./tafsir/tr/) | [3](./translation/tr/) |
| Urdu Quran (`ur`) | اردو | قرآن اردو ترجمہ | [18](./tafsir/ur/) | [1](./translation/ur/) |
| Uyghur Quran (`ug`) | ئۇيغۇرچە | ئۇيغۇرچە قۇرئان | [2](./tafsir/ug/) | [1](./translation/ug/) |
| Uzbek Quran (`uz`) | O'zbekcha | Qur'on o'zbek tilida | [2](./tafsir/uz/) | [2](./translation/uz/) |
| Vietnamese Quran (`vi`) | Tiếng Việt | Kinh Qur'an tiếng Việt | [2](./tafsir/vi/) | [1](./translation/vi/) |
| Yoruba Quran (`yo`) | Yorùbá | Al-Kurani ni ede Yoruba | – | [1](./translation/yo/) |

## 📚 Full list | القائمة الكاملة

<details><summary><b>Arabic</b> · العربية · العربية (102)</summary>

- tafsir: `abu-bakr-jabir-al-jazairi` (Abu Bakr Jabir Al-Jazairi) · 6236/6236 ayahs
- tafsir: `adwa-al-bayan` (Adwa' Al-Bayan) · 2320/6236 ayahs
- tafsir: `al-bahr-al-muhit` (Al-Bahr Al-Muhit) · 6236/6236 ayahs
- tafsir: `al-dur-al-masun-lil-samin-al-halabi` (Al Dur Al Masun Lil Samin Al Halabi) · 4596/6236 ayahs
- tafsir: `al-durr-al-manthur` (Al-Durr Al-Manthur) · 5284/6236 ayahs
- tafsir: `al-i-rab-al-muyassar` (Iraab Al-Muyassar) · 6236/6236 ayahs
- tafsir: `al-jadwal-fi-i-rab-al-quran` (Al Jadwal fi I'rab Al Quran) · 6236/6236 ayahs
- tafsir: `al-kashshaf-al-zamakhshari` (Al-Kashshaf Al-Zamakhshari) · 6236/6236 ayahs
- tafsir: `al-lubab-fi-ulum-al-kitab` (Al Lubab fi Ulum Al Kitab) · 6236/6236 ayahs
- tafsir: `al-muharrar-al-wajiz-ibn-atiyyah` (Al-Muharrar Al-Wajiz Ibn Atiyyah) · 6236/6236 ayahs
- tafsir: `al-muyassar-fi-al-gharib` (Al-Muyassar fi Al-Gharib) · 5069/6236 ayahs
- tafsir: `alrab-al-quran-li-da-as` (Alrab Al-Quran li-Da'as) · 6236/6236 ayahs
- tafsir: `ar-tafseer-al-qurtubi` (Tafseer Al Qurtubi) · 6236/6236 ayahs
- tafsir: `ar-tafseer-al-saddi` (Tafseer Al Saadi - Arabic) · 6177/6236 ayahs
- tafsir: `ar-tafseer-tahrir-al-tanwir` (Tafsir al-Tahrir wa al-Tanwir) · 6236/6236 ayahs
- tafsir: `ar-tafseer-tanwir-al-miqbas` (Tafseer Tanwir al-Miqbas) · 6236/6236 ayahs
- tafsir: `ar-tafsir-al-baghawi` (Tafseer Al-Baghawi) · 6236/6236 ayahs
- tafsir: `ar-tafsir-al-jalalayn` (Tafsir Jalalayn) · 6010/6236 ayahs
- tafsir: `ar-tafsir-al-jami-al-wajiz` (Tafsir Al-Jami' Al-Wajiz) · 6236/6236 ayahs
- tafsir: `ar-tafsir-al-mukhtasar` (Arabic Al-Mukhtasar in interpreting the Noble Quran) · 6236/6236 ayahs
- tafsir: `ar-tafsir-al-tabari` (Tafsir al-Tabari) · 6236/6236 ayahs
- tafsir: `ar-tafsir-al-tha-alibi` (Tafsir Al-Tha'alibi) · 6236/6236 ayahs
- tafsir: `ar-tafsir-al-tha-alibi-527` (Tafsir Al-Tha'alibi) · 6236/6236 ayahs
- tafsir: `ar-tafsir-al-wasit` (Tafsir Al Wasit) · 6236/6236 ayahs
- tafsir: `ar-tafsir-as-saadi` (Tafsir As-Saadi) · 6236/6236 ayahs
- tafsir: `ar-tafsir-ibn-kathir` (Tafsir Ibn Kathir) · 6236/6236 ayahs
- tafsir: `ar-tafsir-muyassar` (Tafsir Muyassar) · 6236/6236 ayahs
- tafsir: `asseraj-fi-bayan-gharib-alquran` (Asseraj fi Bayan Gharib AlQuran) · 6236/6236 ayahs
- tafsir: `baghawi` (تفسير البغوي) · 6236/6236 ayahs
- tafsir: `fath-al-bayan-li-al-qanuji` (Fath Al-Bayan li Al-Qanuji) · 6184/6236 ayahs
- tafsir: `fath-al-qadir-al-shawkani` (Fath Al-Qadir Al-Shawkani) · 6236/6236 ayahs
- tafsir: `i-rab-al-quran-li-al-darwish` (I'rab Al Quran li Al Darwish) · 6236/6236 ayahs
- tafsir: `ibn-kathir` (تفسير ابن كثير) · 5741/6236 ayahs
- tafsir: `jalalayn` (تفسير الجلالين) · 6236/6236 ayahs
- tafsir: `jamia-al-bayan-aliji` (Jamia Al-Bayan AlIji) · 6236/6236 ayahs
- tafsir: `mahasin-al-ta-wil-al-qasimi` (Mahasin Al-Ta'wil Al-Qasimi) · 6236/6236 ayahs
- tafsir: `mawsoo-at-al-tafsir-al-ma-thoor` (Mawsoo'at Al-Tafsir Al-Ma'thoor) · 6236/6236 ayahs
- tafsir: `muyassar` (التفسير الميسر) · 6236/6236 ayahs
- tafsir: `nazam-al-durar-al-biqa-i` (Nazam Al-Durar Al-Biqa'i) · 6236/6236 ayahs
- tafsir: `quranhub-ar.abisuaood` (تفسير أبي السعود) · 6105/6236 ayahs
- tafsir: `quranhub-ar.adwabayan` (أضواء البيان) · 2320/6236 ayahs
- tafsir: `quranhub-ar.alusi` (تفسير الألوسي) · 5629/6236 ayahs
- tafsir: `quranhub-ar.asseraj` (السراج في بيان غريب القرآن) · 1738/6236 ayahs
- tafsir: `quranhub-ar.baghawi` (تفسير البغوي) · 1930/6236 ayahs
- tafsir: `quranhub-ar.bahrmuhit` (البحر المحيط) · 1427/6236 ayahs
- tafsir: `quranhub-ar.biqai` (نظم الدرر للبقاعي) · 6181/6236 ayahs
- tafsir: `quranhub-ar.daas` (إعراب القرآن لدعاس) · 3633/6236 ayahs
- tafsir: `quranhub-ar.durmasun` (الدر المصون للسمين الحلبي) · 4596/6236 ayahs
- tafsir: `quranhub-ar.ibnabizamanin` (تفسير ابن أبي زمنين) · 5178/6236 ayahs
- tafsir: `quranhub-ar.ibnashur` (تفسير ابن عاشور) · 3948/6236 ayahs
- tafsir: `quranhub-ar.ibnatiyyah` (المحرر الوجيز لابن عطية) · 1672/6236 ayahs
- tafsir: `quranhub-ar.ibnjawzi` (تفسير ابن الجوزي) · 2184/6236 ayahs
- tafsir: `quranhub-ar.ibnjuzay` (تفسير ابن جزي) · 2638/6236 ayahs
- tafsir: `quranhub-ar.ibnkathir` (تفسير ابن كثير) · 1893/6236 ayahs
- tafsir: `quranhub-ar.iji` (جامع البيان للإيجي) · 556/6236 ayahs
- tafsir: `quranhub-ar.iraabmuyassar` (الإعراب الميسر) · 6236/6236 ayahs
- tafsir: `quranhub-ar.irabdarwish` (إعراب القرآن للدرويش) · 1387/6236 ayahs
- tafsir: `quranhub-ar.jadwal` (الجدول في إعراب القرآن) · 3257/6236 ayahs
- tafsir: `quranhub-ar.jalalayn` (تفسير الجلالين) · 6186/6236 ayahs
- tafsir: `quranhub-ar.jazairy` (أيسر التفاسير لكلام العلي الكبير) · 1290/6236 ayahs
- tafsir: `quranhub-ar.lubab` (اللباب في علوم الكتاب) · 1906/6236 ayahs
- tafsir: `quranhub-ar.maani` (معاني الكلمات) · 6236/6236 ayahs
- tafsir: `quranhub-ar.makhi` (تفسير المكي) · 1690/6236 ayahs
- tafsir: `quranhub-ar.mathoor` (موسوعة التفسير المأثور) · 5717/6236 ayahs
- tafsir: `quranhub-ar.mawardi` (تفسير الماوردي) · 1709/6236 ayahs
- tafsir: `quranhub-ar.mukhtasar` (المختصر في التفسير) · 6236/6236 ayahs
- tafsir: `quranhub-ar.muyassar` (التفسير الميسر المجمع) · 5029/6236 ayahs
- tafsir: `quranhub-ar.muyassarghareeb` (الميسر في الغريب) · 5069/6236 ayahs
- tafsir: `quranhub-ar.nasafi` (تفسير النسفي) · 6050/6236 ayahs
- tafsir: `quranhub-ar.qanuji` (فتح البيان للقنوجي) · 6184/6236 ayahs
- tafsir: `quranhub-ar.qasimi` (محاسن التأويل للقاسمي) · 3989/6236 ayahs
- tafsir: `quranhub-ar.qurtubi` (تفسير القرطبي) · 3262/6236 ayahs
- tafsir: `quranhub-ar.razi` (تفسير الرازي) · 2969/6236 ayahs
- tafsir: `quranhub-ar.sabouni` (مختصر تفسير ابن كثير) · 1905/6236 ayahs
- tafsir: `quranhub-ar.saddi` (تفسير السعدي) · 1756/6236 ayahs
- tafsir: `quranhub-ar.samarqandi` (تفسير السمرقندي) · 1525/6236 ayahs
- tafsir: `quranhub-ar.shawkani` (تفسير فتح القدير للشوكاني) · 842/6236 ayahs
- tafsir: `quranhub-ar.suyuti` (الدر المنثور في التفسير بالمأثور) · 2079/6236 ayahs
- tafsir: `quranhub-ar.tabari` (تفسير الطبري) · 3967/6236 ayahs
- tafsir: `quranhub-ar.tadabbur` (تدبر وعمل) · 662/6236 ayahs
- tafsir: `quranhub-ar.tahlilkalimat` (تحليل كلمات القرآن) · 6236/6236 ayahs
- tafsir: `quranhub-ar.tanwiralmiqbas` (تنوير المقباس من تفسير بن عباس) · 6082/6236 ayahs
- tafsir: `quranhub-ar.thaalibi` (تفسير الثعالبي) · 1497/6236 ayahs
- tafsir: `quranhub-ar.wasit` (التفسير الوسيط) · 6035/6236 ayahs
- tafsir: `quranhub-ar.zamakhshari` (الكشاف للزمخشري) · 2972/6236 ayahs
- tafsir: `qurtubi` (تفسير القرطبي) · 6175/6236 ayahs
- tafsir: `saadi` (تفسير السعدي) · 6186/6236 ayahs
- tafsir: `tabari` (تفسير الطبري) · 6234/6236 ayahs
- tafsir: `tadabbur-wa-amal` (Tadabbur wa 'Amal) · 6236/6236 ayahs
- tafsir: `tafsir-abi-al-su-ood` (Tafsir Abi Al-Suaood) · 6236/6236 ayahs
- tafsir: `tafsir-al-alusi` (Tafsir Al-Alusi) · 6236/6236 ayahs
- tafsir: `tafsir-al-mawardi` (Tafsir Al-Mawardi) · 6236/6236 ayahs
- tafsir: `tafsir-al-nasafi` (Tafsir Al-Nasafi) · 6159/6236 ayahs
- tafsir: `tafsir-al-razi` (Tafsir Al-Razi) · 6236/6236 ayahs
- tafsir: `tafsir-al-samarqandi` (Tafsir Al-Samarqandi) · 6236/6236 ayahs
- tafsir: `tafsir-ibn-abi-zamanin` (Tafsir Ibn Abi Zamanin) · 5178/6236 ayahs
- tafsir: `tafsir-ibn-al-jawzi` (Tafsir Ibn Al-Jawzi) · 6236/6236 ayahs
- tafsir: `tafsir-ibn-al-qayyim` (Tafsir Ibn Al-Qayyim) · 2064/6236 ayahs
- tafsir: `tafsir-ibn-juzay` (Tafsir Ibn Juzay) · 5439/6236 ayahs
- tafsir: `tafsir-makhi` (Tafsir Makhi) · 6219/6236 ayahs
- tafsir: `tahlil-kalimat-al-qur-an` (Tahlil Kalimat al-Qur'an) · 6236/6236 ayahs
- tafsir: `wasit-tantawi` (تفسير الوسيط لطنطاوي) · 6236/6236 ayahs

</details>

<details><summary><b>English</b> · English · الإنجليزية (23)</summary>

- tafsir: `en-al-jalalayn` (Al-Jalalayn) · 6236/6236 ayahs
- tafsir: `en-tafisr-ibn-kathir` (Tafsir Ibn Kathir) · 6236/6236 ayahs
- tafsir: `en-tafsir-al-mukhtasar` (English Al-Mukhtasar) · 6231/6236 ayahs
- tafsir: `en-tafsir-al-tustari` (Tafsir al-Tustari) · 888/6236 ayahs
- tafsir: `en-tafsir-ibn-abbas` (Tanwîr al-Miqbâs min Tafsîr Ibn ‘Abbâs) · 6236/6236 ayahs
- tafsir: `en-tafsir-maarif-ul-quran` (Maarif-ul-Quran) · 6236/6236 ayahs
- tafsir: `en-tazkirul-quran` (Tazkirul Quran(Maulana Wahiduddin Khan)) · 6236/6236 ayahs
- tafsir: `quranhub-en.baghawi` (تفسير البغوي) · 6236/6236 ayahs
- tafsir: `quranhub-en.ibnkathir` (تفسير ابن كثير) · 6197/6236 ayahs
- tafsir: `quranhub-en.jalalayn` (تفسير الجلالين) · 6236/6236 ayahs
- tafsir: `quranhub-en.maarifulquran` (معارف القرآن) · 3037/6236 ayahs
- tafsir: `quranhub-en.mukhtasar` (المختصر في التفسير) · 6236/6236 ayahs
- tafsir: `quranhub-en.muyassar` (التفسير الميسر المجمع) · 6236/6236 ayahs
- tafsir: `quranhub-en.qurtubi` (تفسير القرطبي) · 6176/6236 ayahs
- tafsir: `quranhub-en.saddi` (تفسير السعدي) · 6236/6236 ayahs
- tafsir: `quranhub-en.tabari` (تفسير الطبري) · 6236/6236 ayahs
- tafsir: `quranhub-en.tanwiralmiqbas` (تنوير المقباس من تفسير بن عباس) · 6236/6236 ayahs
- tafsir: `quranhub-en.wasit` (التفسير الوسيط) · 6236/6236 ayahs
- tafsir: `tafsir-al-jalalayn` (Tafsir Al Jalalayn - English) · 6236/6236 ayahs
- tafsir: `tazkirul-quran-en` (Tazkirul Quran(Maulana Wahiduddin Khan)) · 6236/6236 ayahs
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

- tafsir: `quranhub-sq.saddi` (تفسير السعدي) · 5604/6236 ayahs
- tafsir: `sq-saadi` (Tafsir As-Saadi) · 6236/6236 ayahs
- translation: `albanian_nahi` (Albanian Translation - Hassan Nahi)
- translation: `albanian_rwwad` (Albanian Translation - Rowwad Translation Center)

</details>

<details><summary><b>Amharic</b> · አማርኛ · الأمهرية (2)</summary>

- translation: `amharic_sadiq` (Amharic Translation - Muhammad Sadiq)
- translation: `amharic_zain` (Amharic Translation - Africa Academy)

</details>

<details><summary><b>Assamese</b> · অসমীয়া · الأسامية (3)</summary>

- tafsir: `assamese-mokhtasar` (Assamese Abridged Explanation of the Quran) · 6236/6236 ayahs
- tafsir: `quranhub-as.mukhtasar` (المختصر في التفسير) · 6215/6236 ayahs
- translation: `assamese_rafeeq` (Assamese Translation - Rafiqul Islam Habibur-Rahman)

</details>

<details><summary><b>Azerbaijani</b> · Azərbaycanca · الأذرية (3)</summary>

- tafsir: `azeri-mokhtasar` (Azeri Mokhtasar) · 6236/6236 ayahs
- tafsir: `quranhub-az.mukhtasar` (المختصر في التفسير) · 6212/6236 ayahs
- translation: `azeri_musayev` (Azerbaijani Translation - Ali Khan Musayev)

</details>

<details><summary><b>Bengali (Bangla)</b> · বাংলা · البنغالية (9)</summary>

- tafsir: `bengali-mokhtasar` (Bengali Abridged Explanation of the Quran) · 6236/6236 ayahs
- tafsir: `bn-tafseer-ibn-e-kaseer` (Tafseer ibn Kathir) · 6236/6236 ayahs
- tafsir: `bn-tafsir-abu-bakr-zakaria` (Tafsir Abu Bakr Zakaria) · 6236/6236 ayahs
- tafsir: `bn-tafsir-ahsanul-bayaan` (Tafsir Ahsanul Bayaan) · 6236/6236 ayahs
- tafsir: `quranhub-bn.abubakrzakaria` (تفسير أبو بكر زكريا) · 6235/6236 ayahs
- tafsir: `quranhub-bn.ahsanulbayaan` (أحسن البيان) · 6233/6236 ayahs
- tafsir: `quranhub-bn.ibnkathir` (تفسير ابن كثير) · 1914/6236 ayahs
- tafsir: `quranhub-bn.mukhtasar` (المختصر في التفسير) · 6214/6236 ayahs
- translation: `bengali_rwwad` (Bengali Translation - Rowwad Translation Center)

</details>

<details><summary><b>Bosnian</b> · Bosanski · البوسنية (4)</summary>

- tafsir: `bosnian-mokhtasar` (Bosnian Abridged Explanation of the Quran) · 6236/6236 ayahs
- tafsir: `quranhub-bs.mukhtasar` (المختصر في التفسير) · 6220/6236 ayahs
- translation: `bosnian_mihanovich` (Bosnian Translation - Muhammad Mahanovic)
- translation: `bosnian_rwwad` (Bosnian Translation - Rowwad Translation Centre)

</details>

<details><summary><b>Cebuano</b> · Cebuano · السيبوانية (1)</summary>

- translation: `bisayan_rwwad` (Filipino Translation (Bisayan) - Rowwad Translation Center)

</details>

<details><summary><b>Chinese</b> · 中文 · الصينية (3)</summary>

- tafsir: `chinese-mokhtasar` (Chinese Abridged Explanation of the Quran) · 6236/6236 ayahs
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

- tafsir: `french-mokhtasar` (French Abridged Explanation of the Quran) · 6236/6236 ayahs
- tafsir: `quranhub-fr.mukhtasar` (المختصر في التفسير) · 6212/6236 ayahs
- translation: `french_montada` (French translation - Noor International Center)
- translation: `french_rashid` (French Translation - Rachid Maach)

</details>

<details><summary><b>Fula (Fulani)</b> · Fulfulde · الفولانية (3)</summary>

- tafsir: `fulani-mokhtasar` (Fulani Mokhtasar) · 6236/6236 ayahs
- tafsir: `quranhub-ff.mukhtasar` (المختصر في التفسير) · 6223/6236 ayahs
- translation: `fulani_rwwad` (Fulani Translation - Rowwad Translation Center)

</details>

<details><summary><b>Georgian</b> · ქართული · الجورجية (1)</summary>

- translation: `georgian_rwwad` (Georgian Translation)

</details>

<details><summary><b>German</b> · Deutsch · الألمانية (3)</summary>

- tafsir: `de-tafsir-al-quran-al-karim` (None) · 2916/6236 ayahs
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

- tafsir: `hindi-mokhtasar` (Hindi Mokhtasar) · 6236/6236 ayahs
- tafsir: `quranhub-hi.mukhtasar` (المختصر في التفسير) · 6212/6236 ayahs
- translation: `hindi_omari` (Hindi Translation - Azizul Haq Al-Omari)

</details>

<details><summary><b>Indonesian</b> · Bahasa Indonesia · الإندونيسية (14)</summary>

- tafsir: `id-tafsir-as-saadi` (Tafsir As-Saadi - Indonesian) · 6235/6236 ayahs
- tafsir: `indonesian-mokhtasar` (Indoniesua Al-Mukhtasar in Interpreting the Noble Quran) · 6236/6236 ayahs
- tafsir: `quranhub-id.baghawi` (تفسير البغوي) · 6236/6236 ayahs
- tafsir: `quranhub-id.ibnkathir` (تفسير ابن كثير) · 6197/6236 ayahs
- tafsir: `quranhub-id.jalalayn` (تفسير الجلالين) · 6236/6236 ayahs
- tafsir: `quranhub-id.muyassar` (التفسير الميسر المجمع) · 6236/6236 ayahs
- tafsir: `quranhub-id.qurtubi` (تفسير القرطبي) · 6176/6236 ayahs
- tafsir: `quranhub-id.saddi` (تفسير السعدي) · 6236/6236 ayahs
- tafsir: `quranhub-id.tabari` (تفسير الطبري) · 6236/6236 ayahs
- tafsir: `quranhub-id.tanwiralmiqbas` (تنوير المقباس من تفسير بن عباس) · 6236/6236 ayahs
- tafsir: `quranhub-id.wasit` (التفسير الوسيط) · 6236/6236 ayahs
- translation: `indonesian_affairs` (Indonesian Translation - Ministry of Religious Affairs)
- translation: `indonesian_complex` (Indonesian Translation - The Complex)
- translation: `indonesian_sabiq` (Indonesian Translation - Sabiq Company)

</details>

<details><summary><b>Italian</b> · Italiano · الإيطالية (3)</summary>

- tafsir: `italian-mokhtasar` (Italian Al-Mukhtasar in interpreting the Noble Quran) · 6236/6236 ayahs
- tafsir: `quranhub-it.mukhtasar` (المختصر في التفسير) · 6212/6236 ayahs
- translation: `ita-hamzarobertopic` (Hamza Roberto Piccardo)

</details>

<details><summary><b>Japanese</b> · 日本語 · اليابانية (3)</summary>

- tafsir: `japanese-mokhtasar` (Japanese Abridged Explanation of the Quran) · 6236/6236 ayahs
- tafsir: `quranhub-ja.mukhtasar` (المختصر في التفسير) · 6211/6236 ayahs
- translation: `japanese_saeedsato` (Japanese Translation - Saeed Sato)

</details>

<details><summary><b>Kannada</b> · ಕನ್ನಡ · الكنادية (1)</summary>

- translation: `kannada_hamza` (Kannada Translation - Hamza Butur)

</details>

<details><summary><b>Khmer (Cambodian)</b> · ខ្មែរ · الخميرية (4)</summary>

- tafsir: `khmer-mokhtasar` (Khmer Abridged Explanation of the Quran) · 6236/6236 ayahs
- tafsir: `quranhub-km.mukhtasar` (المختصر في التفسير) · 6211/6236 ayahs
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

- tafsir: `kurd-tafsir-rebar` (Rebar Kurdish Tafsir) · 6236/6236 ayahs
- tafsir: `kurdish-mokhtasar` (Kurdish Mokhtasar) · 6236/6236 ayahs
- tafsir: `quranhub-ku.mukhtasar` (المختصر في التفسير) · 6227/6236 ayahs
- tafsir: `quranhub-ku.rebar` (تفسير رێبهر) · 6236/6236 ayahs
- translation: `kurdish_bamoki` (Kurdish Translation - Muhammad Salih Bamoki)

</details>

<details><summary><b>Kyrgyz</b> · Кыргызча · القيرغيزية (3)</summary>

- tafsir: `kyrgyz-mokhtasar` (Kyrgyz Mokhtasar) · 6236/6236 ayahs
- tafsir: `quranhub-ky.mukhtasar` (المختصر في التفسير) · 6212/6236 ayahs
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

- tafsir: `malayalam-mokhtasar` (Malayalam Abridged Explanation of the Quran) · 6236/6236 ayahs
- tafsir: `quranhub-ml.mukhtasar` (المختصر في التفسير) · 6214/6236 ayahs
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

- tafsir: `pashto-mokhtasar` (Pashto Mokhtasar) · 6236/6236 ayahs
- tafsir: `quranhub-ps.mukhtasar` (المختصر في التفسير) · 6226/6236 ayahs
- translation: `pashto_rwwad` (Pashto Translation - Rowwad Translation Center)

</details>

<details><summary><b>Persian (Farsi)</b> · فارسی · الفارسية (5)</summary>

- tafsir: `fr-tafsir-as-saadi` (Tafsir As-Saadi - Persian) · 6236/6236 ayahs
- tafsir: `persian-mokhtasar` (Persian Al-Mukhtasar in interpreting the Noble Quran) · 6236/6236 ayahs
- tafsir: `quranhub-fa.mukhtasar` (المختصر في التفسير) · 6234/6236 ayahs
- tafsir: `quranhub-fa.saddi` (تفسير السعدي) · 1737/6236 ayahs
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

- tafsir: `quranhub-ru.ibnkathir` (تفسير ابن كثير) · 6223/6236 ayahs
- tafsir: `quranhub-ru.mukhtasar` (المختصر في التفسير) · 6215/6236 ayahs
- tafsir: `quranhub-ru.saddi` (تفسير السعدي) · 1740/6236 ayahs
- tafsir: `ru-tafseer-al-saddi` (Tafseer Al Saadi - Russian) · 6236/6236 ayahs
- tafsir: `ru-tafsir-ibne-kahtir` (Tafsir Ibne Kathir) · 6236/6236 ayahs
- tafsir: `russian-mokhtasar` (Russian Al-Mukhtasar) · 6236/6236 ayahs
- tafsir: `tafsir-as-saadi-russian` (Tafsir As-Saadi) · 6236/6236 ayahs
- translation: `rus-abuadel` (Abu Adel)
- translation: `rus-elmirkuliev` (Elmir Kuliev)
- translation: `rus-gordysemyonovic` (Gordy Semyonovich Sablukov)
- translation: `rus-ignatyyulianovi` (Ignaty Yulianovich Krachkovsky)
- translation: `rus-magomednuriosma` (Magomed Nuri Osmanovich Osmanov)
- translation: `rus-ministryofawqaf` (Ministry Of Awqaf, Egypt)
- translation: `rus-vporokhova` (V. Porokhova)

</details>

<details><summary><b>Serbian</b> · Srpski · الصربية (3)</summary>

- tafsir: `quranhub-sr.mukhtasar` (المختصر في التفسير) · 6223/6236 ayahs
- tafsir: `serbian-mokhtasar` (Serbian Mokhtasar) · 6236/6236 ayahs
- translation: `serbian_rwwad` (Serbian Translation - Rowwad Translation Center)

</details>

<details><summary><b>Sinhala</b> · සිංහල · السنهالية (3)</summary>

- tafsir: `quranhub-si.mukhtasar` (المختصر في التفسير) · 6218/6236 ayahs
- tafsir: `sinhalese-mokhtasar` (Sinhalese Mokhtasar) · 6236/6236 ayahs
- translation: `sinhalese_mahir` (Sinhalese Translation - Rowwad Translation Center)

</details>

<details><summary><b>Somali</b> · Soomaali · الصومالية (1)</summary>

- translation: `somali_yacob` (Somali Translation - Abdullah Hasan Yaqoub)

</details>

<details><summary><b>Spanish</b> · Español · الإسبانية (13)</summary>

- tafsir: `quranhub-es.baghawi` (تفسير البغوي) · 6236/6236 ayahs
- tafsir: `quranhub-es.ibnkathir` (تفسير ابن كثير) · 6197/6236 ayahs
- tafsir: `quranhub-es.jalalayn` (تفسير الجلالين) · 6236/6236 ayahs
- tafsir: `quranhub-es.muyassar` (التفسير الميسر المجمع) · 6236/6236 ayahs
- tafsir: `quranhub-es.qurtubi` (تفسير القرطبي) · 6176/6236 ayahs
- tafsir: `quranhub-es.saddi` (تفسير السعدي) · 6236/6236 ayahs
- tafsir: `quranhub-es.tabari` (تفسير الطبري) · 6236/6236 ayahs
- tafsir: `quranhub-es.tanwiralmiqbas` (تنوير المقباس من تفسير بن عباس) · 6236/6236 ayahs
- tafsir: `quranhub-es.wasit` (التفسير الوسيط) · 6236/6236 ayahs
- tafsir: `spanish-mokhtasar` (Spanish Abridged Explanation of the Quran) · 6236/6236 ayahs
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

- tafsir: `quranhub-tl.mukhtasar` (المختصر في التفسير) · 6212/6236 ayahs
- tafsir: `tagalog-mokhtasar` (Filipino (Tagalog) Al-Mukhtasar in interpreting the Noble Quran) · 6236/6236 ayahs
- translation: `tagalog_rwwad` (Filipino Translation (Tagalog) - Rowwad Translation Center)

</details>

<details><summary><b>Tajik</b> · Тоҷикӣ · الطاجيكية (1)</summary>

- translation: `tajik_arifi` (Tajiki Translation - Rowwad Translation Center)

</details>

<details><summary><b>Tamil</b> · தமிழ் · التاميلية (5)</summary>

- tafsir: `quranhub-ta.mukhtasar` (المختصر في التفسير) · 6223/6236 ayahs
- tafsir: `tamil-mokhtasar` (Tamil Mokhtasar) · 6236/6236 ayahs
- translation: `tamil_baqavi` (Tamil Translation - Abdulhamid Baqawi)
- translation: `tamil_omar` (Tamil Translation - Omar Sharif)
- translation: `tamil_omar_brief` (Tamil Translation - Omar Sharif - Abridged Version)

</details>

<details><summary><b>Telugu</b> · తెలుగు · التيلوغوية (3)</summary>

- tafsir: `quranhub-te.mukhtasar` (المختصر في التفسير) · 6221/6236 ayahs
- tafsir: `telugu-mokhtasar` (Telugu Mokhtasar) · 6236/6236 ayahs
- translation: `telugu_muhammad` (Telugu Translation - Abdurrahim ibn Muhammad)

</details>

<details><summary><b>Thai</b> · ไทย · التايلاندية (3)</summary>

- tafsir: `quranhub-th.mukhtasar` (المختصر في التفسير) · 6212/6236 ayahs
- tafsir: `thai-mokhtasar` (Thai Mokhtasar) · 6236/6236 ayahs
- translation: `thai_rwwad` (Thai Translation - Rowwad Translation Center)

</details>

<details><summary><b>Turkish</b> · Türkçe · التركية (15)</summary>

- tafsir: `quranhub-tr.baghawi` (تفسير البغوي) · 6236/6236 ayahs
- tafsir: `quranhub-tr.ibnkathir` (تفسير ابن كثير) · 6197/6236 ayahs
- tafsir: `quranhub-tr.jalalayn` (تفسير الجلالين) · 6236/6236 ayahs
- tafsir: `quranhub-tr.muyassar` (التفسير الميسر المجمع) · 6236/6236 ayahs
- tafsir: `quranhub-tr.qurtubi` (تفسير القرطبي) · 6176/6236 ayahs
- tafsir: `quranhub-tr.saddi` (تفسير السعدي) · 6236/6236 ayahs
- tafsir: `quranhub-tr.tabari` (تفسير الطبري) · 6236/6236 ayahs
- tafsir: `quranhub-tr.tanwiralmiqbas` (تنوير المقباس من تفسير بن عباس) · 6236/6236 ayahs
- tafsir: `quranhub-tr.wasit` (التفسير الوسيط) · 6236/6236 ayahs
- tafsir: `tr-tafsir-ibne-kathir` (Tafsir Ibne Kathir) · 6236/6236 ayahs
- tafsir: `turkish-mokhtasar` (Turkish Al-Mukhtasar in Interpreting the Noble Quran) · 6236/6236 ayahs
- tafsir: `turkish-tafsir-as-saadi-turkish` (Tafsir As-Saadi - Turkish) · 6236/6236 ayahs
- translation: `turkish_rwwad` (Turkish Translation - Rowwad Translation Center)
- translation: `turkish_shaban` (Turkish Translation - Shaaban British)
- translation: `turkish_shahin` (Turkish Translation - Dr. Ali Ozek and others)

</details>

<details><summary><b>Urdu</b> · اردو · الأردية (19)</summary>

- tafsir: `quranhub-ur.baghawi` (تفسير البغوي) · 6236/6236 ayahs
- tafsir: `quranhub-ur.bayanulquran` (بيان القرآن) · 5073/6236 ayahs
- tafsir: `quranhub-ur.ibnkathir` (تفسير ابن كثير) · 6197/6236 ayahs
- tafsir: `quranhub-ur.jalalayn` (تفسير الجلالين) · 6236/6236 ayahs
- tafsir: `quranhub-ur.muyassar` (التفسير الميسر المجمع) · 6236/6236 ayahs
- tafsir: `quranhub-ur.qurtubi` (تفسير القرطبي) · 6176/6236 ayahs
- tafsir: `quranhub-ur.saddi` (تفسير السعدي) · 6236/6236 ayahs
- tafsir: `quranhub-ur.tabari` (تفسير الطبري) · 6236/6236 ayahs
- tafsir: `quranhub-ur.tanwiralmiqbas` (تنوير المقباس من تفسير بن عباس) · 6236/6236 ayahs
- tafsir: `quranhub-ur.wasit` (التفسير الوسيط) · 6236/6236 ayahs
- tafsir: `tafseer-ibn-e-kaseer-urdu` (Tafsir Ibn Kathir) · 6236/6236 ayahs
- tafsir: `tafsir-bayan-ul-quran` (Tafsir Bayan ul Quran) · 6193/6236 ayahs
- tafsir: `tafsir-fe-zalul-quran-syed-qatab` (Fi Zilal al-Quran) · 6236/6236 ayahs
- tafsir: `tazkiru-quran-ur` (Tazkirul Quran(Maulana Wahiduddin Khan)) · 6236/6236 ayahs
- tafsir: `ur-tafseer-ibn-e-kaseer` (Tafsir Ibn Kathir) · 6236/6236 ayahs
- tafsir: `ur-tafsir-as-saadi-urdu` (Tafsir As-Saadi - Urdu) · 6236/6236 ayahs
- tafsir: `ur-tafsir-bayan-ul-quran` (Tafsir Bayan ul Quran) · 6193/6236 ayahs
- tafsir: `ur-tazkirul-quran` (Tazkirul Quran(Maulana Wahiduddin Khan)) · 6236/6236 ayahs
- translation: `urdu_junagarhi` (Urdu Translation - Muhammad Junagarhi)

</details>

<details><summary><b>Uyghur</b> · ئۇيغۇرچە · الأويغورية (3)</summary>

- tafsir: `quranhub-ug.mukhtasar` (المختصر في التفسير) · 6163/6236 ayahs
- tafsir: `uyghur-mokhtasar` (Uyghur Mokhtasar) · 6236/6236 ayahs
- translation: `uyghur_saleh` (Uyghur Translation - Muhammad Saleh)

</details>

<details><summary><b>Uzbek</b> · O'zbekcha · الأوزبكية (4)</summary>

- tafsir: `quranhub-uz.mukhtasar` (المختصر في التفسير) · 6212/6236 ayahs
- tafsir: `uzbek-mokhtasar` (Uzbek Mokhtasar) · 6236/6236 ayahs
- translation: `uzbek_mansour` (Uzbek Translation - Alaauddin Mansour)
- translation: `uzbek_rwwad` (Uzbek Translation - Rowwad Translation Center)

</details>

<details><summary><b>Vietnamese</b> · Tiếng Việt · الفيتنامية (3)</summary>

- tafsir: `quranhub-vi.mukhtasar` (المختصر في التفسير) · 6221/6236 ayahs
- tafsir: `vietnamese-mokhtasar` (Vietnamese Al-Mukhtasar in interpreting the Noble Quran) · 6236/6236 ayahs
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
