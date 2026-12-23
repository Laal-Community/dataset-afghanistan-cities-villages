# د افغانستان ښارونه او کلي

<p align="center">
  <a href="README.md">دری</a> | <a href="README.ps.md">پښتو</a>
</p>

یو عام او وړیا API د **افغانستان د ۳۰٬۹۲۱ ښارونو او کلیو**، د جغرافیايي کوارډینېټونو، ولایت، ولسوالۍ، لوړوالي او نفوس سره؛ لاتیني نوم او چېرې چې شته دري او پښتو نوم.

دا پروژه د [لعل کمیونټي (Laal Community)](https://github.com/Laal-Community) د خلاصو معلوماتو برخه ده. معلومات د ثابتو فایلونو په توګه د GitHub Pages له لارې وړاندې کېږي؛ نو د API کلي، نوملیکنې یا ځانګړي سرور اړتیا نشته. د نقشو، د پتې فورمو، د ځای لټون او د سپارنې اپلیکیشنونو لپاره ګټور دی.

## معلوماتو ته لاسرسی

- د لټون پاڼه: <https://laal-community.github.io/dataset-afghanistan-cities-villages/>
- عام API (بشپړ JSON، شاوخوا ۱۱ میګابایټه): <https://laal-community.github.io/dataset-afghanistan-cities-villages/api/places>

## څه پکې شته

| ډول | `kind` | شمېر |
| --- | --- | --- |
| ښار: پلازمېنه، د ولایت او ولسوالۍ مرکز | `city` | ۲۸۶ |
| کلی او استوګنځای | `village` | ۳۰٬۶۳۵ |

ټول ۳۴ ولایتونه پکې دي.

## د معلوماتو جوړښت

هر ځای په `places` کې دا برخې لري: `id`، `geonameId`، `name` (لاتیني نوم)، `local` (په عربي لیک نوم)، `localLang`، `dari`، `pashto`، `kind`/`kindFa`، `feature`/`featureFa`، `province`/`provinceLatin`، `district`/`districtLatin`، `lat`/`lon` (عرض او طول البلد)، `elevation` (لوړوالی په متر) او `population` (نفوس).

## سرچینه

معلومات له **[GeoNames](https://www.geonames.org/)** څخه اخیستل شوي. پرېښودل شوي، ورک شوي او تاریخي ځایونه نه دي راغلي.

## محدودیتونه

- کوارډینېټونه او نفوس هماغه دي چې GeoNames یې لري او په ځمکه نه دي کتل شوي.
- ډېری عربي لیک نومونه د ژبې نښه نه لري؛ ولسوالۍ یوازې د یو څو ځایونو لپاره ثبت ده.

## ونډه اخیستل

که د یو کلي نوم، کوارډینېټ یا ولایت غلط وي، Issue پرانیزئ. مخکې `python3 scripts/validate.py` وچلوئ.

## جواز

معلومات د GeoNames له **CC BY 4.0** جواز سره دي او په همدې جواز خپرېږي. کوډ او وېب پاڼه د [LICENSE.md](LICENSE.md) له مخې دي.
