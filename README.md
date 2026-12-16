# 🌸 ASCII Lily - Blooming Flower in a Web of Connections

[English](#english) | [Русский](#russian)

---

<a name="english"></a>
## 🇬🇧 English

A mesmerizing ASCII animation of a lily flower blooming within a delicate web of glowing threads. Watch as six nodes connect through graceful arcs, then a lily unfolds petal by petal with golden stamens, spotted patterns, pollen bursts, and rippling waves of light.

### ✨ Features

- **Network Formation** - Six nodes connected by thin glowing threads
- **Growing Connections** - Threads reach out and find each other with animated growth
- **Lily Bloom** - Six tepals (petals) unfurl one by one in a natural sequence
- **Procedural Petals** - Each tepal has wavy margins, spotted patterns, and realistic curvature
- **Golden Stamens** - Six filaments with anthers that extend from the flower center
- **Pollen Animation** - Golden dust bursts from the flower and continuously rises
- **Light Ripples** - Concentric waves emanate from the opening bloom
- **Glow Wave** - Sweeping wave of light in the finale
- **Heartbeat Effect** - Synchronized pulse with gentle size oscillation

### 🎥 Demo

Run the script to generate your own video and watch the lily bloom in ASCII!

### 🚀 Usage

```bash
python lily.py
```

The animation will display in a Pygame window with ASCII art rendered in real-time.

### 📦 Requirements

- Python 3.x
- numpy
- pygame
- engine.py (included)

#### Install dependencies
```bash
pip install numpy pygame
```

### 🎨 Technical Details

- **Resolution**: 90x44 character grid (720x704 pixels)
- **BPM**: 72 (heartbeat synchronization)
- **Rendering**: Real-time ASCII field composition
- **Effects**: Procedural geometry, particle systems, glow layers

### 🌸 Animation Timeline

1. **Connect (0-3s)** - Threads reach out from nodes, network forms
2. **Unfold (3-11s)** - Lily blooms petal by petal, stamens extend
3. **Bloom (11-18s)** - Full bloom, pollen rises, breathing motion
4. **Finale (18-20s)** - Glow wave sweeps, sparks rise (loops)

### 🌼 Flower Anatomy

#### Tepals (6 total)
- **Opening sequence**: Outer three first (0, 2, 4), then inner three (1, 3, 5)
- **Shape**: Elongated with curved tips that sweep aside
- **Margins**: Wavy edges created by sine wave modulation
- **Patterns**: Spotted markings concentrated near base
- **Coloring**: Gradient from pink base to white tips
- **Throat**: Golden center where tepals meet

#### Stamens (6 total)
- **Filaments**: Curved golden threads
- **Anthers**: Thickened tips at 86% length
- **Timing**: Extend after petals have opened
- **Motion**: Gentle sway synchronized with heartbeat
- **Character**: `:` for filament, `@` for anther

#### Network Web
- **Nodes**: 7 total (1 center + 6 around hexagon)
- **Links**: 12 connections (6 radial + 6 perimeter)
- **Growth**: Each thread grows from start to end node
- **Pulse**: Traveling pulse effect along each thread
- **Characters**: `/`, `\`, `|`, `-` based on direction
- **Growing tip**: `*` character at leading edge

### 🔬 Technical Implementation

#### Petal Geometry
```
- Rotation and projection with tilt
- Length controlled by unfurling parameter
- Width follows sin(π * s^0.75)^1.25 profile
- Curl sweeps tip aside: d - curl * L * s²
- Wavy margin: width * (1 + 0.09 * sin(s*17))
- Spotted pattern: sin product at two frequencies
```

#### Network Connections
```
- Nodes arranged in hexagonal pattern
- Bezier curves with control point offset
- Growing animation via parameter 0→1
- Direction-based character selection
- Traveling pulse: exp(-((s - phase)/0.04)²)
```

#### Particle System
- **Node glow**: Soft radial gradient at each node
- **Pollen burst**: 24 particles radiate outward at full bloom
- **Rising pollen**: 24 particles continuously rise and loop
- **Trajectory**: Parabolic motion with sine wave drift
- **Rendering**: Soft glow blits + ASCII `*` overlay

### 🎭 Color Palette

**Petal colors:**
- Base pink: `(54, 4, 22)` RGB
- Mid pink: `(186, 18, 66)` RGB
- Bright pink: `(255, 58, 112)` RGB
- Light pink: `(255, 176, 204)` RGB

**Thread color:**
- Soft pink-white: `(255, 186, 216)` RGB

**Gold (stamens & pollen):**
- Rich gold: `(255, 198, 70)` RGB

### 💫 Special Effects

- **Heartbeat pulse** - `exp(-(t % period) * 5)` creates kick
- **Ease function** - Overshoot easing: `2.7x³ + 1.7x²`
- **Smooth step** - Smoothstep interpolation for transitions
- **Glow blending** - Additive soft light layers
- **Fuzzy margins** - Random cell distribution at petal edges
- **Light ripples** - Gaussian rings expanding from center
- **Glow wave** - Radial wave sweeping outward in finale

### 🎬 Rendering Pipeline

1. **Network Layer** - Render connecting threads and nodes
2. **Flower Layer** - Render lily petals with shading
3. **Stamen Layer** - Render golden filaments and anthers
4. **Ripple Layer** - Render expanding light rings
5. **Particle Layer** - Render glows and rising pollen
6. **Composition** - Blend layers with proper depth ordering
7. **ASCII Conversion** - Luminance → character density
8. **Display** - Real-time output to Pygame window

### 🌺 Petal Details

Each petal has:
- **Coverage map** - Defines petal boundary
- **Luminance map** - Lighting and shading
- **Position map** - Distance along petal for coloring
- **Shadow map** - Soft shadow for depth

Petal features:
- **Lit margin** - Bright edge where light catches
- **Center vein** - Slight brightness along centerline
- **Spot pattern** - Dark spots near base (authentic lily detail)
- **Fuzzy edge** - Random cells create hairy margin
- **Golden throat** - Warm glow at flower center

### 📊 Statistics Display

The animation tracks and displays:
- **Nodes**: Number of lit connection points
- **Links**: Number of formed connections
- **Petals**: Number of opened tepals
- **Open**: Overall bloom progress (0-1)
- **Pollen**: Number of visible pollen particles
- **BPM**: Heartbeat tempo (72)
- **Beat**: Current beat phase (0-1)

### 📄 License

MIT License - Feel free to use and modify!

### 🌸 Made with Elegance

Created with Python, numpy, pygame, and appreciation for botanical beauty! 🌺

---

<a name="russian"></a>
## 🇷🇺 Русский

Завораживающая ASCII-анимация цветка лилии, распускающегося внутри деликатной сети светящихся нитей. Наблюдайте, как шесть узлов соединяются грациозными дугами, а затем лилия раскрывается лепесток за лепестком с золотыми тычинками, пятнистыми узорами, взрывами пыльцы и пульсирующими волнами света.

### ✨ Особенности

- **Формирование сети** - Шесть узлов, соединённых тонкими светящимися нитями
- **Растущие соединения** - Нити тянутся и находят друг друга с анимированным ростом
- **Цветение лилии** - Шесть лепестков раскрываются один за другим в естественной последовательности
- **Процедурные лепестки** - Каждый лепесток имеет волнистые края, пятнистые узоры и реалистичную кривизну
- **Золотые тычинки** - Шесть нитей с пыльниками, выходящими из центра цветка
- **Анимация пыльцы** - Золотая пыль вырывается из цветка и непрерывно поднимается
- **Световые рябь** - Концентрические волны исходят от раскрывающегося бутона
- **Волна свечения** - Скользящая волна света в финале
- **Эффект сердцебиения** - Синхронизированная пульсация с легкой осцилляцией размера

### 🎥 Демо

Запустите скрипт, чтобы увидеть цветение лилии в ASCII!

### 🚀 Использование

```bash
python lily.py
```

Анимация отобразится в окне Pygame с ASCII-артом, отрисованным в реальном времени.

### 📦 Требования

- Python 3.x
- numpy
- pygame
- engine.py (включён)

#### Установка зависимостей
```bash
pip install numpy pygame
```

### 🎨 Технические детали

- **Разрешение**: сетка 90x44 символов (720x704 пикселей)
- **BPM**: 72 (синхронизация сердцебиения)
- **Рендеринг**: ASCII-поле в реальном времени
- **Эффекты**: Процедурная геометрия, системы частиц, слои свечения

### 🌸 Временная шкала анимации

1. **Соединение (0-3с)** - Нити тянутся от узлов, формируется сеть
2. **Раскрытие (3-11с)** - Лилия цветёт лепесток за лепестком, выдвигаются тычинки
3. **Цветение (11-18с)** - Полное цветение, поднимается пыльца, дышащее движение
4. **Финал (18-20с)** - Волна свечения проходит, поднимаются искры (зацикливается)

### 🌼 Анатомия цветка

#### Лепестки (6 штук)
- **Последовательность раскрытия**: Сначала внешние три (0, 2, 4), затем внутренние три (1, 3, 5)
- **Форма**: Удлинённые с изогнутыми кончиками, отклоняющимися в сторону
- **Края**: Волнистые края, созданные синусоидальной модуляцией
- **Узоры**: Пятнистые отметины, сконцентрированные у основания
- **Окраска**: Градиент от розового основания к белым кончикам
- **Зев**: Золотой центр, где встречаются лепестки

#### Тычинки (6 штук)
- **Нити**: Изогнутые золотые нити
- **Пыльники**: Утолщённые кончики на 86% длины
- **Таймирование**: Вытягиваются после раскрытия лепестков
- **Движение**: Лёгкое покачивание, синхронизированное с сердцебиением
- **Символы**: `:` для нити, `@` для пыльника

#### Сеть паутины
- **Узлы**: 7 штук (1 центральный + 6 вокруг шестиугольника)
- **Связи**: 12 соединений (6 радиальных + 6 периметральных)
- **Рост**: Каждая нить растёт от начального до конечного узла
- **Пульс**: Эффект путешествующего пульса вдоль каждой нити
- **Символы**: `/`, `\`, `|`, `-` в зависимости от направления
- **Растущий кончик**: символ `*` на ведущем крае

### 🔬 Техническая реализация

#### Геометрия лепестка
```
- Вращение и проекция с наклоном
- Длина контролируется параметром раскрытия
- Ширина следует профилю sin(π * s^0.75)^1.25
- Изгиб отводит кончик: d - curl * L * s²
- Волнистый край: width * (1 + 0.09 * sin(s*17))
- Пятнистый узор: произведение синусов на двух частотах
```

#### Сетевые соединения
```
- Узлы расположены шестиугольником
- Кривые Безье со смещённой контрольной точкой
- Анимация роста через параметр 0→1
- Выбор символа на основе направления
- Путешествующий пульс: exp(-((s - phase)/0.04)²)
```

#### Система частиц
- **Свечение узлов**: Мягкий радиальный градиент в каждом узле
- **Взрыв пыльцы**: 24 частицы излучаются наружу при полном цветении
- **Поднимающаяся пыльца**: 24 частицы непрерывно поднимаются и зацикливаются
- **Траектория**: Параболическое движение с дрейфом по синусоиде
- **Рендеринг**: Мягкое свечение + наложение ASCII `*`

### 🎭 Цветовая палитра

**Цвета лепестков:**
- Базовый розовый: `(54, 4, 22)` RGB
- Средний розовый: `(186, 18, 66)` RGB
- Яркий розовый: `(255, 58, 112)` RGB
- Светло-розовый: `(255, 176, 204)` RGB

**Цвет нитей:**
- Мягкий розово-белый: `(255, 186, 216)` RGB

**Золото (тычинки и пыльца):**
- Насыщенное золото: `(255, 198, 70)` RGB

### 💫 Специальные эффекты

- **Пульс сердцебиения** - `exp(-(t % period) * 5)` создаёт удар
- **Функция плавности** - Плавность с перелётом: `2.7x³ + 1.7x²`
- **Плавный шаг** - Интерполяция smoothstep для переходов
- **Смешивание свечения** - Аддитивные слои мягкого света
- **Пушистые края** - Случайное распределение ячеек на краях лепестков
- **Световые рябь** - Гауссовы кольца, расширяющиеся от центра
- **Волна свечения** - Радиальная волна, проходящая наружу в финале

### 🎬 Конвейер рендеринга

1. **Слой сети** - Рендеринг соединяющих нитей и узлов
2. **Слой цветка** - Рендеринг лепестков лилии с затенением
3. **Слой тычинок** - Рендеринг золотых нитей и пыльников
4. **Слой ряби** - Рендеринг расширяющихся световых колец
5. **Слой частиц** - Рендеринг свечения и поднимающейся пыльцы
6. **Композиция** - Смешивание слоёв с правильной сортировкой по глубине
7. **Преобразование в ASCII** - Яркость → плотность символов
8. **Отображение** - Вывод в реальном времени в окно Pygame

### 🌺 Детали лепестка

Каждый лепесток имеет:
- **Карту покрытия** - Определяет границу лепестка
- **Карту яркости** - Освещение и затенение
- **Карту позиции** - Расстояние вдоль лепестка для окраски
- **Карту тени** - Мягкая тень для глубины

Особенности лепестка:
- **Освещённый край** - Яркий край, где ловится свет
- **Центральная жилка** - Лёгкая яркость вдоль центральной линии
- **Узор пятен** - Тёмные пятна у основания (аутентичная деталь лилии)
- **Пушистый край** - Случайные ячейки создают волосатый край
- **Золотой зев** - Тёплое свечение в центре цветка

### 📊 Отображение статистики

Анимация отслеживает и отображает:
- **Nodes**: Количество светящихся точек соединения
- **Links**: Количество сформированных связей
- **Petals**: Количество раскрытых лепестков
- **Open**: Общий прогресс цветения (0-1)
- **Pollen**: Количество видимых частиц пыльцы
- **BPM**: Темп сердцебиения (72)
- **Beat**: Текущая фаза удара (0-1)

### 📄 Лицензия

MIT License - используйте и изменяйте свободно!

### 🌸 Сделано с элегантностью

Создано с помощью Python, numpy, pygame и восхищения ботанической красотой! 🌺

---

⭐ Если вам понравился этот проект, поставьте звезду! / If you like this project, give it a star!