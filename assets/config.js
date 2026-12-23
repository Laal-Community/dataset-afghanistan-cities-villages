/*
 * تنظیمات اختصاصی هر دیتاست.
 * هنگام استفاده از این قالب، فقط همین فایل را برای نام، توضیحات،
 * مخزن، مسیر API و ظاهر پروژه تنظیم کنید.
 */
window.DATASET_CONFIG = {
  id: "afghanistan-cities-villages",
  title: "شهرها و قریه‌های افغانستان",
  description: "یک API عمومی و رایگان از حدود ۳۱ هزار شهر و قریهٔ افغانستان با مختصات جغرافیایی، ولایت، ولسوالی، ارتفاع و نفوس، با نام لاتین و هرجا موجود بوده نام دری و پشتو",
  repository: "https://github.com/Laal-Community/dataset-afghanistan-cities-villages",
  publicBaseUrl: "https://laal-community.github.io",
  manifestUrl: "./api/manifest.json",
  dataUrl: "./api/places",
  recordsKey: "places",
  pageSize: 25,
  locale: "fa",
  direction: "rtl",
  theme: {
    background: "#f2f3e6",
    surface: "#ffffff",
    ink: "#262a14",
    muted: "#6f7454",
    accent: "#6b7a1f",
    accentSoft: "#e6eacb",
    line: "#d9dcbf",
    code: "#23261a"
  },
  fields: {
    id: { label: "شناسه", visible: true },
    geonameId: { label: "شناسهٔ GeoNames", visible: false },
    name: { label: "نام لاتین", visible: true },
    local: { label: "نام محلی", visible: true },
    localLang: { label: "زبان نام محلی", visible: false },
    dari: { label: "دری", visible: false },
    pashto: { label: "پښتو", visible: false },
    kind: { label: "نوع (کد)", visible: false },
    kindFa: { label: "نوع", visible: true },
    feature: { label: "کد GeoNames", visible: false },
    featureFa: { label: "جایگاه", visible: false },
    province: { label: "ولایت", visible: true },
    provinceLatin: { label: "ولایت (لاتین)", visible: false },
    district: { label: "ولسوالی", visible: false },
    districtLatin: { label: "ولسوالی (لاتین)", visible: true },
    lat: { label: "عرض جغرافیایی", visible: true },
    lon: { label: "طول جغرافیایی", visible: true },
    elevation: { label: "ارتفاع (متر)", visible: false },
    population: { label: "نفوس", visible: false }
  }
};

/* Page text in Pashto and English; Dari is the text above. Used by the language switch. */
window.DATASET_CONFIG.i18n = {
  "ps": {
    "title": "د افغانستان ښارونه او کلي",
    "description": "یو عام او وړیا API د افغانستان د شاوخوا ۳۱ زرو ښارونو او کلیو، د جغرافیايي کوارډینېټونو، ولایت، ولسوالۍ، لوړوالي او نفوس سره؛ لاتیني نوم او چېرې چې شته دري او پښتو نوم",
    "fields": {
      "id": "پېژند", "geonameId": "د GeoNames پېژند", "name": "لاتیني نوم", "local": "سیمه‌ییز نوم",
      "localLang": "د سیمه‌ییز نوم ژبه", "dari": "دري", "pashto": "پښتو", "kind": "ډول (کوډ)", "kindFa": "ډول",
      "feature": "د GeoNames کوډ", "featureFa": "مقام", "province": "ولایت", "provinceLatin": "ولایت (لاتیني)",
      "district": "ولسوالۍ", "districtLatin": "ولسوالۍ (لاتیني)", "lat": "عرض البلد", "lon": "طول البلد",
      "elevation": "لوړوالی (متر)", "population": "نفوس"
    }
  },
  "en": {
    "title": "Cities and villages of Afghanistan",
    "description": "A free public API of about 31,000 cities and villages in Afghanistan with coordinates, province, district, elevation and population, the Latin name and, where available, the Dari and Pashto names.",
    "fields": {
      "id": "ID", "geonameId": "GeoNames ID", "name": "Latin name", "local": "Local name",
      "localLang": "Local name language", "dari": "Dari", "pashto": "Pashto", "kind": "Kind (code)", "kindFa": "Kind",
      "feature": "GeoNames code", "featureFa": "Status", "province": "Province", "provinceLatin": "Province (Latin)",
      "district": "District", "districtLatin": "District (Latin)", "lat": "Latitude", "lon": "Longitude",
      "elevation": "Elevation (m)", "population": "Population"
    }
  }
};
