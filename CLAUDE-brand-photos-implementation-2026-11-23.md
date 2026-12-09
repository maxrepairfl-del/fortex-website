# Окончательное ТЗ: фото и карточки всех брендовых страниц Fortex

## Поручение

Реализовать описанный ниже выбор фотографий и их размещение на 13 страницах брендов и 19 связанных страницах бренд + услуга. Проверить desktop/mobile и опубликовать по обычному процессу проекта. Владелец поручил выбрать фотографии ассистенту: редакционные назначения в этом документе уже сделаны, не выбирать произвольные альтернативы.

Репозиторий: `/Users/max/Documents/operations/website`.

Этот файл заменяет предварительный `CLAUDE-brand-photos-audit-2026-11-23.md` там, где назначения отличаются. Неудачный Viking microwave не использовать; Samsung stack-3 не считать общим видом всей пары. Оба решения уточнены после повторного просмотра оригиналов.

Основание: просмотр исходных изображений и данных сайта. Это не отчёт о выполненной живой браузерной проверке. Последний просмотренный HEAD: `39f9547` — изоляция стилей Sub-Zero уже исправлена. Сначала проверить актуальное состояние репозитория и его инструкции.

## 1. Итоговый дизайн без редакционных развилок

### Бренды с текстовыми категориями

Sub-Zero, Wolf, Viking, Thermador, GE, Whirlpool, Bosch, Fisher & Paykel, Hoshizaki, Monogram:

- Hero согласно таблице ниже.
- Все текущие категории услуг — компактными текстовыми карточками. Никаких фото, больших иконок, серых media-заглушек и пустой высоты внутри них.
- Заголовок `What we repair` / `{Brand} appliances we repair`.
- Сохранить тексты категорий и адреса из текущих данных, кроме уже согласованного Sub-Zero: его новая трёхкарточная версия остаётся без изменений.
- Если категория ведёт на общую услугу, ссылка называется `Refrigerator repair`, `Oven repair` и т.п., а не обещает несуществующую брендовую страницу. Для брендовой услуги: `{Brand} refrigerator repair` и аналогично.
- Wolf Warming drawers: ссылка `Request warming drawer service` → `/book/?appliance=Wolf%20warming%20drawer`; сохранить on-request условие.
- Под карточками короткая строка `Not sure which type you have? Tell us what is happening and we will help.` и CTA `Request {Brand} service` → `#request`. У Sub-Zero сохранить уже внедрённую строку/CTA.
- Desktop: 2 категории → 2 колонки; 3 → 3; 4 → 2×2; 5 → 3+2; 6 → 3×2. Последние две в варианте 5 не растягивать на всю ширину. Mobile: одна колонка, естественная высота.

### Бренды с выбранными фотокарточками

Только LG, Samsung, KitchenAid:

- Сначала компактный открытый список ВСЕХ текущих категорий с действующими ссылками. Это основной ответ на вопрос «мою технику чинят?». Не прятать Refrigerator или Microwaves из-за отсутствия фото.
- Затем H3 `Examples of {Brand} appliances we service` и ровно две выбранные фотокарточки из раздела 3.
- Две карточки в одном desktop-ряду, одна колонка на телефоне. Не добавлять туда третий повтор hero или заглушки для остальных категорий.
- У каждой: H4, фото, одно короткое предложение и конкретная ссылка. Назначения и тексты ниже.
- Под секцией общая CTA к форме, как у остальных брендов.

На всех страницах сохранить существующий Why Fortex с единым портретом. Hero и фото категорий — приборы, Why Fortex — человек, реальные истории ремонтов — диагностика и детали. Отдельные новые галереи/кейсы не добавлять.

## 2. Точная карта hero для 13 страниц брендов

Пути в таблицах относительно `website/assets/`. Там, где дан slug, использовать его текущий источник и crop. Не переопределять старый slug детализации новым общим видом: завести новый slug для другого сюжета.

