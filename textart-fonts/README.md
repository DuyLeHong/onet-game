# Text Art downloadable fonts

Font catalogue for the iOS app "Text Art - Name Art". The app fetches `manifest.json`, lists the fonts that match the user's language, downloads a font on demand, checks its SHA-256 and registers it with CoreText.

- Manifest URL: https://duylehong.github.io/onet-game/textart-fonts/manifest.json
- File paths in the manifest are relative to the manifest URL.
- Every font here is licensed under the SIL Open Font License 1.1, which allows bundling and redistribution with software. Each font folder holds the unmodified font file from https://github.com/google/fonts (only the file name was changed) and its own `OFL.txt` with the copyright notice.
- Fonts must not be sold on their own. Keep `OFL.txt` next to each font.

## Manifest fields

`id` stable slug, `family` display name, `postscriptName` name to pass to `UIFont(name:size:)`, `file` relative path, `bytes`, `sha256`, `scripts` writing systems fully covered (checked against the font's character map), `languages` matching app language codes, `category`, `license` (SPDX id), `licenseFile`, `copyright`, `fontVersion`, `source`, `preview` sample text.

Adding a font: add a folder under `fonts/`, add its entry to `manifest.json`, and bump `updated`. Never change the bytes of a published file without changing its `sha256`.

## Fonts (226)

| Family | id | Scripts | Category | Size | License |
|---|---|---|---|---|---|
| Abril Fatface | `abrilfatface` | latin, latin-ext | display | 0.06 MB | [OFL-1.1](fonts/abrilfatface/OFL.txt) |
| Advent Pro | `adventpro` | latin, latin-ext, greek, cyrillic | sans | 0.24 MB | [OFL-1.1](fonts/adventpro/OFL.txt) |
| Alegreya | `alegreya` | latin, latin-ext, vietnamese, greek, cyrillic | serif | 0.41 MB | [OFL-1.1](fonts/alegreya/OFL.txt) |
| Alfa Slab One | `alfaslabone` | latin, latin-ext, vietnamese | display | 0.09 MB | [OFL-1.1](fonts/alfaslabone/OFL.txt) |
| Alkalami | `alkalami` | latin, arabic | calligraphy | 0.14 MB | [OFL-1.1](fonts/alkalami/OFL.txt) |
| Alyamama | `alyamama` | latin, latin-ext, arabic, greek | serif | 0.21 MB | [OFL-1.1](fonts/alyamama/OFL.txt) |
| Amatic SC | `amaticsc` | latin, latin-ext, vietnamese, hebrew, cyrillic | handwriting | 0.14 MB | [OFL-1.1](fonts/amaticsc/OFL.txt) |
| Amiri | `amiri` | latin, latin-ext, arabic | serif | 0.41 MB | [OFL-1.1](fonts/amiri/OFL.txt) |
| Amita | `amita` | latin, latin-ext, devanagari | handwriting | 0.21 MB | [OFL-1.1](fonts/amita/OFL.txt) |
| Anton | `anton` | latin, latin-ext, vietnamese | display | 0.16 MB | [OFL-1.1](fonts/anton/OFL.txt) |
| Anuphan | `anuphan` | latin, latin-ext, thai | sans | 0.22 MB | [OFL-1.1](fonts/anuphan/OFL.txt) |
| Archivo Black | `archivoblack` | latin, latin-ext | sans | 0.09 MB | [OFL-1.1](fonts/archivoblack/OFL.txt) |
| Aref Ruqaa | `arefruqaa` | latin, arabic | calligraphy | 0.11 MB | [OFL-1.1](fonts/arefruqaa/OFL.txt) |
| Athiti | `athiti` | latin, latin-ext, vietnamese, thai | sans | 0.18 MB | [OFL-1.1](fonts/athiti/OFL.txt) |
| Badeen Display | `badeendisplay` | latin, latin-ext, arabic | display | 0.08 MB | [OFL-1.1](fonts/badeendisplay/OFL.txt) |
| Bagel Fat One | `bagelfatone` | latin, hangul | display | 1.51 MB | [OFL-1.1](fonts/bagelfatone/OFL.txt) |
| Bahianita | `bahianita` | latin, latin-ext, vietnamese | display | 0.14 MB | [OFL-1.1](fonts/bahianita/OFL.txt) |
| Bai Jamjuree | `baijamjuree` | latin, latin-ext, vietnamese, thai | sans | 0.08 MB | [OFL-1.1](fonts/baijamjuree/OFL.txt) |
| Baloo 2 | `baloo2` | latin, latin-ext, vietnamese, devanagari | display | 0.65 MB | [OFL-1.1](fonts/baloo2/OFL.txt) |
| Baloo Bhaijaan 2 | `baloobhaijaan2` | latin, latin-ext, vietnamese, arabic | display | 0.27 MB | [OFL-1.1](fonts/baloobhaijaan2/OFL.txt) |
| Bangers | `bangers` | latin, latin-ext, vietnamese | display | 0.09 MB | [OFL-1.1](fonts/bangers/OFL.txt) |
| Be Vietnam Pro | `bevietnampro` | latin, latin-ext, vietnamese | sans | 0.13 MB | [OFL-1.1](fonts/bevietnampro/OFL.txt) |
| Bebas Neue | `bebasneue` | latin, latin-ext | display | 0.06 MB | [OFL-1.1](fonts/bebasneue/OFL.txt) |
| Beiruti | `beiruti` | latin, latin-ext, vietnamese, arabic | sans | 0.65 MB | [OFL-1.1](fonts/beiruti/OFL.txt) |
| Bellefair | `bellefair` | latin, latin-ext, hebrew | serif | 0.06 MB | [OFL-1.1](fonts/bellefair/OFL.txt) |
| BIZ UDPGothic Bold | `bizudpgothicbold` | latin, latin-ext, japanese, greek, cyrillic | sans | 4.43 MB | [OFL-1.1](fonts/bizudpgothicbold/OFL.txt) |
| Black Han Sans | `blackhansans` | latin, hangul | sans | 0.95 MB | [OFL-1.1](fonts/blackhansans/OFL.txt) |
| Blaka | `blaka` | latin, latin-ext, arabic | display | 0.06 MB | [OFL-1.1](fonts/blaka/OFL.txt) |
| Blaka Hollow | `blakahollow` | latin, latin-ext, arabic | display | 0.07 MB | [OFL-1.1](fonts/blakahollow/OFL.txt) |
| Bungee | `bungee` | latin, latin-ext, vietnamese | display | 0.11 MB | [OFL-1.1](fonts/bungee/OFL.txt) |
| Bungee Inline | `bungeeinline` | latin, latin-ext, vietnamese | display | 0.15 MB | [OFL-1.1](fonts/bungeeinline/OFL.txt) |
| Bungee Shade | `bungeeshade` | latin, latin-ext, vietnamese | display | 0.29 MB | [OFL-1.1](fonts/bungeeshade/OFL.txt) |
| Bungee Spice | `bungeespice` | latin, latin-ext, vietnamese | display | 1.43 MB | [OFL-1.1](fonts/bungeespice/OFL.txt) |
| Cairo | `cairo` | latin, latin-ext, arabic | display | 0.57 MB | [OFL-1.1](fonts/cairo/OFL.txt) |
| Cardo | `cardo` | latin, latin-ext, hebrew, greek | serif | 0.38 MB | [OFL-1.1](fonts/cardo/OFL.txt) |
| Caudex | `caudex` | latin, latin-ext, greek | serif | 0.44 MB | [OFL-1.1](fonts/caudex/OFL.txt) |
| Caveat | `caveat` | latin, latin-ext, cyrillic | handwriting | 0.38 MB | [OFL-1.1](fonts/caveat/OFL.txt) |
| Chakra Petch | `chakrapetch` | latin, latin-ext, vietnamese, thai | sans | 0.07 MB | [OFL-1.1](fonts/chakrapetch/OFL.txt) |
| Chakra Petch Bold | `chakrapetchbold` | latin, latin-ext, vietnamese, thai | display | 0.07 MB | [OFL-1.1](fonts/chakrapetchbold/OFL.txt) |
| Changa | `changa` | latin, latin-ext, arabic | sans | 0.13 MB | [OFL-1.1](fonts/changa/OFL.txt) |
| Charm | `charm` | latin, latin-ext, vietnamese, thai | calligraphy | 0.13 MB | [OFL-1.1](fonts/charm/OFL.txt) |
| Charm Bold | `charmbold` | latin, latin-ext, vietnamese, thai | calligraphy | 0.13 MB | [OFL-1.1](fonts/charmbold/OFL.txt) |
| Charmonman | `charmonman` | latin, latin-ext, vietnamese, thai | calligraphy | 0.11 MB | [OFL-1.1](fonts/charmonman/OFL.txt) |
| Charmonman Bold | `charmonmanbold` | latin, latin-ext, vietnamese, thai | calligraphy | 0.11 MB | [OFL-1.1](fonts/charmonmanbold/OFL.txt) |
| Chocolate Classical Sans | `chocolateclassicalsans` | latin, latin-ext, vietnamese, han-traditional, greek, cyrillic | sans | 11.62 MB | [OFL-1.1](fonts/chocolateclassicalsans/OFL.txt) |
| Chonburi | `chonburi` | latin, latin-ext, vietnamese, thai | display | 0.16 MB | [OFL-1.1](fonts/chonburi/OFL.txt) |
| Cinzel | `cinzel` | latin, latin-ext | serif | 0.12 MB | [OFL-1.1](fonts/cinzel/OFL.txt) |
| Cinzel Decorative | `cinzeldecorative` | latin, latin-ext | display | 0.06 MB | [OFL-1.1](fonts/cinzeldecorative/OFL.txt) |
| Comfortaa | `comfortaa` | latin, latin-ext, vietnamese, greek, cyrillic | display | 0.19 MB | [OFL-1.1](fonts/comfortaa/OFL.txt) |
| Courgette | `courgette` | latin, latin-ext | handwriting | 0.12 MB | [OFL-1.1](fonts/courgette/OFL.txt) |
| Creepster | `creepster` | latin | display | 0.06 MB | [OFL-1.1](fonts/creepster/OFL.txt) |
| Cute Font | `cutefont` | latin, hangul | display | 0.98 MB | [OFL-1.1](fonts/cutefont/OFL.txt) |
| Dancing Script | `dancingscript` | latin, latin-ext, vietnamese | handwriting | 0.13 MB | [OFL-1.1](fonts/dancingscript/OFL.txt) |
| Dela Gothic One | `delagothicone` | latin, latin-ext, vietnamese, japanese, greek, cyrillic | display | 2.39 MB | [OFL-1.1](fonts/delagothicone/OFL.txt) |
| Diphylleia | `diphylleia` | latin, hangul | serif | 1.86 MB | [OFL-1.1](fonts/diphylleia/OFL.txt) |
| DM Serif Display | `dmserifdisplay` | latin, latin-ext | serif | 0.07 MB | [OFL-1.1](fonts/dmserifdisplay/OFL.txt) |
| Do Hyeon | `dohyeon` | latin, hangul | sans | 0.84 MB | [OFL-1.1](fonts/dohyeon/OFL.txt) |
| Dokdo | `dokdo` | latin, hangul | display | 2.05 MB | [OFL-1.1](fonts/dokdo/OFL.txt) |
| Dongle | `dongle` | latin, latin-ext, vietnamese, hangul | sans | 4.25 MB | [OFL-1.1](fonts/dongle/OFL.txt) |
| DotGothic16 | `dotgothic16` | latin, japanese, cyrillic | sans | 1.97 MB | [OFL-1.1](fonts/dotgothic16/OFL.txt) |
| El Messiri | `elmessiri` | latin, latin-ext, arabic, cyrillic | sans | 0.13 MB | [OFL-1.1](fonts/elmessiri/OFL.txt) |
| Fahkwang | `fahkwang` | latin, latin-ext, vietnamese, thai | sans | 0.08 MB | [OFL-1.1](fonts/fahkwang/OFL.txt) |
| Fascinate Inline | `fascinateinline` | latin, latin-ext | display | 0.06 MB | [OFL-1.1](fonts/fascinateinline/OFL.txt) |
| Frank Ruhl Libre | `frankruhllibre` | latin, latin-ext, hebrew | serif | 0.17 MB | [OFL-1.1](fonts/frankruhllibre/OFL.txt) |
| Fustat | `fustat` | latin, latin-ext, arabic | sans | 0.16 MB | [OFL-1.1](fonts/fustat/OFL.txt) |
| Gaegu | `gaegu` | latin, hangul | handwriting | 3.02 MB | [OFL-1.1](fonts/gaegu/OFL.txt) |
| GFS Didot | `gfsdidot` | latin, latin-ext, vietnamese, greek | serif | 0.18 MB | [OFL-1.1](fonts/gfsdidot/OFL.txt) |
| Google Sans | `googlesans` | latin, latin-ext, vietnamese, thai, devanagari, arabic, hebrew, greek, cyrillic | sans | 4.74 MB | [OFL-1.1](fonts/googlesans/OFL.txt) |
| Google Sans Thai Loopless | `googlesansthailoopless` | latin, latin-ext, thai | sans | 0.21 MB | [OFL-1.1](fonts/googlesansthailoopless/OFL.txt) |
| Gotu | `gotu` | latin, latin-ext, vietnamese, devanagari | sans | 0.67 MB | [OFL-1.1](fonts/gotu/OFL.txt) |
| Great Vibes | `greatvibes` | latin, latin-ext, vietnamese, cyrillic | calligraphy | 0.44 MB | [OFL-1.1](fonts/greatvibes/OFL.txt) |
| Gugi | `gugi` | latin, hangul | display | 0.94 MB | [OFL-1.1](fonts/gugi/OFL.txt) |
| Gulzar | `gulzar` | latin, arabic | calligraphy | 0.92 MB | [OFL-1.1](fonts/gulzar/OFL.txt) |
| Hachi Maru Pop | `hachimarupop` | latin, japanese, cyrillic | handwriting | 4.18 MB | [OFL-1.1](fonts/hachimarupop/OFL.txt) |
| Harmattan | `harmattan` | latin, arabic | sans | 0.55 MB | [OFL-1.1](fonts/harmattan/OFL.txt) |
| Heebo | `heebo` | latin, latin-ext, hebrew | sans | 0.12 MB | [OFL-1.1](fonts/heebo/OFL.txt) |
| Hina Mincho | `hinamincho` | latin, latin-ext, vietnamese, japanese, cyrillic | serif | 6.15 MB | [OFL-1.1](fonts/hinamincho/OFL.txt) |
| Hind | `hind` | latin, latin-ext, devanagari | sans | 0.29 MB | [OFL-1.1](fonts/hind/OFL.txt) |
| Iansui | `iansui` | latin, han-traditional, cyrillic | handwriting | 8.98 MB | [OFL-1.1](fonts/iansui/OFL.txt) |
| IBM Plex Sans JP Bold | `ibmplexsansjpbold` | latin, japanese, cyrillic | sans | 2.28 MB | [OFL-1.1](fonts/ibmplexsansjpbold/OFL.txt) |
| IBM Plex Sans Thai | `ibmplexsansthai` | latin, thai | sans | 0.11 MB | [OFL-1.1](fonts/ibmplexsansthai/OFL.txt) |
| IBM Plex Sans Thai Looped | `ibmplexsansthailooped` | latin, thai | sans | 0.12 MB | [OFL-1.1](fonts/ibmplexsansthailooped/OFL.txt) |
| Indie Flower | `indieflower` | latin, latin-ext, vietnamese | handwriting | 0.10 MB | [OFL-1.1](fonts/indieflower/OFL.txt) |
| Itim | `itim` | latin, latin-ext, vietnamese, thai | handwriting | 0.35 MB | [OFL-1.1](fonts/itim/OFL.txt) |
| Jomhuria | `jomhuria` | latin, arabic | display | 0.16 MB | [OFL-1.1](fonts/jomhuria/OFL.txt) |
| Jua | `jua` | latin, hangul | sans | 2.02 MB | [OFL-1.1](fonts/jua/OFL.txt) |
| K2D | `k2d` | latin, latin-ext, vietnamese, thai | display | 0.09 MB | [OFL-1.1](fonts/k2d/OFL.txt) |
| K2D ExtraBold | `k2dextrabold` | latin, latin-ext, vietnamese, thai | display | 0.09 MB | [OFL-1.1](fonts/k2dextrabold/OFL.txt) |
| Kaisei Decol Bold | `kaiseidecolbold` | latin, japanese, cyrillic | display | 4.09 MB | [OFL-1.1](fonts/kaiseidecolbold/OFL.txt) |
| Kaisei HarunoUmi | `kaiseiharunoumi` | latin, japanese, cyrillic | serif | 4.36 MB | [OFL-1.1](fonts/kaiseiharunoumi/OFL.txt) |
| Kaisei Opti Bold | `kaiseioptibold` | latin, japanese, cyrillic | serif | 4.09 MB | [OFL-1.1](fonts/kaiseioptibold/OFL.txt) |
| Kaisei Tokumin ExtraBold | `kaiseitokuminextrabold` | latin, japanese, cyrillic | display | 4.35 MB | [OFL-1.1](fonts/kaiseitokuminextrabold/OFL.txt) |
| Kalam | `kalam` | latin, latin-ext, devanagari | handwriting | 0.41 MB | [OFL-1.1](fonts/kalam/OFL.txt) |
| Kanit | `kanit` | latin, latin-ext, vietnamese, thai | sans | 0.17 MB | [OFL-1.1](fonts/kanit/OFL.txt) |
| Kanit Black | `kanitblack` | latin, latin-ext, vietnamese, thai | display | 0.17 MB | [OFL-1.1](fonts/kanitblack/OFL.txt) |
| Karantina | `karantina` | latin, hebrew | display | 0.05 MB | [OFL-1.1](fonts/karantina/OFL.txt) |
| Katibeh | `katibeh` | latin, latin-ext, arabic | calligraphy | 0.18 MB | [OFL-1.1](fonts/katibeh/OFL.txt) |
| Kaushan Script | `kaushanscript` | latin, latin-ext | handwriting | 0.20 MB | [OFL-1.1](fonts/kaushanscript/OFL.txt) |
| Khand | `khand` | latin, latin-ext, devanagari | sans | 0.30 MB | [OFL-1.1](fonts/khand/OFL.txt) |
| Kiwi Maru Medium | `kiwimarumedium` | latin, japanese, cyrillic | display | 4.89 MB | [OFL-1.1](fonts/kiwimarumedium/OFL.txt) |
| Klee One SemiBold | `kleeonesemibold` | latin, japanese, cyrillic | handwriting | 8.49 MB | [OFL-1.1](fonts/kleeonesemibold/OFL.txt) |
| Kodchasan | `kodchasan` | latin, latin-ext, vietnamese, thai | sans | 0.10 MB | [OFL-1.1](fonts/kodchasan/OFL.txt) |
| KoHo | `koho` | latin, latin-ext, vietnamese, thai | sans | 0.09 MB | [OFL-1.1](fonts/koho/OFL.txt) |
| Krub | `krub` | latin, latin-ext, vietnamese, thai | sans | 0.09 MB | [OFL-1.1](fonts/krub/OFL.txt) |
| Kufam | `kufam` | latin, latin-ext, vietnamese, arabic | display | 0.41 MB | [OFL-1.1](fonts/kufam/OFL.txt) |
| Kurale | `kurale` | latin, latin-ext, devanagari, cyrillic | serif | 0.25 MB | [OFL-1.1](fonts/kurale/OFL.txt) |
| Lalezar | `lalezar` | latin, latin-ext, vietnamese, arabic | sans | 0.28 MB | [OFL-1.1](fonts/lalezar/OFL.txt) |
| Lateef | `lateef` | latin, arabic | calligraphy | 0.23 MB | [OFL-1.1](fonts/lateef/OFL.txt) |
| Lemonada | `lemonada` | latin, latin-ext, vietnamese, arabic | display | 0.18 MB | [OFL-1.1](fonts/lemonada/OFL.txt) |
| LINE Seed JP ExtraBold | `lineseedjpextrabold` | latin, latin-ext, japanese, cyrillic | display | 3.43 MB | [OFL-1.1](fonts/lineseedjpextrabold/OFL.txt) |
| Liu Jian Mao Cao | `liujianmaocao` | latin, han-simplified | calligraphy | 4.72 MB | [OFL-1.1](fonts/liujianmaocao/OFL.txt) |
| Lobster | `lobster` | latin, latin-ext, vietnamese, cyrillic | display | 0.39 MB | [OFL-1.1](fonts/lobster/OFL.txt) |
| Lobster Two | `lobstertwo` | latin | display | 0.24 MB | [OFL-1.1](fonts/lobstertwo/OFL.txt) |
| Long Cang | `longcang` | latin, han-simplified | calligraphy | 4.92 MB | [OFL-1.1](fonts/longcang/OFL.txt) |
| Lora | `lora` | latin, latin-ext, vietnamese, cyrillic | serif | 0.20 MB | [OFL-1.1](fonts/lora/OFL.txt) |
| LXGW WenKai TC | `lxgwwenkaitc` | latin, latin-ext, vietnamese, han-simplified, han-traditional, greek, cyrillic | handwriting | 12.50 MB | [OFL-1.1](fonts/lxgwwenkaitc/OFL.txt) |
| M PLUS 1p Black | `mplus1pblack` | latin, latin-ext, vietnamese, japanese, hebrew, greek, cyrillic | display | 1.69 MB | [OFL-1.1](fonts/mplus1pblack/OFL.txt) |
| Ma Shan Zheng | `mashanzheng` | latin, han-simplified | calligraphy | 5.59 MB | [OFL-1.1](fonts/mashanzheng/OFL.txt) |
| Mada | `mada` | latin, latin-ext, arabic | sans | 0.17 MB | [OFL-1.1](fonts/mada/OFL.txt) |
| Maitree | `maitree` | latin, latin-ext, vietnamese, thai | serif | 0.19 MB | [OFL-1.1](fonts/maitree/OFL.txt) |
| Mali | `mali` | latin, latin-ext, vietnamese, thai | handwriting | 0.11 MB | [OFL-1.1](fonts/mali/OFL.txt) |
| Mali Bold | `malibold` | latin, latin-ext, vietnamese, thai | handwriting | 0.11 MB | [OFL-1.1](fonts/malibold/OFL.txt) |
| Marhey | `marhey` | latin, latin-ext, arabic | display | 0.19 MB | [OFL-1.1](fonts/marhey/OFL.txt) |
| Markazi Text | `markazitext` | latin, latin-ext, vietnamese, arabic | serif | 0.28 MB | [OFL-1.1](fonts/markazitext/OFL.txt) |
| Mirza | `mirza` | latin, latin-ext, arabic | calligraphy | 0.17 MB | [OFL-1.1](fonts/mirza/OFL.txt) |
| Mitr | `mitr` | latin, latin-ext, vietnamese, thai | sans | 0.21 MB | [OFL-1.1](fonts/mitr/OFL.txt) |
| Mitr Bold | `mitrbold` | latin, latin-ext, vietnamese, thai | display | 0.21 MB | [OFL-1.1](fonts/mitrbold/OFL.txt) |
| Mochiy Pop One | `mochiypopone` | latin, japanese | display | 4.92 MB | [OFL-1.1](fonts/mochiypopone/OFL.txt) |
| Modak | `modak` | latin, latin-ext, devanagari | display | 0.62 MB | [OFL-1.1](fonts/modak/OFL.txt) |
| Monoton | `monoton` | latin, latin-ext | display | 0.05 MB | [OFL-1.1](fonts/monoton/OFL.txt) |
| Montserrat Alternates | `montserratalternates` | latin, latin-ext, vietnamese, cyrillic | sans | 0.21 MB | [OFL-1.1](fonts/montserratalternates/OFL.txt) |
| Nanum Brush Script | `nanumbrushscript` | latin, hangul | calligraphy | 3.40 MB | [OFL-1.1](fonts/nanumbrushscript/OFL.txt) |
| Nanum Pen Script | `nanumpenscript` | latin, hangul | handwriting | 3.05 MB | [OFL-1.1](fonts/nanumpenscript/OFL.txt) |
| New Tegomin | `newtegomin` | latin, japanese | handwriting | 7.11 MB | [OFL-1.1](fonts/newtegomin/OFL.txt) |
| Niramit | `niramit` | latin, latin-ext, vietnamese, thai | sans | 0.09 MB | [OFL-1.1](fonts/niramit/OFL.txt) |
| Noto Kufi Arabic | `notokufiarabic` | latin, latin-ext, arabic | display | 0.41 MB | [OFL-1.1](fonts/notokufiarabic/OFL.txt) |
| Noto Naskh Arabic | `notonaskharabic` | latin, latin-ext, arabic | calligraphy | 0.29 MB | [OFL-1.1](fonts/notonaskharabic/OFL.txt) |
| Noto Nastaliq Urdu | `notonastaliqurdu` | latin, latin-ext, arabic | calligraphy | 0.66 MB | [OFL-1.1](fonts/notonastaliqurdu/OFL.txt) |
| Noto Sans Thai | `notosansthai` | latin, latin-ext, thai | sans | 0.21 MB | [OFL-1.1](fonts/notosansthai/OFL.txt) |
| Noto Sans Thai Looped | `notosansthailooped` | latin, latin-ext, thai | sans | 0.21 MB | [OFL-1.1](fonts/notosansthailooped/OFL.txt) |
| Noto Serif Thai | `notoserifthai` | latin, latin-ext, thai | serif | 0.28 MB | [OFL-1.1](fonts/notoserifthai/OFL.txt) |
| Oi | `oi` | latin, latin-ext, vietnamese, arabic, greek, cyrillic | display | 0.53 MB | [OFL-1.1](fonts/oi/OFL.txt) |
| Orbit | `orbit` | latin, latin-ext, hangul | sans | 0.75 MB | [OFL-1.1](fonts/orbit/OFL.txt) |
| Orbitron | `orbitron` | latin | sans | 0.04 MB | [OFL-1.1](fonts/orbitron/OFL.txt) |
| Oswald | `oswald` | latin, latin-ext, vietnamese, cyrillic | sans | 0.16 MB | [OFL-1.1](fonts/oswald/OFL.txt) |
| Pacifico | `pacifico` | latin, latin-ext, vietnamese, cyrillic | handwriting | 0.31 MB | [OFL-1.1](fonts/pacifico/OFL.txt) |
| Parastoo | `parastoo` | latin, latin-ext, vietnamese, arabic | serif | 0.16 MB | [OFL-1.1](fonts/parastoo/OFL.txt) |
| Patrick Hand | `patrickhand` | latin, latin-ext, vietnamese | handwriting | 0.20 MB | [OFL-1.1](fonts/patrickhand/OFL.txt) |
| Pattaya | `pattaya` | latin, latin-ext, vietnamese, thai, cyrillic | sans | 0.40 MB | [OFL-1.1](fonts/pattaya/OFL.txt) |
| Paytone One | `paytoneone` | latin, latin-ext, vietnamese | sans | 0.11 MB | [OFL-1.1](fonts/paytoneone/OFL.txt) |
| Philosopher | `philosopher` | latin, latin-ext, vietnamese, cyrillic | sans | 0.11 MB | [OFL-1.1](fonts/philosopher/OFL.txt) |
| Playfair Display | `playfairdisplay` | latin, latin-ext, vietnamese, cyrillic | serif | 0.29 MB | [OFL-1.1](fonts/playfairdisplay/OFL.txt) |
| Playpen Sans Arabic | `playpensansarabic` | latin, latin-ext, arabic | handwriting | 0.72 MB | [OFL-1.1](fonts/playpensansarabic/OFL.txt) |
| Playpen Sans Thai | `playpensansthai` | latin, latin-ext, thai | handwriting | 0.72 MB | [OFL-1.1](fonts/playpensansthai/OFL.txt) |
| Playwrite VN | `playwritevn` | latin, latin-ext, vietnamese | handwriting | 0.32 MB | [OFL-1.1](fonts/playwritevn/OFL.txt) |
| Poor Story | `poorstory` | latin, hangul | display | 3.78 MB | [OFL-1.1](fonts/poorstory/OFL.txt) |
| Poppins | `poppins` | latin, latin-ext, devanagari | sans | 0.15 MB | [OFL-1.1](fonts/poppins/OFL.txt) |
| Potta One | `pottaone` | latin, latin-ext, vietnamese, japanese | display | 4.69 MB | [OFL-1.1](fonts/pottaone/OFL.txt) |
| Press Start 2P | `pressstart2p` | latin, latin-ext, greek, cyrillic | display | 0.11 MB | [OFL-1.1](fonts/pressstart2p/OFL.txt) |
| Pridi | `pridi` | latin, latin-ext, vietnamese, thai | serif | 0.21 MB | [OFL-1.1](fonts/pridi/OFL.txt) |
| Prompt | `prompt` | latin, latin-ext, vietnamese, thai | sans | 0.16 MB | [OFL-1.1](fonts/prompt/OFL.txt) |
| Prompt Black | `promptblack` | latin, latin-ext, vietnamese, thai | display | 0.17 MB | [OFL-1.1](fonts/promptblack/OFL.txt) |
| Qahiri | `qahiri` | latin, arabic | calligraphy | 0.04 MB | [OFL-1.1](fonts/qahiri/OFL.txt) |
| Rajdhani | `rajdhani` | latin, latin-ext, devanagari | sans | 0.36 MB | [OFL-1.1](fonts/rajdhani/OFL.txt) |
| Rakkas | `rakkas` | latin, arabic | calligraphy | 0.14 MB | [OFL-1.1](fonts/rakkas/OFL.txt) |
| Rampart One | `rampartone` | latin, japanese, cyrillic | display | 3.55 MB | [OFL-1.1](fonts/rampartone/OFL.txt) |
| Reem Kufi | `reemkufi` | latin, latin-ext, vietnamese, arabic | sans | 0.12 MB | [OFL-1.1](fonts/reemkufi/OFL.txt) |
| Reggae One | `reggaeone` | latin, japanese, cyrillic | display | 2.05 MB | [OFL-1.1](fonts/reggaeone/OFL.txt) |
| Righteous | `righteous` | latin, latin-ext | display | 0.04 MB | [OFL-1.1](fonts/righteous/OFL.txt) |
| RocknRoll One | `rocknrollone` | latin, japanese, cyrillic | sans | 2.56 MB | [OFL-1.1](fonts/rocknrollone/OFL.txt) |
| Rozha One | `rozhaone` | latin, latin-ext, devanagari | serif | 0.31 MB | [OFL-1.1](fonts/rozhaone/OFL.txt) |
| Rubik Mono One | `rubikmonoone` | latin, latin-ext, hebrew, cyrillic | sans | 0.13 MB | [OFL-1.1](fonts/rubikmonoone/OFL.txt) |
| Ruwudu | `ruwudu` | latin, arabic | calligraphy | 0.12 MB | [OFL-1.1](fonts/ruwudu/OFL.txt) |
| Rye | `rye` | latin | display | 0.17 MB | [OFL-1.1](fonts/rye/OFL.txt) |
| Sacramento | `sacramento` | latin, latin-ext | handwriting | 0.08 MB | [OFL-1.1](fonts/sacramento/OFL.txt) |
| Sahitya | `sahitya` | latin, latin-ext, devanagari | serif | 0.25 MB | [OFL-1.1](fonts/sahitya/OFL.txt) |
| Sarabun | `sarabun` | latin, latin-ext, vietnamese, thai | sans | 0.09 MB | [OFL-1.1](fonts/sarabun/OFL.txt) |
| Sarpanch | `sarpanch` | latin, latin-ext, devanagari | sans | 0.28 MB | [OFL-1.1](fonts/sarpanch/OFL.txt) |
| Sawarabi Mincho | `sawarabimincho` | latin, latin-ext, japanese | serif | 3.49 MB | [OFL-1.1](fonts/sawarabimincho/OFL.txt) |
| Scheherazade New | `scheherazadenew` | latin, arabic | calligraphy | 0.32 MB | [OFL-1.1](fonts/scheherazadenew/OFL.txt) |
| Secular One | `secularone` | latin, latin-ext, hebrew | sans | 0.08 MB | [OFL-1.1](fonts/secularone/OFL.txt) |
| Sedgwick Ave | `sedgwickave` | latin, latin-ext, vietnamese | handwriting | 0.14 MB | [OFL-1.1](fonts/sedgwickave/OFL.txt) |
| Shadows Into Light | `shadowsintolight` | latin, latin-ext | handwriting | 0.05 MB | [OFL-1.1](fonts/shadowsintolight/OFL.txt) |
| Shippori Antique | `shipporiantique` | latin, japanese | display | 7.06 MB | [OFL-1.1](fonts/shipporiantique/OFL.txt) |
| Shippori Mincho ExtraBold | `shipporiminchoextrabold` | latin, japanese | serif | 8.17 MB | [OFL-1.1](fonts/shipporiminchoextrabold/OFL.txt) |
| Sigmar | `sigmar` | latin, latin-ext, vietnamese | display | 0.20 MB | [OFL-1.1](fonts/sigmar/OFL.txt) |
| Single Day | `singleday` | latin, hangul | display | 0.78 MB | [OFL-1.1](fonts/singleday/OFL.txt) |
| Sofia Sans | `sofiasans` | latin, latin-ext, greek, cyrillic | sans | 0.33 MB | [OFL-1.1](fonts/sofiasans/OFL.txt) |
| Song Myung | `songmyung` | latin, hangul | serif | 1.94 MB | [OFL-1.1](fonts/songmyung/OFL.txt) |
| Sriracha | `sriracha` | latin, latin-ext, vietnamese, thai | handwriting | 0.31 MB | [OFL-1.1](fonts/sriracha/OFL.txt) |
| Srisakdi | `srisakdi` | latin, latin-ext, vietnamese, thai | display | 0.10 MB | [OFL-1.1](fonts/srisakdi/OFL.txt) |
| Stick | `stick` | latin, japanese, cyrillic | sans | 2.11 MB | [OFL-1.1](fonts/stick/OFL.txt) |
| Suez One | `suezone` | latin, latin-ext, hebrew | serif | 0.07 MB | [OFL-1.1](fonts/suezone/OFL.txt) |
| Tajawal Black | `tajawalblack` | latin, arabic | display | 0.06 MB | [OFL-1.1](fonts/tajawalblack/OFL.txt) |
| Taviraj | `taviraj` | latin, latin-ext, vietnamese, thai | serif | 0.21 MB | [OFL-1.1](fonts/taviraj/OFL.txt) |
| Thasadith | `thasadith` | latin, latin-ext, vietnamese, thai | sans | 0.09 MB | [OFL-1.1](fonts/thasadith/OFL.txt) |
| Tillana | `tillana` | latin, latin-ext, devanagari | display | 0.31 MB | [OFL-1.1](fonts/tillana/OFL.txt) |
| Titan One | `titanone` | latin | display | 0.05 MB | [OFL-1.1](fonts/titanone/OFL.txt) |
| Train One | `trainone` | latin, japanese, cyrillic | display | 2.05 MB | [OFL-1.1](fonts/trainone/OFL.txt) |
| Trirong | `trirong` | latin, latin-ext, vietnamese, thai | serif | 0.19 MB | [OFL-1.1](fonts/trirong/OFL.txt) |
| Trirong Black | `trirongblack` | latin, latin-ext, vietnamese, thai | display | 0.20 MB | [OFL-1.1](fonts/trirongblack/OFL.txt) |
| Varela Round | `varelaround` | latin, latin-ext, vietnamese, hebrew | sans | 0.13 MB | [OFL-1.1](fonts/varelaround/OFL.txt) |
| Vazirmatn | `vazirmatn` | latin, latin-ext, arabic | sans | 0.23 MB | [OFL-1.1](fonts/vazirmatn/OFL.txt) |
| Vibes | `vibes` | latin, arabic | calligraphy | 0.07 MB | [OFL-1.1](fonts/vibes/OFL.txt) |
| VT323 | `vt323` | latin, latin-ext, vietnamese | mono | 0.15 MB | [OFL-1.1](fonts/vt323/OFL.txt) |
| WDXL Lubrifont JP N | `wdxllubrifontjpn` | latin, japanese, cyrillic | display | 9.87 MB | [OFL-1.1](fonts/wdxllubrifontjpn/OFL.txt) |
| Yatra One | `yatraone` | latin, latin-ext, devanagari | display | 0.26 MB | [OFL-1.1](fonts/yatraone/OFL.txt) |
| Yeon Sung | `yeonsung` | latin, hangul | display | 2.39 MB | [OFL-1.1](fonts/yeonsung/OFL.txt) |
| Yeseva One | `yesevaone` | latin, latin-ext, vietnamese, cyrillic | display | 0.10 MB | [OFL-1.1](fonts/yesevaone/OFL.txt) |
| Yomogi | `yomogi` | latin, latin-ext, vietnamese, japanese, cyrillic | handwriting | 3.86 MB | [OFL-1.1](fonts/yomogi/OFL.txt) |
| Yuji Boku | `yujiboku` | latin, japanese, cyrillic | calligraphy | 8.13 MB | [OFL-1.1](fonts/yujiboku/OFL.txt) |
| Yuji Mai | `yujimai` | latin, japanese, cyrillic | calligraphy | 8.10 MB | [OFL-1.1](fonts/yujimai/OFL.txt) |
| Yuji Syuku | `yujisyuku` | latin, japanese, cyrillic | calligraphy | 8.04 MB | [OFL-1.1](fonts/yujisyuku/OFL.txt) |
| Yusei Magic | `yuseimagic` | latin, japanese | sans | 2.99 MB | [OFL-1.1](fonts/yuseimagic/OFL.txt) |
| Zain Black | `zainblack` | latin, arabic | display | 0.18 MB | [OFL-1.1](fonts/zainblack/OFL.txt) |
| ZCOOL KuaiLe | `zcoolkuaile` | latin, han-simplified | sans | 1.44 MB | [OFL-1.1](fonts/zcoolkuaile/OFL.txt) |
| ZCOOL XiaoWei | `zcoolxiaowei` | latin, han-simplified | sans | 6.02 MB | [OFL-1.1](fonts/zcoolxiaowei/OFL.txt) |
| Zen Antique | `zenantique` | latin, japanese, greek, cyrillic | display | 5.25 MB | [OFL-1.1](fonts/zenantique/OFL.txt) |
| Zen Antique Soft | `zenantiquesoft` | latin, japanese, greek, cyrillic | display | 6.77 MB | [OFL-1.1](fonts/zenantiquesoft/OFL.txt) |
| Zen Kaku Gothic Antique Black | `zenkakugothicantiqueblack` | latin, japanese, cyrillic | display | 2.20 MB | [OFL-1.1](fonts/zenkakugothicantiqueblack/OFL.txt) |
| Zen Kaku Gothic New Black | `zenkakugothicnewblack` | latin, japanese, cyrillic | display | 2.19 MB | [OFL-1.1](fonts/zenkakugothicnewblack/OFL.txt) |
| Zen Kurenaido | `zenkurenaido` | latin, japanese, greek, cyrillic | sans | 4.10 MB | [OFL-1.1](fonts/zenkurenaido/OFL.txt) |
| Zen Maru Gothic | `zenmarugothic` | latin, japanese, greek, cyrillic | sans | 3.66 MB | [OFL-1.1](fonts/zenmarugothic/OFL.txt) |
| Zen Maru Gothic Black | `zenmarugothicblack` | latin, japanese, greek, cyrillic | display | 3.54 MB | [OFL-1.1](fonts/zenmarugothicblack/OFL.txt) |
| Zen Old Mincho Black | `zenoldminchoblack` | latin, japanese, greek, cyrillic | serif | 5.17 MB | [OFL-1.1](fonts/zenoldminchoblack/OFL.txt) |
| Zhi Mang Xing | `zhimangxing` | latin, han-simplified | calligraphy | 3.88 MB | [OFL-1.1](fonts/zhimangxing/OFL.txt) |
