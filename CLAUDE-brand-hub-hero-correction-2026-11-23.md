# Уточнение владельца: общий брендовый первый экран представляет весь сервис

## Приоритет и состояние

Этот документ исправляет назначения hero и размещение приборных фотографий только на 13 страницах `/brands/<brand>/` из предыдущего `CLAUDE-brand-photos-implementation-2026-11-23.md`. Остальные выбранные исходники, корректные crop, текстовые категории, /brands/ и исправления CSS сохраняются.

Отчёт о выполненной preview-версии: `/Users/max/Documents/fortex-ops-bot/docs/changes/2026-11-23-brand-photos.md`, коммиты `dc6bbd6`, `96f5aef`. В отчёте указано, что публикации на production ещё не было. Проверить актуальный HEAD перед работой.

Замечание владельца: посетитель с LG dishwasher не должен встречать общий брендовый сайт, визуально представленный только холодильником. Один прибор в hero не показывает весь набор услуг. Нельзя утверждать, что это измеренно снижает конверсию: это согласованное исправление смысла и навигации.

## 1. Общий hero всех 13 брендов

На `/brands/sub-zero/`, `/brands/wolf/`, `/brands/viking/`, `/brands/thermador/`, `/brands/lg/`, `/brands/samsung/`, `/brands/ge/`, `/brands/whirlpool/`, `/brands/bosch/`, `/brands/fisher-paykel/`, `/brands/hoshizaki/`, `/brands/kitchenaid/`, `/brands/monogram/`:

- Hero-фото: `fortex-trust-portrait`, реальный техник в футболке Fortex, crop 4:3. Не коллаж приборов, не холодильник, не разобранные узлы.
- H1, регион, условия диагностики, реальные proof и CTA сохранить.
- В lead видимым текстом перечислить фактически обслуживаемые категории этого бренда. Для LG: `We repair LG refrigerators, dishwashers, washers, dryers, ranges, cooktops and microwaves in Orange County.` Не добавлять бренду категории, которых нет в текущих согласованных данных.
- После lead и ДО основных CTA добавить компактные текстовые ссылки выбора техники. У LG: `Refrigerators`, `Dishwashers`, `Washers`, `Dryers`, `Ranges & cooktops`, `Microwaves`.
- Для остальных брендов брать полный список из текущих согласованных categories/products. Sub-Zero — три новые объединённые категории, а не старые Built-in / Integrated.
- Эти ссылки ведут к соответствующей карточке категории ниже (у каждой стабильный id). Внутри карточки остаётся ссылка на реальную страницу услуги. Так можно подсветить категорию без ложного перехода на общую страницу с другим брендом.
- Нормальный контраст, небольшие ссылки/outline chips, автоматический перенос строк. Не карусель, не большой второй ряд карточек и не огромные иконки. На телефоне все ссылки доступны без горизонтального свайпа. Учесть sticky header через scroll-margin-top.
- H1, перечень техники и основные CTA предшествуют фотографии в мобильном DOM/визуальном порядке. Портрет не отодвигает смысл и запись вниз.
- Портрет один раз на странице. В Why Fortex оставить преимущества, `show_photo=False`, корректную текстовую ширину и отсутствие пустой колонки.
- На общих страницах брендов OG — уже созданный `fortex-og-portrait` 1200×630. Приборные OG на страницах конкретных услуг не менять.

## 2. Реализация: отделить брендовый hero от hero услуги

В `render_brand` передавать портрет явно или использовать отдельное поле `brand_hub_hero`. Не переопределять `b['photo']` глобально без проверки всех потребителей: это поле может использоваться в других местах, а услуга должна сохранять свой выбранный прибор.

`render_combo` / `render_combo_v2`: сохранить индивидуальные назначения приборов из предыдущего ТЗ. Например:

- `/services/refrigerator-repair/lg/` — `lg-fridge-overview-trust`.
- `/services/washing-machine-repair/lg/` — `lg-washer-overview-trust`.
- `/services/dryer-repair/lg/` — `lg-dryer-overview-trust`.
- Sub-Zero refrigerator — исправленный общий Sub-Zero без потолка.
- Там, где нет правильного общего вида конкретного прибора, сохранить уже выбранный нейтральный портрет.

Это изменение не затрагивает главную, общие страницы услуг и /brands/.

## 3. Приборные фотографии ниже: конкретные назначения

Все категории сначала видны текстом. Затем компактный блок `Examples of {Brand} appliances we service`. Это примеры, а не исчерпывающий каталог моделей и не подтверждение результата ремонта. Добавить общую подпись: `These are examples of the appliances we service. See the full list above.`