| URL | Итоговое изображение | Кадрирование / действие |
|---|---|---|
| `/brands/sub-zero/` | slug `sub-zero-built-in-refrigerator-overview-l302` | Сохранить crop `(80,432,825,1280)` и versioned URL. Не возвращать потолок. |
| `/brands/wolf/` | slug `wolf-front` | Сохранить реальную плиту с красными ручками. Не обрезать ни ручки, ни варочную поверхность; не увеличивать ради заполнения пустоты. |
| `/brands/viking/` | slug `viking-range-48` | Сохранить общий вид плиты. Панель, поверхность и двери в кадре, лишний пол/фон можно подрезать. |
| `/brands/thermador/` | slug `thermador-range` | Сохранить текущую реальную Pro Grand. Не заменять кадром 36-inch со снятой нижней планкой или нагревателем. |
| `/brands/lg/` | `photo-library/refrigeration/job-brand-lg-french-door-fridge-kitchen.jpg` | Новый slug `lg-fridge-overview-trust`. Показать холодильник от верха до нижнего ящика; срезать лишний пол/дверной проём, оставить немного кухни. |
| `/brands/samsung/` | slug `samsung-family-hub` | Сохранить. Обе двери, экран и ручки должны считываться; убрать лишний край кухни, не обрезая прибор. |
| `/brands/ge/` | slug `ge-washer-front-load-overview-clear` | Сохранить общий вид стиралки, включая панель и люк. |
| `/brands/whirlpool/` | БЕЗ фото в hero | Текущий кадр показывает только верхнюю панель; не использовать его как крупный общий вид. Текстовый hero с нормальной шириной текста и теми же CTA/proof. Не оставлять пустую правую колонку. |
| `/brands/bosch/` | slug `job-dishwasher-stainless-front` | Сохранить внешний вид dishwasher. Не подменять насосом или открытой нижней частью. |
| `/brands/fisher-paykel/` | slug `fisher-paykel-dishdrawer-card` | Использовать уже согласованный crop `(0,256,720,796)`, где видны панель и ящики. Один раз на странице, без повтора в категориях. |
| `/brands/hoshizaki/` | slug `hoshizaki-ice-machine-undercounter-overview-clear` | Сохранить понятный общий вид ice machine. Открытый бункер допустим. Не подписывать этот конкретный аппарат как flaker. |
| `/brands/kitchenaid/` | slug `kitchenaid-built-in-refrigerator-wood-kitchen-overview-clear` | Сохранить подтверждённый KitchenAid в деревянной кухне, двери и ручки в кадре. |
| `/brands/monogram/` | БЕЗ фото в hero | Открытая посудомойка с пальцем на панели — не выбранный hero широкой брендовой страницы. Категории текстом, доверие через уже имеющийся портрет ниже. |

Alt для неизменённых hero сохранять, если он точно описывает видимое. Для нового LG: `LG French-door refrigerator in a kitchen`. Не приписывать фото результат ремонта, город или конкретную модель без данных.

Текстовый hero — полноценный финальный вариант, не заглушка. Не выводить Coming soon, missing photo, технические пояснения или просьбу прислать фото для оформления сайта.

## 3. Шесть утверждённых фотокарточек

### LG — две карточки

**Washers**

- Исходник: `photo-library/laundry/job-brand-lg-washer-front.jpg` (960×1280).
- Новый slug: `lg-washer-overview-trust`.
- Alt: `LG front-load washer with its control panel and door visible`.
- Подпись: `Front-load LG washing machines, including models installed on pedestals.`
- Ссылка: `LG washer repair` → `/services/washing-machine-repair/lg/`.
- Кадр: панель, круглый люк и передняя часть корпуса. Убрать лишний верх и пол; не оставлять только люк. Для 4:3 допустимо не показывать весь пьедестал.

**Dryers**

- Исходник: `photo-library/laundry/lg-dryer-front-overview-clear.jpg` (1800×2400).
- Новый slug: `lg-dryer-overview-trust`.
- Alt: `LG dryer with its control panel and door visible`.
- Подпись: `LG dryers, including standalone and stacked installations.`
- Ссылка: `LG dryer repair` → `/services/dryer-repair/lg/`.
- Кадр: верхняя панель управления и вся передняя дверь. Убрать большую часть пола и соседней стиралки; не срезать логотип/панель.

### Samsung — две карточки

**Washers**

- Исходник: `photo-library/laundry/samsung-washer-top-load-overview-clear.jpg` (1800×2400).
- Новый slug: `samsung-washer-overview-trust`.
- Alt: `Samsung top-load washing machine`.
- Подпись: `Samsung washing machines, including top-load and front-load models.`
- Ссылка: `Samsung washer repair` → `/services/washing-machine-repair/samsung/`.
- Кадр: бренд Samsung, панель, крышка и верх корпуса. Срезать пустую стену со шлангами и лишний пол; не подписывать показанный top-load как front-load.

**Dryers**

- Исходник: `photo-library/laundry/samsung-washer-dryer-stack-overview-clear-2.jpg` (1350×2400).
- Новый slug: `samsung-dryer-overview-trust`.
- Alt: `Samsung dryer installed above a washing machine`.
- Подпись: `Samsung dryers, including units installed above a washer.`
- Ссылка: `Samsung dryer repair` → `/services/dryer-repair/samsung/`.
- Кадр: выделить ВЕРХНЮЮ сушилку целиком: верхняя панель, большая дверь и низ её корпуса. Большую пустую стену сверху и основную часть нижней стиралки обрезать. Не использовать stack-3: у него уже срезан верх сушилки. Это не фотография всей пары, и подпись не должна этого обещать.

