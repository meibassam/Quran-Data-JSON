# 📖 Quran JSON: 201 Tafsirs + 87 Translations in 62 Languages | القرآن الكريم JSON: تفاسير وترجمات معاني

[![Tafsirs](https://img.shields.io/badge/Tafsirs-201-orange.svg)](./tafsir/) [![Translations](https://img.shields.io/badge/Translations-87-blue.svg)](./translation/) [![Languages](https://img.shields.io/badge/Languages-62-success.svg)](#-languages--اللغات) ![Ayahs](https://img.shields.io/badge/Ayahs-6236-success.svg) ![Format](https://img.shields.io/badge/Format-JSON-lightgrey.svg)

[![Views](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fmeibassam%2FQuran-Data-JSON%2Ftraffic%2Ftraffic.json&query=%24.views.total&label=Views%20since%20Dec%202026&color=blue)](https://github.com/meibassam/Quran-Data-JSON/blob/traffic/traffic.json) [![Downloads](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fmeibassam%2FQuran-Data-JSON%2Ftraffic%2Ftraffic.json&query=%24.clones.total&label=Downloads%20(git%20clones)&color=brightgreen)](https://github.com/meibassam/Quran-Data-JSON/blob/traffic/traffic.json) [![Unique visitors](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fmeibassam%2FQuran-Data-JSON%2Ftraffic%2Ftraffic.json&query=%24.views.unique_14d&label=Unique%20visitors%20(14%20days)&color=blue)](https://github.com/meibassam/Quran-Data-JSON/blob/traffic/traffic.json) [![Unique cloners](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fmeibassam%2FQuran-Data-JSON%2Ftraffic%2Ftraffic.json&query=%24.clones.unique_14d&label=Unique%20cloners%20(14%20days)&color=brightgreen)](https://github.com/meibassam/Quran-Data-JSON/blob/traffic/traffic.json) [![Stars](https://img.shields.io/github/stars/meibassam/Quran-Data-JSON?style=flat)](https://github.com/meibassam/Quran-Data-JSON/stargazers) [![Forks](https://img.shields.io/github/forks/meibassam/Quran-Data-JSON?style=flat)](https://github.com/meibassam/Quran-Data-JSON/network/members) ![Repo size](https://img.shields.io/github/repo-size/meibassam/Quran-Data-JSON) ![Last commit](https://img.shields.io/github/last-commit/meibassam/Quran-Data-JSON/main)

أكبر مجموعة مفتوحة لبيانات القرآن الكريم بصيغة **JSON**: **201 تفسيرا** و**87 ترجمة لمعاني القرآن** بـ **62 لغة**، تغطي السور الـ 114 كلها، مع تقسيم موضوعي لآيات القرآن. جاهزة لتطبيقات الجوال، ومواقع الويب، والخوادم (Node.js وPython وغيرها)، ومشاريع الذكاء الاصطناعي ومعالجة اللغة.

The largest open **Quran JSON** dataset on GitHub: **201 tafsirs (Quran commentaries / tafseer)** and **87 Quran translations** in **62 languages**, covering the 114 surahs (chapters) of the Quran, plus a topical division of the Quran. Free to use in Quran apps, websites, REST APIs, chatbots, RAG pipelines and NLP / AI datasets. No API key, no database: just JSON files you can fetch directly.

---

## 📦 Contents | المحتويات

| Folder | المحتوى | Content |
|---|---|---|
| [`tafsir/`](./tafsir/) | 166 تفسيرا بـ 34 لغة، ملف لكل سورة | 166 tafsirs in 34 languages, one file per surah |
| [`irab/`](./irab/) | 9 كتب في إعراب القرآن | 9 books of Quran grammatical analysis (I'rab) |
| [`gharib/`](./gharib/) | 15 كتابا في غريب القرآن ومعانيه | 15 books of Quran word meanings (Gharib and Ma'ani) |
| [`ahkam/`](./ahkam/) | 8 كتب في أحكام القرآن | 8 books of Quran legal rulings (Ahkam) |
| [`asbab-al-nuzul/`](./asbab-al-nuzul/) | كتابان في أسباب النزول | 2 books of occasions of revelation |
| [`nasikh-mansukh/`](./nasikh-mansukh/) | كتاب في الناسخ والمنسوخ | 1 book on abrogation |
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

**`tafsir/<lang>/<tafsir-id>/<NNN>.json`**: one surah of one tafsir (`NNN` = surah number, `001`..`114`). Most tafsirs cover all 114 surahs; the `surahs` field in the index gives the number for each one (أغلب التفاسير تغطي السور الـ114 كلها، وحقل `surahs` في الفهرس يذكر العدد لكل تفسير). Every translation covers all 6,236 ayahs except 3 whose source lost a few ayahs (`afar_hamza` 6234, `lingala_zakaria` and `lithuanian_rwwad` 6235 each; see the note in [`translation/index.json`](./translation/index.json)) (كل ترجمة تغطي الآيات كلها عدا 3 ترجمات فقد مصدرها آيات قليلة). A tafsir may not: some books explain only selected ayahs or difficult words, some sources have gaps. The `ayahs` field in the index and the count in the full list below show how many ayahs each tafsir has text for (عدد الآيات التي لها شرح في كل تفسير مذكور في الفهرس وفي القائمة أدناه). Ayah keys are ayah numbers. Some tafsirs explain a group of ayahs together; in most of them the same text is repeated under every ayah of the group, in some it sits under the first ayah of the group only (بعض التفاسير تشرح عدة آيات معا: في أكثرها يتكرر النص تحت كل آية من المجموعة، وفي بعضها يوضع تحت أول آية فقط).

The books of I'rab, Gharib, Ahkam, Asbab al-Nuzul and Nasikh have their own folders with the same layout (`<folder>/<lang>/<id>/<NNN>.json`) and their own `index.json`. `tafsir/index.json` still lists all 201 books, and each entry has a `category` field and its `path` (كتب الإعراب والغريب والأحكام وأسباب النزول والناسخ والمنسوخ في مجلدات خاصة بنفس الترتيب ولكل مجلد `index.json`. والفهرس `tafsir/index.json` ما زال يضم الكتب الـ 201 كلها، ولكل كتاب حقل `category` يبين نوعه وحقل `path` يبين مكانه):

| `category` = folder | النوع | Type | Books |
|---|---|---|---|
| `tafsir` | التفسير | Tafsir (commentary) | 166 |
| `irab` | إعراب القرآن | I'rab (grammatical analysis) | 9 |
| `gharib` | غريب القرآن ومعانيه | Gharib and Ma'ani (word meanings) | 15 |
| `ahkam` | أحكام القرآن | Ahkam (legal rulings) | 8 |
| `asbab-al-nuzul` | أسباب النزول | Asbab al-Nuzul (occasions of revelation) | 2 |
| `nasikh-mansukh` | الناسخ والمنسوخ | Al-Nasikh wal-Mansukh (abrogation) | 1 |

```json
{"tafsir":"تفسير ابن كثير","author":"Ibn Kathir | ابن كثير","language":"ar","surah":1,"ayahs":{"1":"...","2":"..."}}
```

**`translation/<lang>/<translation-id>.json`**: a full translation. Keys are `surah:ayah`; `notes` holds the translator footnotes when present. `meta` also has `version` in the QuranEnc files; the 9 files from fawazahmed0/quran-api have `author` instead of `title` and no `version`.

```json
{"meta":{"source":"QuranEnc","title":"English Translation - Noor International Center","version":"1.1.2","language":"en"},"ayahs":{"1:1":"In the name of Allah, ..."},"notes":{}}
```

**`quran-with-8-tafsirs/NNN_surah-name.json`**: Arabic ayah text with 8 tafsirs: التفسير الميسر، تفسير السعدي، تفسير ابن كثير، الوسيط لطنطاوي، تفسير البغوي، تفسير القرطبي، تفسير الطبري، تفسير الجلالين.

```json
{"surah":"الفاتحة","number":1,"ayahs":[{"ayah_number":1,"text":"بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ","tafsir":[{"type":"التفسير الميسر","text":"..."}]}]}
```

Ayah numbering follows the standard Madani mushaf (6,236 ayahs). The indexes [`tafsir/index.json`](./tafsir/index.json) and [`translation/index.json`](./translation/index.json) list every item with its language, name, ayah count and path.

## 🌍 Languages | اللغات

| Language | Native | In its language · بلغتها | Tafsirs | Translations |
|---|---|---|---|---|
| Arabic Quran (`ar`) | العربية | القرآن بالعربية | [148](./tafsir/ar/) | – |
| English Quran (`en`) | English | Quran in English | [7](./tafsir/en/) | [3](./translation/en/) |
| Afar Quran (`aa`) | Qafaraf | Qur'aan · Qafaraf | – | [1](./translation/aa/) |
| Akan (Asante) Quran (`ak`) | Akan | Kur'an · Akan | – | [1](./translation/ak/) |
| Albanian Quran (`sq`) | Shqip | Kurani në shqip | [1](./tafsir/sq/) | [2](./translation/sq/) |
| Amharic Quran (`am`) | አማርኛ | ቁርኣን በአማርኛ | – | [2](./translation/am/) |
| Assamese Quran (`as`) | অসমীয়া | অসমীয়াত কোৰআন | [1](./tafsir/as/) | [1](./translation/as/) |
| Azerbaijani Quran (`az`) | Azərbaycanca | Quran Azərbaycan dilində | [1](./tafsir/az/) | [1](./translation/az/) |
| Bengali (Bangla) Quran (`bn`) | বাংলা | বাংলায় কুরআন | [4](./tafsir/bn/) | [1](./translation/bn/) |
| Bosnian Quran (`bs`) | Bosanski | Kur'an na bosanskom | [1](./tafsir/bs/) | [2](./translation/bs/) |
| Cebuano Quran (`ceb`) | Cebuano | Quran sa Binisaya | – | [1](./translation/ceb/) |
| Chinese Quran (`zh`) | 中文 | 古兰经 中文 | [1](./tafsir/zh/) | [2](./translation/zh/) |
| Croatian Quran (`hr`) | Hrvatski | Kur'an na hrvatskom | – | [1](./translation/hr/) |
| Dutch Quran (`nl`) | Nederlands | Koran in het Nederlands | – | [1](./translation/nl/) |
| French Quran (`fr`) | Français | Coran en français | [1](./tafsir/fr/) | [2](./translation/fr/) |
| Fula (Fulani) Quran (`ff`) | Fulfulde | Alkur'aana · Fulfulde | [1](./tafsir/ff/) | [1](./translation/ff/) |
| Georgian Quran (`ka`) | ქართული | ყურანი ქართულად | – | [1](./translation/ka/) |
| German Quran (`de`) | Deutsch | Koran auf Deutsch | [1](./tafsir/de/) | [2](./translation/de/) |
| Gujarati Quran (`gu`) | ગુજરાતી | ગુજરાતીમાં કુરાન | – | [1](./translation/gu/) |
| Hausa Quran (`ha`) | Hausa | Alƙur'ani da Hausa | – | [1](./translation/ha/) |
| Hindi Quran (`hi`) | हिन्दी | हिंदी में क़ुरआन | [1](./tafsir/hi/) | [1](./translation/hi/) |
| Indonesian Quran (`id`) | Bahasa Indonesia | Al-Qur'an dalam Bahasa Indonesia | [2](./tafsir/id/) | [3](./translation/id/) |
| Italian Quran (`it`) | Italiano | Corano in italiano | [1](./tafsir/it/) | [1](./translation/it/) |
| Japanese Quran (`ja`) | 日本語 | クルアーン 日本語訳 | [1](./tafsir/ja/) | [1](./translation/ja/) |
| Kannada Quran (`kn`) | ಕನ್ನಡ | ಕನ್ನಡದಲ್ಲಿ ಕುರಾನ್ | – | [1](./translation/kn/) |
| Khmer (Cambodian) Quran (`km`) | ខ្មែរ | គម្ពីរគូរ៉ាន ភាសាខ្មែរ | [1](./tafsir/km/) | [2](./translation/km/) |
| Kinyarwanda Quran (`rw`) | Ikinyarwanda | Korowani mu Kinyarwanda | – | [1](./translation/rw/) |
| Kirundi Quran (`rn`) | Ikirundi | Qur'ani · Ikirundi | – | [1](./translation/rn/) |
| Kurdish Quran (`ku`) | Kurdî / کوردی | Quran bi Kurdî · قورئان بە کوردی | [2](./tafsir/ku/) | [1](./translation/ku/) |
| Kyrgyz Quran (`ky`) | Кыргызча | Куран кыргызча | [1](./tafsir/ky/) | [1](./translation/ky/) |
| Lingala Quran (`ln`) | Lingála | Kurani na Lingala | – | [1](./translation/ln/) |
| Lithuanian Quran (`lt`) | Lietuvių | Koranas lietuviškai | – | [1](./translation/lt/) |
| Macedonian Quran (`mk`) | Македонски | Куран на македонски | – | [1](./translation/mk/) |
| Maguindanao Quran (`mdh`) | Maguindanaon | Qur'an · Maguindanaon | – | [1](./translation/mdh/) |
| Malay Quran (`ms`) | Bahasa Melayu | Al-Quran dalam Bahasa Melayu | – | [1](./translation/ms/) |
| Malayalam Quran (`ml`) | മലയാളം | മലയാളത്തിൽ ഖുർആൻ | [1](./tafsir/ml/) | [1](./translation/ml/) |
| Mossi (Mooré) Quran (`mos`) | Mooré | Kur'aana · Mooré | – | [1](./translation/mos/) |
| N'Ko Quran (`nqo`) | ߒߞߏ | Quran · ߒߞߏ | – | [1](./translation/nqo/) |
| Oromo Quran (`om`) | Afaan Oromoo | Qur'aana Afaan Oromootiin | – | [2](./translation/om/) |
| Pashto Quran (`ps`) | پښتو | قرآن په پښتو | [1](./tafsir/ps/) | [1](./translation/ps/) |
| Persian (Farsi) Quran (`fa`) | فارسی | قرآن به فارسی | [2](./tafsir/fa/) | [1](./translation/fa/) |
| Portuguese Quran (`pt`) | Português | Alcorão em português | – | [1](./translation/pt/) |
| Punjabi Quran (`pa`) | ਪੰਜਾਬੀ | ਪੰਜਾਬੀ ਵਿੱਚ ਕੁਰਆਨ | – | [1](./translation/pa/) |
| Romanian Quran (`ro`) | Română | Coranul în limba română | – | [1](./translation/ro/) |
| Russian Quran (`ru`) | Русский | Коран на русском | [3](./tafsir/ru/) | [7](./translation/ru/) |
| Serbian Quran (`sr`) | Srpski | Kur'an na srpskom | [1](./tafsir/sr/) | [1](./translation/sr/) |
| Sinhala Quran (`si`) | සිංහල | සිංහලෙන් කුර්ආනය | [1](./tafsir/si/) | [1](./translation/si/) |
| Somali Quran (`so`) | Soomaali | Quraanka af Soomaali | – | [1](./translation/so/) |
| Spanish Quran (`es`) | Español | Corán en español | [1](./tafsir/es/) | [3](./translation/es/) |
| Swahili Quran (`sw`) | Kiswahili | Qur'ani kwa Kiswahili | – | [2](./translation/sw/) |
| Swedish Quran (`sv`) | Svenska | Koranen på svenska | – | [1](./translation/sv/) |
| Tagalog (Filipino) Quran (`tl`) | Tagalog | Quran sa Tagalog | [1](./tafsir/tl/) | [1](./translation/tl/) |
| Tajik Quran (`tg`) | Тоҷикӣ | Қуръон бо забони тоҷикӣ | – | [1](./translation/tg/) |
| Tamil Quran (`ta`) | தமிழ் | தமிழில் குர்ஆன் | [1](./tafsir/ta/) | [3](./translation/ta/) |
| Telugu Quran (`te`) | తెలుగు | తెలుగులో ఖురాన్ | [1](./tafsir/te/) | [1](./translation/te/) |
| Thai Quran (`th`) | ไทย | อัลกุรอานภาษาไทย | [1](./tafsir/th/) | [1](./translation/th/) |
| Turkish Quran (`tr`) | Türkçe | Kur'an-ı Kerim Türkçe meali | [3](./tafsir/tr/) | [3](./translation/tr/) |
| Urdu Quran (`ur`) | اردو | قرآن اردو ترجمہ | [5](./tafsir/ur/) | [1](./translation/ur/) |
| Uyghur Quran (`ug`) | ئۇيغۇرچە | ئۇيغۇرچە قۇرئان | [1](./tafsir/ug/) | [1](./translation/ug/) |
| Uzbek Quran (`uz`) | O'zbekcha | Qur'on o'zbek tilida | [1](./tafsir/uz/) | [2](./translation/uz/) |
| Vietnamese Quran (`vi`) | Tiếng Việt | Kinh Qur'an tiếng Việt | [1](./tafsir/vi/) | [1](./translation/vi/) |
| Yoruba Quran (`yo`) | Yorùbá | Al-Kurani ni ede Yoruba | – | [1](./translation/yo/) |

## 📚 Full list | القائمة الكاملة

<details><summary><b>Arabic</b> · العربية · العربية (148)</summary>

**التفسير · Tafsir (commentary)** (113)

- tafsir: `abu-bakr-jabir-al-jazairi` (Abu Bakr Jabir Al-Jazairi) · 6234/6236 ayahs · Source gap: the source has no text for 57:26-27; 57:28 is explained together with 57:29 (the same text is under both) | نقص في المصدر: لا يوجد نص للآيتين 57:26-27؛ والآية 57:28 شرحت مع الآية 57:29 (النص نفسه تحت الآيتين)
- tafsir: `adwa-al-bayan` (Adwa' Al-Bayan) · 2320/6236 ayahs · Partial by design: the author did not comment on every ayah | ناقص بطبيعة الكتاب: المؤلف لم يشرح كل آية
- tafsir: `al-bahr-al-muhit` (Al-Bahr Al-Muhit) · 6236/6236 ayahs
- tafsir: `al-durr-al-manthur` (Al-Durr Al-Manthur) · 5287/6236 ayahs · Partial by design: the author did not comment on every ayah | ناقص بطبيعة الكتاب: المؤلف لم يشرح كل آية
- tafsir: `al-kashshaf-al-zamakhshari` (Al-Kashshaf Al-Zamakhshari) · 6228/6236 ayahs · Source gap: 8 ayahs had only a number instead of text in the source | نقص في المصدر: 8 آيات كان مكانها رقم فقط بدل النص
- tafsir: `al-lubab-fi-ulum-al-kitab` (Al Lubab fi Ulum Al Kitab) · 6236/6236 ayahs
- tafsir: `al-muharrar-al-wajiz-ibn-atiyyah` (Al-Muharrar Al-Wajiz Ibn Atiyyah) · 6236/6236 ayahs
- tafsir: `ar-tafseer-al-qurtubi` (Tafseer Al Qurtubi) · 6236/6236 ayahs
- tafsir: `ar-tafseer-tahrir-al-tanwir` (Tafsir al-Tahrir wa al-Tanwir) · 6236/6236 ayahs
- tafsir: `ar-tafsir-al-baghawi` (Tafseer Al-Baghawi) · 6236/6236 ayahs
- tafsir: `ar-tafsir-al-jalalayn` (Tafsir Jalalayn) · 6222/6236 ayahs · Grouped: 14 ayahs have no entry of their own; 11 of them are quoted in the nearest entry before them, 55:40 in the entry of 55:41, and 69:41 and 74:20 are not quoted in the entries next to them | مجمع: 14 آية ليس لها مدخل مستقل؛ 11 منها مذكورة في أقرب مدخل قبلها، و55:40 في مدخل 55:41، أما 69:41 و74:20 فغير مذكورتين في المدخلين المجاورين
- tafsir: `ar-tafsir-al-jami-al-wajiz` (Tafsir Al-Jami' Al-Wajiz) · 6236/6236 ayahs
- tafsir: `ar-tafsir-al-mukhtasar` (Arabic Al-Mukhtasar in interpreting the Noble Quran) · 6236/6236 ayahs
- tafsir: `ar-tafsir-al-tabari` (Tafsir al-Tabari) · 6236/6236 ayahs
- tafsir: `ar-tafsir-al-tha-alibi` (Al-Kashf wal-Bayan (Al-Tha'labi)) · 6236/6236 ayahs
- tafsir: `ar-tafsir-al-tha-alibi-527` (Tafsir Al-Tha'alibi) · 6236/6236 ayahs
- tafsir: `ar-tafsir-al-wasit` (Tafsir Al Wasit) · 6236/6236 ayahs
- tafsir: `ar-tafsir-as-saadi` (Tafsir As-Saadi) · 6236/6236 ayahs
- tafsir: `ar-tafsir-ibn-kathir` (Tafsir Ibn Kathir) · 6236/6236 ayahs
- tafsir: `ar-tafsir-muyassar` (Tafsir Muyassar) · 6236/6236 ayahs
- tafsir: `baghawi` (تفسير البغوي) · 6236/6236 ayahs
- tafsir: `fath-al-bayan-li-al-qanuji` (Fath Al-Bayan li Al-Qanuji) · 6184/6236 ayahs · Some ayahs have no separate entry in the source; some are explained with the ayah before them | بعض الآيات ليس لها شرح مستقل في المصدر، وبعضها شرح مع الآية التي قبلها
- tafsir: `fath-al-qadir-al-shawkani` (Fath Al-Qadir Al-Shawkani) · 6236/6236 ayahs
- tafsir: `ibn-kathir` (تفسير ابن كثير) · 6236/6236 ayahs
- tafsir: `jalalayn` (تفسير الجلالين) · 6236/6236 ayahs
- tafsir: `jamia-al-bayan-aliji` (Jamia Al-Bayan AlIji) · 6236/6236 ayahs
- tafsir: `mahasin-al-ta-wil-al-qasimi` (Mahasin Al-Ta'wil Al-Qasimi) · 6236/6236 ayahs
- tafsir: `mawsoo-at-al-tafsir-al-ma-thoor` (Mawsoo'at Al-Tafsir Al-Ma'thoor) · 6236/6236 ayahs
- tafsir: `muyassar` (التفسير الميسر) · 6236/6236 ayahs
- tafsir: `nazam-al-durar-al-biqa-i` (Nazam Al-Durar Al-Biqa'i) · 6236/6236 ayahs
- tafsir: `quranhub-ar.sabouni` (مختصر تفسير ابن كثير) · 1905/6236 ayahs · Explained by passages: 4331 of the 6236 ayahs have no entry of their own; at least 4033 of them are quoted in the entry of the passage before them | مقسم بالمقاطع: 4331 آية من 6236 ليس لها مدخل مستقل، منها 4033 على الأقل مذكورة في مدخل المقطع الذي قبلها
- tafsir: `quranhub-ar.suyuti` (الدر المنثور في التفسير بالمأثور) · 2079/6236 ayahs · Partial by design: the author did not comment on every ayah | ناقص بطبيعة الكتاب: المؤلف لم يشرح كل آية
- tafsir: `qurtubi` (تفسير القرطبي) · 6236/6236 ayahs
- tafsir: `saadi` (تفسير السعدي) · 6236/6236 ayahs
- tafsir: `tabari` (تفسير الطبري) · 6236/6236 ayahs
- tafsir: `tadabbur-wa-amal` (Tadabbur wa 'Amal) · 6236/6236 ayahs
- tafsir: `tafsir-abi-al-su-ood` (Tafsir Abi Al-Suaood) · 6236/6236 ayahs
- tafsir: `tafsir-al-alusi` (Tafsir Al-Alusi) · 6236/6236 ayahs
- tafsir: `tafsir-al-mawardi` (Tafsir Al-Mawardi) · 6236/6236 ayahs
- tafsir: `tafsir-al-nasafi` (Tafsir Al-Nasafi) · 6159/6236 ayahs · 77 ayahs have no entry in the source; 54:39 is quoted in the entry of 54:40, the other 76 are not quoted in the entries next to them, and 45 of these 76 repeat word for word an ayah found elsewhere in the Quran | 77 آية ليس لها مدخل في المصدر؛ 54:39 مذكورة في مدخل 54:40، والـ76 الباقية غير مذكورة في المدخلين المجاورين، و45 منها نصها مطابق حرفا بحرف لآية أخرى في القرآن
- tafsir: `tafsir-al-razi` (Tafsir Al-Razi) · 6236/6236 ayahs
- tafsir: `tafsir-al-samarqandi` (Tafsir Al-Samarqandi) · 6236/6236 ayahs
- tafsir: `tafsir-ibn-abi-zamanin` (Tafsir Ibn Abi Zamanin) · 5179/6236 ayahs · 1057 ayahs have no entry in the source; at least 136 of them are quoted in the nearest entry before them, and at least 4 in the nearest entry after them | 1057 آية ليس لها مدخل في المصدر؛ منها 136 على الأقل مذكورة في أقرب مدخل قبلها، و4 على الأقل في أقرب مدخل بعدها
- tafsir: `tafsir-ibn-al-jawzi` (Tafsir Ibn Al-Jawzi) · 6236/6236 ayahs
- tafsir: `tafsir-ibn-al-qayyim` (Tafsir Ibn Al-Qayyim) · 2064/6236 ayahs · Partial by design: the author did not comment on every ayah | ناقص بطبيعة الكتاب: المؤلف لم يشرح كل آية
- tafsir: `tafsir-ibn-juzay` (Tafsir Ibn Juzay) · 5439/6236 ayahs · 797 ayahs have no entry in the source; at least 4 of them are quoted in the nearest entry before them, and at least 1 (32:1) in the nearest entry after it | 797 آية ليس لها مدخل في المصدر؛ منها 4 على الأقل مذكورة في أقرب مدخل قبلها، وواحدة على الأقل (32:1) في أقرب مدخل بعدها
- tafsir: `tafsir-makhi` (Tafsir Makhi) · 6219/6236 ayahs · Some ayahs have no separate entry in the source; some are explained with the ayah before them | بعض الآيات ليس لها شرح مستقل في المصدر، وبعضها شرح مع الآية التي قبلها
- tafsir: `wasit-tantawi` (تفسير الوسيط لطنطاوي) · 6236/6236 ayahs
- tafsir: `quranpedia-tafsir-27775` (آراء ابن حزم الظاهري في التفسير · أبو محمد علي بن أحمد بن سعيد بن حزم الأندلسي القرطبي الظاهري) · 228/6236 ayahs · 18 surahs
- tafsir: `quranpedia-tafsir-319` (أنوار التنزيل وأسرار التأويل · ناصر الدين أبو سعيد عبد الله بن عمر بن محمد الشيرازي البيضاو) · 6236/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-384` (أوضح التفاسير · محمد محمد عبد اللطيف بن الخطيب) · 5204/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-54` (أيسر التفاسير · أسعد محمود حومد) · 6106/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-559` (الأساس في التفسير · سعيد بن محمد ديب بن محمود حوَّى النعيمي) · 6233/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-475` (التفسير البسيط · أبو الحسن علي بن أحمد بن محمد بن علي الواحدي) · 4009/6236 ayahs · 110 surahs
- tafsir: `quranpedia-tafsir-361` (التفسير البياني لما في سورة النحل من دقائق المعاني · سامي وديع عبد الفتاح شحادة القدومي) · 131/6236 ayahs · 2 surahs
- tafsir: `quranpedia-tafsir-330` (التفسير الحديث · محمد عزة بن عبد الهادي دروزة) · 6111/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-333` (التفسير القرآني للقرآن · عبد الكريم يونس الخطيب) · 6236/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-306` (التفسير المنير · وهبة بن مصطفى الزحيلي الدمشقي) · 6236/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-320` (التفسير الواضح · محمد محمود حجازي) · 6236/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-70` (التفسير الوسيط · وهبة بن مصطفى الزحيلي الدمشقي) · 2706/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-462` (التقييد الكبير للبسيلي · أبو العباس أحمد بن محمد بن أحمد البسيلي التونسي) · 162/6236 ayahs · 4 surahs
- tafsir: `quranpedia-tafsir-27802` (التيسير في أحاديث التفسير · المكي الناصري) · 3966/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27787` (السراج المنير في الإعانة على معرفة بعض معاني كلام ربنا الحكيم الخبير · الشربيني) · 6231/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27808` (الصحيح المسبور من التفسير بالمأثور · بشير ياسين) · 4775/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27763` (الصراط المستقيم في تبيان القرآن الكريم · نور الدين أحمد بن محمد بن خضر العمري الشافعي الكازروني) · 6227/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27797` (العذب النمير من مجالس الشنقيطي في التفسير · الشنقيطي - العذب النمير) · 426/6236 ayahs · 5 surahs
- tafsir: `quranpedia-tafsir-27794` (المصحف المفسّر · فريد وجدي) · 6090/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27810` (المنتخب في تفسير القرآن الكريم · المنتخب) · 6120/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-335` (الموسوعة القرآنية · إبراهيم بن إسماعيل الأبياري) · 6236/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27762` (النهر الماد من البحر المحيط · أبو حيان أثير الدين محمد بن يوسف بن علي بن يوسف بن حيان الأن) · 6227/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-72` (الوجيز في تفسير الكتاب العزيز · أبو الحسن علي بن أحمد بن محمد بن علي الواحدي) · 6236/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-325` (بيان المعاني · عبد القادر بن ملّا حويش السيد محمود آل غازي العاني) · 6168/6236 ayahs · 112 surahs
- tafsir: `quranpedia-tafsir-149` (تفسير ابن أبي حاتم · أبو محمد عبد الرحمن بن محمد بن إدريس بن المنذر التميمي) · 3970/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27772` (تفسير ابن المنذر · ابن المنذر) · 288/6236 ayahs · 3 surahs
- tafsir: `quranpedia-tafsir-27774` (تفسير ابن خويز منداد · ابن خويزمنداد) · 91/6236 ayahs · 24 surahs
- tafsir: `quranpedia-tafsir-555` (تفسير ابن عرفة · أبو عبد الله محمد بن محمد ابن عرفة الورغمي التونسي المالكي) · 1430/6236 ayahs · 88 surahs
- tafsir: `quranpedia-tafsir-27765` (تفسير الإمام مالك · أبو عبد الله مالك بن أنس الأصبحي المدني) · 587/6236 ayahs · 96 surahs
- tafsir: `quranpedia-tafsir-547` (تفسير الراغب الأصفهاني · أبو القاسم الحسين بن محمد المعروف بالراغب الأصفهانى) · 675/6236 ayahs · 6 surahs
- tafsir: `quranpedia-tafsir-134` (تفسير السمعاني · أبو المظفر منصور بن محمد بن عبد الجبار المروزي السمعاني الشا) · 6014/6236 ayahs · 113 surahs
- tafsir: `quranpedia-tafsir-27767` (تفسير الشافعي · الشافعي أبو عبد الله محمد بن إدريس بن العباس بن عثمان بن شاف) · 302/6236 ayahs · 64 surahs
- tafsir: `quranpedia-tafsir-27803` (تفسير الشعراوي · الشعراوي) · 4874/6236 ayahs · 61 surahs
- tafsir: `quranpedia-tafsir-108` (تفسير العز بن عبد السلام · عز الدين عبد العزيز بن عبد السلام بن أبي القاسم بن الحسن الس) · 3712/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27770` (تفسير القرآن · الصنعاني) · 2099/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27804` (تفسير القرآن الكريم · محمد بن صالح بن محمد عثيمين المقبل الوهيبي التميمي) · 1154/6236 ayahs · 32 surahs
- tafsir: `quranpedia-tafsir-27805` (تفسير القرآن الكريم · عبد الله محمود شحاتة) · 6133/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-334` (تفسير المراغي · أحمد بن مصطفى المراغي) · 6236/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27791` (تفسير المنار · رشيد رضا) · 1648/6236 ayahs · 12 surahs
- tafsir: `quranpedia-tafsir-27759` (تفسير النسائي · أبو عبد الرحمن أحمد بن شعيب بن علي الخراساني) · 590/6236 ayahs · 106 surahs
- tafsir: `quranpedia-tafsir-27758` (تفسير سفيان الثوري · عبد الله سفيان بن سعيد بن مسروق الثوري الكوفي) · 634/6236 ayahs · 49 surahs
- tafsir: `quranpedia-tafsir-269` (تفسير مجاهد · أبو الحجاج مجاهد بن جبر التابعي المكي القرشي المخزومي) · 1537/6236 ayahs · 112 surahs
- tafsir: `quranpedia-tafsir-27755` (تفسير مقاتل بن سليمان · أبو الحسن مقاتل بن سليمان بن بشير الأزدي البلخى) · 6236/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27766` (تفسير يحيى بن سلام · يحيى بن سلام بن أبي ثعلبة) · 1880/6236 ayahs · 21 surahs
- tafsir: `quranpedia-tafsir-363` (تنوير المقباس من تفسير ابن عباس · محمد بن يعقوب بن محمد بن إبراهيم بن عمر) · 6185/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-1` (تيسير التفسير · إبراهيم القطان) · 6236/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-1575` (تيسير العلي القدير لاختصار تفسير ابن كثير · محمد نسيب بن عبد الرزاق بن محيي الدين الرفاعي الحلبي) · 1897/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27776` (جهود ابن عبد البر في التفسير · أبو عمر يوسف بن عبد الله بن محمد بن عبد البر النمري القرطبي) · 430/6236 ayahs · 87 surahs
- tafsir: `quranpedia-tafsir-27779` (جهود الإمام الغزالي في التفسير · أبو حامد محمد بن محمد  بن محمد الغزالي الطوسي الشافعي) · 873/6236 ayahs · 106 surahs
- tafsir: `quranpedia-tafsir-27782` (جهود القرافي في التفسير · أبو العباس شهاب الدين أحمد بن إدريس بن عبد الرحمن الصنهاجي ا) · 804/6236 ayahs · 103 surahs
- tafsir: `quranpedia-tafsir-27757` (حاشية الصاوي على تفسير الجلالين · أحمد بن محمد الصّاوي المالكي الخلوتي) · 6224/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-499` (حدائق الروح والريحان في روابي علوم القرآن · محمد الأمين بن عبد الله بن يوسف بن حسن الأرمي العلوي الهرري ) · 4931/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-336` (روح البيان · إسماعيل حقي بن مصطفى الإستانبولي الحنفي الخلوتي , المولى أبو) · 6236/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27798` (زهرة التفاسير · أبو زهرة) · 3225/6236 ayahs · 27 surahs
- tafsir: `quranpedia-tafsir-27801` (صفوة البيان لمعاني القرآن · حسنين مخلوف) · 4088/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-160` (صفوة التفاسير · محمد علي بن الشيخ جميل الصابوني الحلبي) · 6236/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-461` (غاية الأماني في تفسير الكلام الرباني · شهاب الدين أحمد بن إسماعيل بن عثمان الكوراني الشافعيّ ثم الح) · 1448/6236 ayahs · 62 surahs
- tafsir: `quranpedia-tafsir-337` (غرائب القرآن ورغائب الفرقان · نظام الدين الحسن بن محمد بن حسين القمي النيسابوري) · 6236/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27786` (فتح الرحمن بكشف ما يلتبس في القرآن · زكريا بن محمد بن أحمد بن زكريا الأنصاري) · 1111/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27806` (فتح الرحمن في تفسير القرآن · تعيلب) · 6018/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-557` (فتح الرحمن في تفسير القرآن · أبو اليمن مجير الدين عبد الرحمن بن محمد بن عبد الرحمن العليم) · 3093/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27756` (كشف التنزيل في تحقيق المباحث والتأويل · أبو بكر الحداد اليمني) · 6229/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-507` (لباب التأويل في معاني التنزيل · أبو الحسن علاء الدين علي بن محمد بن إبراهيم بن عمر الشيحي) · 6059/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27792` (مجالس التذكير من كلام الحكيم الخبير · عبد الحميد محمد بن باديس الصنهاجي) · 99/6236 ayahs · 15 surahs
- tafsir: `quranpedia-tafsir-299` (مراح لبيد لكشف معنى القرآن المجيد · محمد بن عمر نووي الجاوي البنتني إقليما) · 629/6236 ayahs · 114 surahs

**إعراب القرآن · I'rab (grammatical analysis)** (9)

- tafsir: `al-dur-al-masun-lil-samin-al-halabi` (Al Dur Al Masun Lil Samin Al Halabi) · 4596/6236 ayahs · Partial by design: the author did not comment on every ayah | ناقص بطبيعة الكتاب: المؤلف لم يشرح كل آية
- tafsir: `al-i-rab-al-muyassar` (Iraab Al-Muyassar) · 6236/6236 ayahs
- tafsir: `al-jadwal-fi-i-rab-al-quran` (Al Jadwal fi I'rab Al Quran) · 6236/6236 ayahs
- tafsir: `alrab-al-quran-li-da-as` (Alrab Al-Quran li-Da'as) · 6236/6236 ayahs
- tafsir: `i-rab-al-quran-li-al-darwish` (I'rab Al Quran li Al Darwish) · 6236/6236 ayahs
- tafsir: `quranpedia-e3rab-316` (إعراب القرآن · مجموعة من المؤلفين) · 6232/6236 ayahs · 113 surahs
- tafsir: `quranpedia-e3rab-318` (إعراب القرآن · أبو جعفر  أحمد بن محمد بن إسماعيل المصري النحوي) · 5911/6236 ayahs · 114 surahs
- tafsir: `quranpedia-e3rab-309` (التبيان في إعراب القرآن · أبو البقاء محبّ الدين عبد الله بن الحسين بن عبد الله العكبري) · 4992/6236 ayahs · 114 surahs
- tafsir: `quranpedia-e3rab-180` (المجتبى من مشكل إعراب القرآن الكريم · أحمد بن محمد الخراط) · 5928/6236 ayahs · 114 surahs

**غريب القرآن ومعانيه · Gharib and Ma'ani (word meanings)** (15)

- tafsir: `al-muyassar-fi-al-gharib` (Al-Muyassar fi Al-Gharib) · 5069/6236 ayahs · Partial by design: the author did not comment on every ayah | ناقص بطبيعة الكتاب: المؤلف لم يشرح كل آية
- tafsir: `quranhub-ar.maani` (معاني الكلمات) · 6236/6236 ayahs
- tafsir: `tahlil-kalimat-al-qur-an` (Tahlil Kalimat al-Qur'an) · 6236/6236 ayahs
- tafsir: `quranpedia-tafsir-323` (إيجاز البيان عن معاني القرآن · أبو القاسم محمود بن أبي الحسن (علي) بن الحسين النيسابورىّ ال) · 4730/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27784` (التبيان في تفسير غريب القرآن · أبو العباس) · 1925/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27761` (تذكرة الاريب في تفسير الغريب · جمال الدين أبو الفرج عبد الرحمن بن علي بن محمد الجوزي) · 3359/6236 ayahs · 113 surahs
- tafsir: `quranpedia-tafsir-409` (تفسير غريب القرآن - الكواري · كَامِلَة بنت محمد الكَوارِي) · 2228/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27764` (غريب القرآن · زيد بن علي) · 2327/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-341` (غريب القرآن · أبو محمد عبد الله بن مسلم بن قتيبة الدينَوَريّ) · 4051/6236 ayahs · 112 surahs
- tafsir: `quranpedia-tafsir-27760` (كتاب نزهة القلوب · أبى بكر السجستاني) · 1885/6236 ayahs · 111 surahs
- tafsir: `quranpedia-tafsir-348` (مجاز القرآن · أبو عبيدة معمر بن المثنى التيمى البصري) · 4783/6236 ayahs · 105 surahs
- tafsir: `quranpedia-tafsir-27768` (معاني القرآن · أبو زكريا يحيى بن زياد بن عبد الله بن منظور الديلمي الفراء) · 2953/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-27771` (معاني القرآن · الأخفش) · 1193/6236 ayahs · 107 surahs
- tafsir: `quranpedia-tafsir-546` (معاني القرآن وإعرابه للزجاج · أبو إسحاق  إبراهيم بن السري بن سهل) · 1812/6236 ayahs · 114 surahs
- tafsir: `quranpedia-tafsir-2013` (معاني الكلمات من كتاب السراج في بيان غريب القرآن · محمد الخضيري) · 3648/6236 ayahs · 114 surahs

**أحكام القرآن · Ahkam (legal rulings)** (8)

- tafsir: `quranpedia-tafsir-27773` (أحكام القرآن · الجصاص) · 955/6236 ayahs · 80 surahs
- tafsir: `quranpedia-tafsir-27780` (أحكام القرآن · ابن العربي) · 891/6236 ayahs · 101 surahs
- tafsir: `quranpedia-tafsir-27781` (أحكام القرآن · ابن الفرس) · 707/6236 ayahs · 83 surahs
- tafsir: `quranpedia-tafsir-78` (أحكام القرآن · أحمد بن الحسين بن علي بن موسى الخُسْرَوْجِردي الخراساني) · 198/6236 ayahs · 43 surahs
- tafsir: `quranpedia-tafsir-315` (أحكام القرآن للكيا الهراسي · علي بن محمد بن علي) · 1465/6236 ayahs · 64 surahs
- tafsir: `quranpedia-tafsir-328` (تفسير آيات الأحكام للسايس · محمد علي السايس) · 321/6236 ayahs · 29 surahs
- tafsir: `quranpedia-tafsir-900` (روائع البيان في تفسير آيات الأحكام · محمد علي بن الشيخ جميل الصابوني الحلبي) · 70/6236 ayahs · 21 surahs
- tafsir: `quranpedia-tafsir-183` (نيل المرام من تفسير آيات الأحكام · أبو الطيب محمد صديق خان بن حسن بن علي ابن لطف الله الحسيني ا) · 463/6236 ayahs · 35 surahs

**أسباب النزول · Asbab al-Nuzul (occasions of revelation)** (2)

- tafsir: `quranpedia-asbab-2919` (أسباب نزول القرآن - الواحدي · ) · 564/6236 ayahs · 82 surahs
- tafsir: `quranpedia-asbab-460` (المحرر في أسباب نزول القرآن من خلال الكتب التسعة · خالد بن سليمان المزيني) · 198/6236 ayahs · 59 surahs

**الناسخ والمنسوخ · Al-Nasikh wal-Mansukh (abrogation)** (1)

- tafsir: `quranpedia-nasekh-2391` (الإيضاح لناسخ القرآن ومنسوخه · أبو محمد مكي بن أبي طالب حَمّوش بن محمد بن مختار القيسي القي) · 182/6236 ayahs · 52 surahs

</details>

<details><summary><b>English</b> · English · الإنجليزية (10)</summary>

- tafsir: `en-al-jalalayn` (Al-Jalalayn) · 6236/6236 ayahs
- tafsir: `en-tafisr-ibn-kathir` (Tafsir Ibn Kathir) · 6236/6236 ayahs
- tafsir: `en-tafsir-al-tustari` (Tafsir al-Tustari) · 888/6236 ayahs · Partial by design: the author did not comment on every ayah | ناقص بطبيعة الكتاب: المؤلف لم يشرح كل آية
- tafsir: `en-tafsir-ibn-abbas` (Tanwîr al-Miqbâs min Tafsîr Ibn ‘Abbâs) · 6236/6236 ayahs
- tafsir: `en-tafsir-maarif-ul-quran` (Maarif-ul-Quran) · 6225/6236 ayahs · Source gap: the source has no text for the opening ayahs of 5 surahs (11 ayahs) | نقص في المصدر: لا يوجد نص لأوائل 5 سور (11 آية)
- tafsir: `en-tazkirul-quran` (Tazkirul Quran(Maulana Wahiduddin Khan)) · 6146/6236 ayahs · Grouped: 90 ayahs at the ends of 15 surahs have no text of their own; on quran.com they carried the commentary of the next surah, which was removed; in the Urdu edition of the same book (tazkiru-quran-ur) each of these 90 ayahs carries the same text as the ayah before it | مجمع: 90 آية في أواخر 15 سورة ليس لها نص مستقل؛ كان تحتها في quran.com شرح السورة التالية فحذف، وفي النسخة الأردية من الكتاب نفسه (tazkiru-quran-ur) نص كل واحدة منها هو نص الآية التي قبلها
- tafsir: `quranhub-en.mukhtasar` (المختصر في التفسير) · 6236/6236 ayahs
- translation: `english_hilali_khan` (English Translation - Hilali and Khan)
- translation: `english_rwwad` (English Translation - Rowwad Translation Center)
- translation: `english_saheeh` (English Translation - Noor International Center)

</details>

<details><summary><b>Afar</b> · Qafaraf · العفرية (1)</summary>

- translation: `afar_hamza` (Afar Translation - Mahmoud Abdulqader Hamza) · 6234/6236 ayahs · Source error: 35:11 and 35:12 are missing in the source (QuranEnc) and are left empty; the ayahs around them were shifted and are now re-aligned. 3:75 is in the source but glued to the end of 3:74; it was split out. Cyrillic look-alike letters typed inside Latin words in the source were replaced by the matching Latin letters | خطأ في المصدر: الآيتان 35:11 و35:12 مفقودتان في QuranEnc وتركتا فارغتين، وأعيد ترتيب الآيات المزاحة حولهما. والآية 3:75 موجودة في المصدر لكنها ملصقة في آخر 3:74 ففصلت. واستبدلت الحروف الكيريلية التي تشبه اللاتينية داخل الكلمات بالحروف اللاتينية المطابقة

</details>

<details><summary><b>Akan (Asante)</b> · Akan · الأكانية (1)</summary>

- translation: `asante_harun` (Akan Translation (Asante) - Harun Ismail)

</details>

<details><summary><b>Albanian</b> · Shqip · الألبانية (3)</summary>

- tafsir: `sq-saadi` (Tafsir As-Saadi) · 6236/6236 ayahs
- translation: `albanian_nahi` (Albanian Translation - Hassan Nahi)
- translation: `albanian_rwwad` (Albanian Translation - Rowwad Translation Center)

</details>

<details><summary><b>Amharic</b> · አማርኛ · الأمهرية (2)</summary>

- translation: `amharic_sadiq` (Amharic Translation - Muhammad Sadiq)
- translation: `amharic_zain` (Amharic Translation - Africa Academy)

</details>

<details><summary><b>Assamese</b> · অসমীয়া · الأسامية (2)</summary>

- tafsir: `assamese-mokhtasar` (Assamese Abridged Explanation of the Quran) · 6236/6236 ayahs
- translation: `assamese_rafeeq` (Assamese Translation - Rafiqul Islam Habibur-Rahman)

</details>

<details><summary><b>Azerbaijani</b> · Azərbaycanca · الأذرية (2)</summary>

- tafsir: `azeri-mokhtasar` (Azeri Mokhtasar) · 6236/6236 ayahs
- translation: `azeri_musayev` (Azerbaijani Translation - Ali Khan Musayev)

</details>

<details><summary><b>Bengali (Bangla)</b> · বাংলা · البنغالية (5)</summary>

- tafsir: `bengali-mokhtasar` (Bengali Abridged Explanation of the Quran) · 6236/6236 ayahs
- tafsir: `bn-tafseer-ibn-e-kaseer` (Tafseer ibn Kathir) · 6236/6236 ayahs
- tafsir: `bn-tafsir-abu-bakr-zakaria` (Tafsir Abu Bakr Zakaria) · 6236/6236 ayahs
- tafsir: `bn-tafsir-ahsanul-bayaan` (Tafsir Ahsanul Bayaan) · 6236/6236 ayahs
- translation: `bengali_rwwad` (Bengali Translation - Rowwad Translation Center)

</details>

<details><summary><b>Bosnian</b> · Bosanski · البوسنية (3)</summary>

- tafsir: `bosnian-mokhtasar` (Bosnian Abridged Explanation of the Quran) · 6236/6236 ayahs
- translation: `bosnian_mihanovich` (Bosnian Translation - Muhammad Mahanovic)
- translation: `bosnian_rwwad` (Bosnian Translation - Rowwad Translation Centre)

</details>

<details><summary><b>Cebuano</b> · Cebuano · السيبوانية (1)</summary>

- translation: `bisayan_rwwad` (Filipino Translation (Bisayan) - Rowwad Translation Center)

</details>

<details><summary><b>Chinese</b> · 中文 · الصينية (3)</summary>

- tafsir: `chinese-mokhtasar` (Chinese Abridged Explanation of the Quran) · 6236/6236 ayahs
- translation: `chinese_makin` (Chinese Translation - Muhammad Makeen) · Source error: in the source (QuranEnc, and quran.com resource 109) 9:114 repeats 9:113; 9:114 was taken from the same translator (Ma Jian) on quran.com resource 56, an edition that writes 真主 where this edition writes 安拉 | خطأ في المصدر: الآية 9:114 في QuranEnc وفي quran.com رقم 109 تكرار لـ 9:113، فأخذت 9:114 من ترجمة المترجم نفسه (ما جيان) في quran.com رقم 56، وهي طبعة تكتب 真主 مكان 安拉
- translation: `chinese_suliman` (Chinese Translation - Muhammad Suleiman)

</details>

<details><summary><b>Croatian</b> · Hrvatski · الكرواتية (1)</summary>

- translation: `croatian_rwwad` (Croatian Translation - Rowwad Translation Center)

</details>

<details><summary><b>Dutch</b> · Nederlands · الهولندية (1)</summary>

- translation: `dutch_center` (Dutch Translation - Rowwad Translation Center)

</details>

<details><summary><b>French</b> · Français · الفرنسية (3)</summary>

- tafsir: `french-mokhtasar` (French Abridged Explanation of the Quran) · 6236/6236 ayahs
- translation: `french_montada` (French translation - Noor International Center)
- translation: `french_rashid` (French Translation - Rachid Maach)

</details>

<details><summary><b>Fula (Fulani)</b> · Fulfulde · الفولانية (2)</summary>

- tafsir: `fulani-mokhtasar` (Fulani Mokhtasar) · 6236/6236 ayahs
- translation: `fulani_rwwad` (Fulani Translation - Rowwad Translation Center)

</details>

<details><summary><b>Georgian</b> · ქართული · الجورجية (1)</summary>

- translation: `georgian_rwwad` (Georgian Translation)

</details>

<details><summary><b>German</b> · Deutsch · الألمانية (3)</summary>

- tafsir: `de-tafsir-al-quran-al-karim` (Tafsir Al-Quran Al-Karim) · 2916/6236 ayahs · Partial by design: the author did not comment on every ayah | ناقص بطبيعة الكتاب: المؤلف لم يشرح كل آية
- translation: `german_bubenheim` (German Translation - Frank Bubenheim)
- translation: `german_rwwad` (German Translation - Rowwad Translation Center)

</details>

<details><summary><b>Gujarati</b> · ગુજરાતી · الغوجاراتية (1)</summary>

- translation: `gujarati_omari` (Gujarati Translation - Rabella Al-Omari) · Source error: in the source 3:30 repeats 3:29; 3:30 was taken from the same translator on quran.com resource 225 | خطأ في المصدر: الآية 3:30 تكرار لـ 3:29، فأخذت 3:30 من ترجمة المترجم نفسه في quran.com رقم 225

</details>

<details><summary><b>Hausa</b> · Hausa · الهوسا (1)</summary>

- translation: `hausa_gummi` (Hausa Translation - Abu Bakr Jumi)

</details>

<details><summary><b>Hindi</b> · हिन्दी · الهندية (2)</summary>

- tafsir: `hindi-mokhtasar` (Hindi Mokhtasar) · 6236/6236 ayahs
- translation: `hindi_omari` (Hindi Translation - Azizul Haq Al-Omari)

</details>

<details><summary><b>Indonesian</b> · Bahasa Indonesia · الإندونيسية (5)</summary>

- tafsir: `id-tafsir-as-saadi` (Tafsir As-Saadi - Indonesian) · 6236/6236 ayahs
- tafsir: `indonesian-mokhtasar` (Indonesian Al-Mukhtasar in Interpreting the Noble Quran) · 6236/6236 ayahs
- translation: `indonesian_affairs` (Indonesian Translation - Ministry of Religious Affairs)
- translation: `indonesian_complex` (Indonesian Translation - The Complex)
- translation: `indonesian_sabiq` (Indonesian Translation - Sabiq Company)

</details>

<details><summary><b>Italian</b> · Italiano · الإيطالية (2)</summary>

- tafsir: `italian-mokhtasar` (Italian Al-Mukhtasar in interpreting the Noble Quran) · 6236/6236 ayahs
- translation: `ita-hamzarobertopic` (Hamza Roberto Piccardo)

</details>

<details><summary><b>Japanese</b> · 日本語 · اليابانية (2)</summary>

- tafsir: `japanese-mokhtasar` (Japanese Abridged Explanation of the Quran) · 6236/6236 ayahs
- translation: `japanese_saeedsato` (Japanese Translation - Saeed Sato)

</details>

<details><summary><b>Kannada</b> · ಕನ್ನಡ · الكنادية (1)</summary>

- translation: `kannada_hamza` (Kannada Translation - Hamza Butur)

</details>

<details><summary><b>Khmer (Cambodian)</b> · ខ្មែរ · الخميرية (3)</summary>

- tafsir: `khmer-mokhtasar` (Khmer Abridged Explanation of the Quran) · 6236/6236 ayahs
- translation: `khmer_cambodia` (Khmer Translation - Islamic Community Development Association)
- translation: `khmer_rwwad` (Khmer Translation - Rowwad Translation Center)

</details>

<details><summary><b>Kinyarwanda</b> · Ikinyarwanda · الكينيارواندية (1)</summary>

- translation: `kinyarwanda_assoc` (Kinyarwanda Translation - Rwanda Muslim Association)

</details>

<details><summary><b>Kirundi</b> · Ikirundi · الكيروندية (1)</summary>

- translation: `ikirundi_gehiti` (Kirundi Translation - Yusuf Gahiti)

</details>

<details><summary><b>Kurdish</b> · Kurdî / کوردی · الكردية (3)</summary>

- tafsir: `kurd-tafsir-rebar` (Rebar Kurdish Tafsir) · 6236/6236 ayahs
- tafsir: `kurdish-mokhtasar` (Kurdish Mokhtasar) · 6236/6236 ayahs
- translation: `kurdish_bamoki` (Kurdish Translation - Muhammad Salih Bamoki)

</details>

<details><summary><b>Kyrgyz</b> · Кыргызча · القيرغيزية (2)</summary>

- tafsir: `kyrgyz-mokhtasar` (Kyrgyz Mokhtasar) · 6236/6236 ayahs
- translation: `kyrgyz_hakimov` (Kyrgyz Translation - Shamsuddin Hakimov)

</details>

<details><summary><b>Lingala</b> · Lingála · اللينغالا (1)</summary>

- translation: `lingala_zakaria` (Lingala Translation - Mohammed Balangogo) · 6235/6236 ayahs · Source error: 26:100 is missing in the source (QuranEnc) and is left empty; 26:87 held a page header; the ayahs around were re-aligned. Cyrillic look-alike letters typed inside Latin words in the source were replaced by the matching Latin letters | خطأ في المصدر: الآية 26:100 مفقودة في QuranEnc وتركت فارغة، و26:87 كان فيها عنوان صفحة، وأعيد ترتيب ما حولها. واستبدلت الحروف الكيريلية التي تشبه اللاتينية داخل الكلمات بالحروف اللاتينية المطابقة

</details>

<details><summary><b>Lithuanian</b> · Lietuvių · الليتوانية (1)</summary>

- translation: `lithuanian_rwwad` (Lithuanian Translation - Rowwad Translation Center) · 6235/6236 ayahs · Source error: in the source 39:45 holds the text of 17:46 and the translation of 39:45 is missing; the wrong text was removed and 39:45 is left empty | خطأ في المصدر: كان تحت 39:45 نص 17:46 وترجمة 39:45 نفسها مفقودة في المصدر، فحذف النص الخاطئ وتركت 39:45 فارغة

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

<details><summary><b>Malayalam</b> · മലയാളം · المليبارية (2)</summary>

- tafsir: `malayalam-mokhtasar` (Malayalam Abridged Explanation of the Quran) · 6236/6236 ayahs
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

<details><summary><b>Pashto</b> · پښتو · البشتو (2)</summary>

- tafsir: `pashto-mokhtasar` (Pashto Mokhtasar) · 6236/6236 ayahs
- translation: `pashto_rwwad` (Pashto Translation - Rowwad Translation Center)

</details>

<details><summary><b>Persian (Farsi)</b> · فارسی · الفارسية (3)</summary>

- tafsir: `fr-tafsir-as-saadi` (Tafsir As-Saadi - Persian) · 6236/6236 ayahs
- tafsir: `persian-mokhtasar` (Persian Al-Mukhtasar in interpreting the Noble Quran) · 6236/6236 ayahs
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

<details><summary><b>Russian</b> · Русский · الروسية (10)</summary>

- tafsir: `ru-tafsir-ibne-kahtir` (Tafsir Ibne Kathir) · 6232/6236 ayahs · Source gap: in the source 38:9-11 carried the text of 30:9-11, which was removed, and 28:65 has no commentary in the source (28:61-64 were shifted by one ayah and were put back in place) | نقص في المصدر: كان تحت 38:9-11 في المصدر نص 30:9-11 فحذف، والآية 28:65 لا شرح لها في المصدر (وكانت 28:61-64 مزاحة بآية فأعيدت إلى مواضعها)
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

<details><summary><b>Serbian</b> · Srpski · الصربية (2)</summary>

- tafsir: `serbian-mokhtasar` (Serbian Mokhtasar) · 6235/6236 ayahs · Source gap: in the source 42:3 has only the letter «с» instead of text | نقص في المصدر: الآية 42:3 ليس فيها في المصدر إلا الحرف «с» بدل النص
- translation: `serbian_rwwad` (Serbian Translation - Rowwad Translation Center)

</details>

<details><summary><b>Sinhala</b> · සිංහල · السنهالية (2)</summary>

- tafsir: `sinhalese-mokhtasar` (Sinhalese Mokhtasar) · 6236/6236 ayahs
- translation: `sinhalese_mahir` (Sinhalese Translation - Rowwad Translation Center) · Source error: in the source 2:162, 4:10 and 18:16 repeat the ayah before them; they were taken from the same translator on quran.com resource 228 | خطأ في المصدر: الآيات 2:162 و4:10 و18:16 تكرار للآية التي قبلها، فأخذت من ترجمة المترجم نفسه في quran.com رقم 228

</details>

<details><summary><b>Somali</b> · Soomaali · الصومالية (1)</summary>

- translation: `somali_yacob` (Somali Translation - Abdullah Hasan Yaqoub)

</details>

<details><summary><b>Spanish</b> · Español · الإسبانية (4)</summary>

- tafsir: `spanish-mokhtasar` (Spanish Abridged Explanation of the Quran) · 6236/6236 ayahs
- translation: `spanish_garcia` (Spanish Translation - Isa Garcia)
- translation: `spanish_montada_eu` (Spanish Translation - Noor International Center)
- translation: `spanish_montada_latin` (Spanish Translation (Latin American) - issued by Noor International)

</details>

<details><summary><b>Swahili</b> · Kiswahili · السواحيلية (2)</summary>

- translation: `swahili_barawani` (Swahili Translation - Ali Mohsin Al-Barwani) · Source error: in QuranEnc the main text of 17:84, 21:90, 26:99, 26:121, 26:122, 26:125, 37:71, 37:119 and 43:56 is shifted or repeated; these ayahs were taken from the same translator (Al-Barwani) on quran.com resource 49 | خطأ في المصدر: النص الاساسي للآيات 17:84 و21:90 و26:99 و26:121 و26:122 و26:125 و37:71 و37:119 و43:56 في QuranEnc مزاح او مكرر، فأخذت هذه الآيات من ترجمة البرواني نفسه في quran.com رقم 49
- translation: `swahili_rwwad` (Swahili Translation - Rowad Translation Center)

</details>

<details><summary><b>Swedish</b> · Svenska · السويدية (1)</summary>

- translation: `swedish_rwwad` (Swedish Translation - Rowad Translation)

</details>

<details><summary><b>Tagalog (Filipino)</b> · Tagalog · التاغالوغية (2)</summary>

- tafsir: `tagalog-mokhtasar` (Filipino (Tagalog) Al-Mukhtasar in interpreting the Noble Quran) · 6236/6236 ayahs
- translation: `tagalog_rwwad` (Filipino Translation (Tagalog) - Rowwad Translation Center)

</details>

<details><summary><b>Tajik</b> · Тоҷикӣ · الطاجيكية (1)</summary>

- translation: `tajik_arifi` (Tajiki Translation - Rowwad Translation Center)

</details>

<details><summary><b>Tamil</b> · தமிழ் · التاميلية (4)</summary>

- tafsir: `tamil-mokhtasar` (Tamil Mokhtasar) · 6236/6236 ayahs
- translation: `tamil_baqavi` (Tamil Translation - Abdulhamid Baqawi)
- translation: `tamil_omar` (Tamil Translation - Omar Sharif)
- translation: `tamil_omar_brief` (Tamil Translation - Omar Sharif - Abridged Version)

</details>

<details><summary><b>Telugu</b> · తెలుగు · التيلوغوية (2)</summary>

- tafsir: `telugu-mokhtasar` (Telugu Mokhtasar) · 6236/6236 ayahs
- translation: `telugu_muhammad` (Telugu Translation - Abdurrahim ibn Muhammad)

</details>

<details><summary><b>Thai</b> · ไทย · التايلاندية (2)</summary>

- tafsir: `thai-mokhtasar` (Thai Mokhtasar) · 6236/6236 ayahs
- translation: `thai_rwwad` (Thai Translation - Rowwad Translation Center)

</details>

<details><summary><b>Turkish</b> · Türkçe · التركية (6)</summary>

- tafsir: `tr-tafsir-ibne-kathir` (Tafsir Ibne Kathir) · 6236/6236 ayahs
- tafsir: `turkish-mokhtasar` (Turkish Al-Mukhtasar in Interpreting the Noble Quran) · 6236/6236 ayahs
- tafsir: `turkish-tafsir-as-saadi-turkish` (Tafsir As-Saadi - Turkish) · 6236/6236 ayahs
- translation: `turkish_rwwad` (Turkish Translation - Rowwad Translation Center)
- translation: `turkish_shaban` (Turkish Translation - Shaaban British)
- translation: `turkish_shahin` (Turkish Translation - Dr. Ali Ozek and others)

</details>

<details><summary><b>Urdu</b> · اردو · الأردية (6)</summary>

- tafsir: `tafseer-ibn-e-kaseer-urdu` (Tafsir Ibn Kathir) · 6236/6236 ayahs
- tafsir: `tafsir-bayan-ul-quran` (Tafsir Bayan ul Quran) · 6236/6236 ayahs
- tafsir: `tafsir-fe-zalul-quran-syed-qatab` (Fi Zilal al-Quran) · 6236/6236 ayahs
- tafsir: `tazkiru-quran-ur` (Tazkirul Quran(Maulana Wahiduddin Khan)) · 6236/6236 ayahs
- tafsir: `ur-tafsir-as-saadi-urdu` (Tafsir As-Saadi - Urdu) · 6236/6236 ayahs
- translation: `urdu_junagarhi` (Urdu Translation - Muhammad Junagarhi)

</details>

<details><summary><b>Uyghur</b> · ئۇيغۇرچە · الأويغورية (2)</summary>

- tafsir: `uyghur-mokhtasar` (Uyghur Mokhtasar) · 6236/6236 ayahs
- translation: `uyghur_saleh` (Uyghur Translation - Muhammad Saleh)

</details>

<details><summary><b>Uzbek</b> · O'zbekcha · الأوزبكية (3)</summary>

- tafsir: `uzbek-mokhtasar` (Uzbek Mokhtasar) · 6235/6236 ayahs · Source gap: in the source 4:88 carried the text of 4:91; removed | نقص في المصدر: كان تحت 4:88 في المصدر نص 4:91، فحذف
- translation: `uzbek_mansour` (Uzbek Translation - Alaauddin Mansour)
- translation: `uzbek_rwwad` (Uzbek Translation - Rowwad Translation Center)

</details>

<details><summary><b>Vietnamese</b> · Tiếng Việt · الفيتنامية (2)</summary>

- tafsir: `vietnamese-mokhtasar` (Vietnamese Al-Mukhtasar in interpreting the Noble Quran) · 6236/6236 ayahs
- translation: `vietnamese_rwwad` (Vietnamese Translation - Rowwad Translation Center)

</details>

<details><summary><b>Yoruba</b> · Yorùbá · اليوروبا (1)</summary>

- translation: `yoruba_mikail` (Yoruba Translation - Abu Rahimah Mikael)

</details>

## 🎨 Topical division | التقسيم الموضوعي

[`topical-division/topics.json`](./topical-division/) يقسم آيات القرآن كلها إلى 1231 موضوعا، لكل موضوع السورة ومدى الآيات ونصه وتصنيفه ولونان (7 ألوان عامة و21 لونا تفصيليا)، منقول من كتاب «التفسير الموضوعي للحافظ المتقن». يصلح لتلوين المصحف حسب الموضوعات. Maps every ayah to one of 1,231 topics with colour categories. See [`topical-division/README.md`](./topical-division/README.md).

## 🔗 Sources | المصادر

- Tafsirs: [spa5k/tafsir_api](https://github.com/spa5k/tafsir_api) (quran.com), QuranHub (Misraj AI), a local Tafsir-main copy for `de-tafsir-al-quran-al-karim`, and [Quranpedia](https://quranpedia.net) (الموسوعة القرآنية), dump version 2026-12-01, for the `quranpedia-*` tafsirs.
- Translations: [QuranEnc](https://quranenc.com) (موسوعة القرآن الكريم) and [fawazahmed0/quran-api](https://github.com/fawazahmed0/quran-api).
- Arabic text and 8 tafsirs in `quran-with-8-tafsirs/`: collected and aligned by the repository owner.

## 📜 License | الرخصة

The repository's own work (folder structure, JSON layout, index files, alignment and documentation) is under the [MIT License](./LICENSE). The texts themselves (tafsirs and translations) belong to their authors and publishers and stay under the terms of their sources:

عمل المستودع نفسه (ترتيب المجلدات وشكل ملفات JSON والفهارس والمحاذاة والتوثيق) برخصة [MIT](./LICENSE). أما النصوص نفسها (التفاسير والترجمات) فملك مؤلفيها وناشريها، وتبقى على شروط مصادرها:

| Source · المصدر | Terms · الشروط |
|---|---|
| [QuranEnc](https://quranenc.com/en/home/api/) (78 translations · 78 ترجمة) | Re-publishing is allowed without modifying, adding to or deleting the content, naming QuranEnc.com as the source, keeping the version number (in each file's `meta.version`), and updating to the latest version. يسمح باعادة النشر دون تعديل او اضافة او حذف، مع ذكر QuranEnc.com مصدرا، وابقاء رقم الطبعة (في `meta.version` داخل كل ملف)، والتحديث الى آخر طبعة. |
| [spa5k/tafsir_api](https://github.com/spa5k/tafsir_api) (96 tafsirs · 96 تفسيرا) | MIT License. رخصة MIT. |
| [fawazahmed0/quran-api](https://github.com/fawazahmed0/quran-api) (9 translations · 9 ترجمات) | The Unlicense (public domain). رخصة Unlicense (ملكية عامة). |
| [Quranpedia](https://quranpedia.net/dumps) (92 tafsirs · 92 تفسيرا), version 2026-12-01 | Republishing requires naming Quranpedia.net as the source with a link and the dump version. يلزم ذكر «الموسوعة القرآنية quranpedia.net» مصدرا مع الرابط ورقم الاصدار. |
| QuranHub (Misraj AI), Tafsir-main, `quran-with-8-tafsirs/` | The terms of their original publishers. شروط ناشريها الاصليين. |

If you republish a text, follow the terms of its source. من يعيد نشر نص فليتبع شروط مصدره.

## ⭐ Support | الدعم

إن نفعك المستودع فضع له نجمة ⭐ وشاركه، فالنجوم تجعله يظهر لغيرك في البحث. If this dataset helps you, please **star ⭐ and share** it so others can find it. Issues and pull requests are welcome.

## 🔍 Keywords

Quran JSON · Quran API · Quran dataset · Quran database · Holy Quran JSON · Koran JSON · Qur'an JSON · Quraan · Al-Quran · Kuran · Coran · Corão · Alcorão · Corano · Koran Deutsch · Коран · قرآن · قران · کتاب قرآن · 古兰经 · コーラン · 쿠란 · अल-क़ुरआन · কুরআন · Kur'an-ı Kerim · Al-Qur'an terjemahan · Quran tafsir JSON · tafseer JSON · tafsir API · tefsir · tafsiri · tafsiir · Quran translation JSON · Quran translations all languages · multilingual Quran · Quran in every language · Ibn Kathir JSON · Tafsir al-Jalalayn · Tafsir al-Tabari · Tafsir al-Qurtubi · Tafsir as-Saadi · Tafsir al-Muyassar · Quran verses JSON · ayah by ayah · surah JSON · Islamic API · Islamic dataset · Quran NLP · Arabic NLP dataset · Quran RAG · Quran LLM dataset · تفسير القرآن JSON · تفاسير القرآن · ترجمة معاني القرآن · ترجمات القرآن · قاعدة بيانات القرآن · بيانات القرآن · تفسير ابن كثير · تفسير الطبري · تفسير القرطبي · تفسير السعدي · التفسير الميسر · تفسير الجلالين · API القرآن · تطبيقات إسلامية