| Бренд | Фото примеров и ссылки |
|---|---|
| Sub-Zero | `sub-zero-built-in-refrigerator-overview-l302`: `Refrigerators & freezers`, ссылка на `/services/refrigerator-repair/sub-zero/`. Один компактный пример, без panel-ready рабочего кадра. |
| Wolf | `wolf-front`: `Ranges`, `/services/stove-cooktop-repair/wolf/`. Разобранную поверхность и нагреватель не возвращать. |
| Viking | `viking-range-48`: `Ranges & rangetops`, `/services/stove-cooktop-repair/viking/`. Viking microwave со снятым корпусом исключена. |
| Thermador | `thermador-range`: `Ranges & cooktops`, `/services/stove-cooktop-repair/thermador/`. Не заменять нагревателем. |
| LG | Три карточки: `lg-fridge-overview-trust` → Refrigerator; `lg-washer-overview-trust` → Washer; `lg-dryer-overview-trust` → Dryer. Ссылки на соответствующие LG услуги из предыдущего ТЗ. |
| Samsung | Три карточки: `samsung-family-hub` → Refrigerator; `samsung-washer-overview-trust` → Washer; `samsung-dryer-overview-trust` → Dryer. Соответствующие Samsung услуги. |
| GE | `ge-washer-front-load-overview-clear`: `Washers`, `/services/washing-machine-repair/ge/`. Остальные категории текстом, без принудительного второго снимка. |
| Whirlpool | Примеров с фото нет. Ни ролики, ни насос Maytag, ни верхнюю панель вместо целого прибора не ставить. Секцию примеров целиком не выводить. |
| Bosch | `job-dishwasher-stainless-front`: `Dishwashers`, `/services/dishwasher-repair/bosch/`. Другие приборы остаются в полном списке категорий. |
| Fisher & Paykel | `fisher-paykel-dishdrawer-card`: `DishDrawer dishwashers`, `/services/dishwasher-repair/fisher-paykel/`. Сохранить согласованный crop, оба ящика. |
| Hoshizaki | `hoshizaki-ice-machine-undercounter-overview-clear`: `Undercounter ice machines`, `/services/ice-machine-repair/hoshizaki/`. Не называть изображённый аппарат flaker. |
| KitchenAid | Три карточки: `kitchenaid-built-in-refrigerator-wood-kitchen-overview-clear` → `/services/refrigerator-repair/kitchenaid/`; `kitchenaid-wall-ovens-overview-trust` → `/services/oven-repair/`; `kitchenaid-cooktop-overview-trust` → `/services/stove-cooktop-repair/`. |
| Monogram | Секцию примеров не выводить. Фото открытой dishwasher с пальцем на панели не выбран общий пример; правильного холодильника нет. |

Для новых перенесённых примеров дать только подпись видимого прибора, например `Wolf range with red control knobs`, без выдуманного диагноза, города, даты и результата. Существующие согласованные подписи LG/Samsung/KitchenAid сохранить.

Один пример не растягивать на всю ширину: max-width карточки около 360–420px, media не выше 300px на телефоне. Три примера — три колонки desktop, одна mobile. Использовать существующие утверждённые crop/contain, обе духовки и вся поверхность cooktop остаются видимыми. Одну фотографию не повторять в других секциях той же страницы.

Не переносить эти блоки вверх перед полным списком категорий: dishwasher должен быть виден посетителю до фотографий трёх других приборов. Если примеры дают чрезмерную высоту на телефоне, сократить описания/отступы; обязательный список техники и запись всегда важнее фото.

## 4. Проверка и публикация

1. Все 13 brand hubs: портрет в hero, все категории перечислены до фото на телефоне, ссылки выбора техники работают, Why Fortex без второго портрета.
2. На LG явно видна Dishwasher в lead/навигации и полном списке, хотя её снимка нет. Проверить такой же сценарий для любой категории без фото у каждого бренда.
3. Все 19 страниц бренд + услуга сохраняют свои утверждённые приборные hero/портреты; OG правильные.
4. Примеры ниже соответствуют таблице, отсутствующие фото не заменены иконками/разборкой, подписи не выдают один пример за всю линейку.
5. Браузер desktop 1440 и mobile 390/360, без горизонтального скролла и обрезки, рабочие anchors с учётом шапки. Проверить обычную загрузку с анимациями, не только размеры элементов.
6. Сборка и внутренние ссылки. Подготовить preview со свежими скриншотами LG (полный верх и переход к категориям), Wolf, Whirlpool, KitchenAid и одной конкретной LG услуги. Затем выполнить обычный процесс публикации, если иной текущий инструкцией владельца не задано ожидание preview. В отчёте различать preview и production.

Владелец обозначил смысловое исправление для общих страниц брендов; не откатывать остальную уже сделанную работу с фотографиями.