### KitchenAid — две карточки

**Wall ovens**

- Исходник: `photo-library/cooking/kitchenaid-double-wall-oven-overview-clear.jpg` (1350×2400).
- Новый slug: `kitchenaid-wall-ovens-overview-trust`.
- Alt: `KitchenAid double wall oven installed in cabinetry`.
- Подпись: `KitchenAid wall ovens, including double-oven installations.`
- Ссылка: `Oven repair` → `/services/oven-repair/`.
- Кадр: сохранить обе духовки и верхнюю панель. Убрать пол снизу и лишний край шкафов. Здесь использовать вертикальное соотношение 4:5 в карточке, чтобы не срезать одну из духовок.

**Cooktops**

- Исходник: `photo-library/cooking/kitchenaid-electric-cooktop-overview-clear.jpg` (1350×2400).
- Новый slug: `kitchenaid-cooktop-overview-trust`.
- Alt: `KitchenAid electric glass cooktop installed in a countertop`.
- Подпись: `KitchenAid cooktops and ranges. Pictured: an electric glass cooktop.`
- Ссылка: `Stove & cooktop repair` → `/services/stove-cooktop-repair/`.
- Кадр: столешница с ЦЕЛОЙ стеклянной поверхностью, всеми конфорками и регуляторами; срезать вытяжку сверху, пол, ногу и инструмент снизу. Не менять перспективу генерацией. В desktop-паре с духовками использовать такую же рамку 4:5; у этого более широкого кадра `object-fit:contain` на белом фоне, без увеличения до потери края стекла. Не создавать фотографическое содержимое для заполнения рамки.

### Общее для шести карточек

- LG/Samsung: одинаковые рамки 4:3, но если конкретная утверждённая обрезка не сохраняет панель и дверь, использовать для обеих карточек этого бренда рамку 4:5. Это техническая подгонка выбранных кадров, не повод сменить фото.
- KitchenAid: обе рамки 4:5, режимы кадрирования выше. Mobile media не выше 360px; использовать contain при необходимости, чтобы техника оставалась целой. Не растягивать изображение.
- Ссылки выровнены по низу desktop-карточек; mobile естественная высота без пустых слотов.
- В главном списке категорий сохранить все услуги бренда, включая не показанные на фото. Изображённая модель — пример, не ограничение обслуживаемой линейки.

## 4. Все 19 страниц бренд + услуга: конечные hero

На этих страницах не добавлять новые категории или новые Why Fortex. Поменять только назначение hero, его корректный crop и убрать автоматически возникшие повторы выбранного hero в галерее той же страницы.

| URL | Итоговый hero |
|---|---|
| `/services/refrigerator-repair/sub-zero/` | Сохранить `sub-zero-built-in-refrigerator-overview-l302` |
| `/services/stove-cooktop-repair/wolf/` | Сохранить `wolf-front` |
| `/services/stove-cooktop-repair/viking/` | Сохранить `viking-range-48` |
| `/services/stove-cooktop-repair/thermador/` | Сохранить `thermador-range` |
| `/services/refrigerator-repair/lg/` | Новый `lg-fridge-overview-trust` |
| `/services/refrigerator-repair/samsung/` | Сохранить `samsung-family-hub` |
| `/services/washing-machine-repair/lg/` | Новый `lg-washer-overview-trust` |
| `/services/dryer-repair/lg/` | Новый `lg-dryer-overview-trust` |
| `/services/refrigerator-repair/thermador/` | Текстовый hero БЕЗ фото: подходящего подтверждённого общего кадра нет |
| `/services/washing-machine-repair/samsung/` | Новый `samsung-washer-overview-trust` |
| `/services/dryer-repair/samsung/` | Новый `samsung-dryer-overview-trust` |
| `/services/washing-machine-repair/ge/` | Сохранить `ge-washer-front-load-overview-clear` |
| `/services/washing-machine-repair/whirlpool/` | Текстовый hero БЕЗ фото |
| `/services/dishwasher-repair/bosch/` | Сохранить `job-dishwasher-stainless-front` |
| `/services/dishwasher-repair/fisher-paykel/` | Согласованный crop `fisher-paykel-dishdrawer-card` |
| `/services/ice-machine-repair/hoshizaki/` | Сохранить `hoshizaki-ice-machine-undercounter-overview-clear` |
| `/services/refrigerator-repair/kitchenaid/` | Сохранить `kitchenaid-built-in-refrigerator-wood-kitchen-overview-clear` |
| `/services/refrigerator-repair/viking/` | Текстовый hero БЕЗ фото |
| `/services/refrigerator-repair/monogram/` | Текстовый hero БЕЗ фото |

