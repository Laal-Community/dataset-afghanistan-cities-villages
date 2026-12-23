/*
 * تنظیمات اختصاصی هر دیتاست.
 * هنگام استفاده از این قالب، فقط همین فایل را برای نام، توضیحات،
 * مخزن، مسیر API و ظاهر پروژه تنظیم کنید.
 */
window.DATASET_CONFIG = {
  id: "project-name",
  title: "نمونه مجموعه‌داده",
  description: "این یک دیتاست آزمایشی است که برای نمایش امکانات قالب ساخته شده است. اطلاعات و رکوردها را با داده‌های واقعی پروژه خود جایگزین کنید.",
  repository: "https://github.com/Laal-Community/dataset-template",
  publicBaseUrl: "https://laal-community.github.io",
  manifestUrl: "./api/manifest.json",
  dataUrl: "./api/ProjectName",
  recordsKey: "records",
  pageSize: 4,
  locale: "fa",
  direction: "rtl",
  theme: {
    background: "#f3eee5",
    surface: "#ffffff",
    ink: "#242821",
    muted: "#77796f",
    accent: "#713c42",
    accentSoft: "#efe3e2",
    line: "#ded5c8",
    code: "#292522"
  },
  fields: {
    id: { label: "شناسه", visible: true },
    name: { label: "نام", visible: true },
    category: { label: "دسته‌بندی", visible: true },
    description: { label: "توضیحات", visible: true },
    status: { label: "وضعیت", visible: true },
    updatedAt: { label: "آخرین به‌روزرسانی", visible: true }
  }
};

/* Page text in Pashto and English; Dari is the text above. Used by the language switch. */
window.DATASET_CONFIG.i18n = {
  "ps": {
    "title": "د ډېټاسېټ بېلګه",
    "description": "دا یو ازمایښتي ډېټاسېټ دی چې د کينډۍ د امکاناتو د ښودلو لپاره جوړ شوی. معلومات او ریکارډونه د خپلې پروژې په ریښتینو معلوماتو بدل کړئ.",
    "fields": {
      "id": "پېژند",
      "name": "نوم",
      "category": "ډله",
      "description": "تشریح",
      "status": "حالت",
      "updatedAt": "وروستی تازه‌کېدل"
    }
  },
  "en": {
    "title": "Sample dataset",
    "description": "A demo dataset that shows what the template can do. Replace the information and records with your project's real data.",
    "fields": {
      "id": "ID",
      "name": "Name",
      "category": "Category",
      "description": "Description",
      "status": "Status",
      "updatedAt": "Last updated"
    }
  }
};