Для text-only hero сохранить H1, lead, breadcrumbs, оба CTA, diagnostic terms и реальные proof. Сетка одна колонка, ширина основного текста примерно 680–760px, без пустой media-колонки. Не заменять фото прибора портретом. Если photo=None, обработать OG image отдельно: существующая общая брендовая обложка/логотип Fortex, без битого URL и без вызова изображения с None.

Фото выбранного прибора может повторяться между разными URL, но не дважды на одной странице в соседних блоках. Переводить все брендовые услуги на собственные новые URL не нужно.

## 5. Запреты на автоподстановку и перенос деталей

- Удалить из hero/категорий: `wolf-top-off`, `job-oven-bake-element-red`, `job-oven-broil-element-glow`, `no-brand-dryer-drum-rollers-check-detail-clear`, `job-brand-maytag-dishwasher-circulation-pump`, `lg-thinq`, Viking microwave со снятой крышкой. Оригиналы и их применение в подтверждённых историях не удалять.
- Не подставлять один KitchenAid холодильник в Thermador/Viking/Monogram/Fisher & Paykel.
- Не переносить удалённые фото автоматически в истории: соответствие бренду, визиту, диагнозу и результату должно быть подтверждено. В этой задаче истории не придумывать.
- Не добавлять stock, генерацию, символические нагреватели, иконки-прямоугольники или текст «фото скоро».
- Портрет `fortex-trust-portrait` в существующих блоках Why Fortex сохраняется. Не тиражировать его в пустых приборных слотах.

## 6. Реализация

В `site_gen/brands.py` задать явные данные категорий и выбранных фотокарточек. Отключить `_photo_for`/наследование фото hero связанной услуги для этой новой секции брендов: это и породило иллюстрации духовки через нагреватель.

`products` остаётся источником всех обслуживаемых категорий/ссылок, а отдельное поле содержит только утверждённые фото-карточки. У Sub-Zero сохранить текущий `text_products`. Не потерять старые категории при выборе новой верстки.

Новые изображения регистрировать в штатном `WEB_COPIES`, получать JPEG/WebP/AVIF через существующий пайплайн. Не переименовывать/перезаписывать оригиналы. Crop задавать по реальным границам выбранного прибора, проверив результат визуально. Не повышать разрешение выше размера исходника.

Для всех новых героев указать width/height, корректный responsive sizes и eager/high. Карточки ниже первого экрана — lazy. При изменении пикселей уже существующего immutable URL использовать версию или новое имя и проверить реальный currentSrc.

Использовать отдельные классы брендовых категорий и фотокарточек, не глобальный `.type-card`. Коммит `39f9547` уже изолировал правила Sub-Zero; сохранить это исправление. Не менять общие сервисные карточки случайно.

Сохранить URL, canonical, формы, аналитику, цены, гарантии, часы и существующие тексты технических блоков. Не вводить новые заявления factory-authorized, same-day guarantee или наличие всех деталей на машине. Проверить schema/OG, если изменены связанные поля; не создавать фиктивные рейтинги/кейсы.

## 7. Проверка и публикация

1. Подготовить краткий manifest page → hero → category photos по таблицам этого документа и сверить наличие всех файлов.
2. Собрать сайт и проверить все 13+19 URL, внутренние ссылки категорий, #request и OG изображение на страницах без hero.
3. В браузере desktop 1440 и mobile 390/360: все страницы без горизонтального скролла, нет разбитых изображений, пустых media-колонок и заглушек; прибор узнаваем и не срезан.
4. На LG/Samsung/KitchenAid показать обе фотокарточки полностью. Верхняя Samsung dryer не обрезана по панели, обе KitchenAid ovens видны; панель KitchenAid cooktop целиком, инструмент и нога исключены из кадра.
5. Проверить CTA, меню, переход к форме, доступность полей и нижнюю мобильную панель. Реальную заявку диспетчеру ради визуальной проверки не отправлять.
6. Сравнить до/после общую страницу услуги и главную: глобальный CSS не изменил их верстку. Проверить сохранение утверждённого Sub-Zero и trust portrait.
7. Опубликовать по обычному процессу проекта; публикация включена в поручение. Проверить production отдельно от preview, actual currentSrc и доступность ассетов.
8. Сохранить отчёт в обычной папке `fortex-ops-bot/docs/changes/`: коммит, URL, manifest использованных фото и свежие desktop/mobile скриншоты. Чётко написать, какие проверки выполнены реально и где остаются ограничения.

Если атрибуция выбранного файла конфликтует с известными данными, не выдавать его за нужный бренд: остановить использование только этого изображения, оставить соответствующую категорию текстом и указать конкретный конфликт в отчёте. Остальная работа и публикация от новых фотографий не зависят.
