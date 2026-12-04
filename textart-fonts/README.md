# Text Art downloadable fonts

Font catalogue for the iOS app "Text Art - Name Art". The app fetches `manifest.json`, lists the fonts that match the user's language, downloads a font on demand, checks its SHA-256 and registers it with CoreText.

- Manifest URL: https://duylehong.github.io/onet-game/textart-fonts/manifest.json
- File paths in the manifest are relative to the manifest URL.
- Every font here is licensed under the SIL Open Font License 1.1, which allows bundling and redistribution with software. Each font folder holds the unmodified font file from https://github.com/google/fonts (only the file name was changed) and its own `OFL.txt` with the copyright notice.
- Fonts must not be sold on their own. Keep `OFL.txt` next to each font.

## Manifest fields

`id` stable slug, `family` display name, `postscriptName` name to pass to `UIFont(name:size:)`, `file` relative path, `bytes`, `sha256`, `scripts` writing systems fully covered (checked against the font's character map), `languages` matching app language codes, `category`, `license` (SPDX id), `licenseFile`, `copyright`, `fontVersion`, `source`, `preview` sample text.

Adding a font: add a folder under `fonts/`, add its entry to `manifest.json`, and bump `updated`. Never change the bytes of a published file without changing its `sha256`.

## Fonts (142)

| Family | id | Scripts | Category | Size | License |
|---|---|---|---|---|---|
| Abril Fatface | `abrilfatface` | latin, latin-ext | display | 0.07 MB | [OFL-1.1](fonts/abrilfatface/OFL.txt) |
| Advent Pro | `adventpro` | latin, latin-ext, greek, cyrillic | sans | 0.25 MB | [OFL-1.1](fonts/adventpro/OFL.txt) |
| Alegreya | `alegreya` | latin, latin-ext, vietnamese, greek, cyrillic | serif | 0.43 MB | [OFL-1.1](fonts/alegreya/OFL.txt) |
| Alfa Slab One | `alfaslabone` | latin, latin-ext, vietnamese | display | 0.10 MB | [OFL-1.1](fonts/alfaslabone/OFL.txt) |
| Amatic SC | `amaticsc` | latin, latin-ext, vietnamese, hebrew, cyrillic | handwriting | 0.15 MB | [OFL-1.1](fonts/amaticsc/OFL.txt) |
| Amiri | `amiri` | latin, latin-ext, arabic | serif | 0.43 MB | [OFL-1.1](fonts/amiri/OFL.txt) |
| Amita | `amita` | latin, latin-ext, devanagari | handwriting | 0.22 MB | [OFL-1.1](fonts/amita/OFL.txt) |
| Anton | `anton` | latin, latin-ext, vietnamese | display | 0.17 MB | [OFL-1.1](fonts/anton/OFL.txt) |
| Archivo Black | `archivoblack` | latin, latin-ext | sans | 0.09 MB | [OFL-1.1](fonts/archivoblack/OFL.txt) |
| Aref Ruqaa | `arefruqaa` | latin, arabic | calligraphy | 0.11 MB | [OFL-1.1](fonts/arefruqaa/OFL.txt) |
| Bagel Fat One | `bagelfatone` | latin, hangul | display | 1.59 MB | [OFL-1.1](fonts/bagelfatone/OFL.txt) |
| Bahianita | `bahianita` | latin, latin-ext, vietnamese | display | 0.14 MB | [OFL-1.1](fonts/bahianita/OFL.txt) |
| Baloo 2 | `baloo2` | latin, latin-ext, vietnamese, devanagari | display | 0.68 MB | [OFL-1.1](fonts/baloo2/OFL.txt) |
| Bangers | `bangers` | latin, latin-ext, vietnamese | display | 0.09 MB | [OFL-1.1](fonts/bangers/OFL.txt) |
| Bebas Neue | `bebasneue` | latin, latin-ext | display | 0.06 MB | [OFL-1.1](fonts/bebasneue/OFL.txt) |
| Bellefair | `bellefair` | latin, latin-ext, hebrew | serif | 0.07 MB | [OFL-1.1](fonts/bellefair/OFL.txt) |
| Be Vietnam Pro | `bevietnampro` | latin, latin-ext, vietnamese | sans | 0.13 MB | [OFL-1.1](fonts/bevietnampro/OFL.txt) |
| Black Han Sans | `blackhansans` | latin, hangul | sans | 1.00 MB | [OFL-1.1](fonts/blackhansans/OFL.txt) |
| Bungee | `bungee` | latin, latin-ext, vietnamese | display | 0.12 MB | [OFL-1.1](fonts/bungee/OFL.txt) |
| Bungee Inline | `bungeeinline` | latin, latin-ext, vietnamese | display | 0.15 MB | [OFL-1.1](fonts/bungeeinline/OFL.txt) |
| Bungee Shade | `bungeeshade` | latin, latin-ext, vietnamese | display | 0.30 MB | [OFL-1.1](fonts/bungeeshade/OFL.txt) |
| Bungee Spice | `bungeespice` | latin, latin-ext, vietnamese | display | 1.50 MB | [OFL-1.1](fonts/bungeespice/OFL.txt) |
| Cairo | `cairo` | latin, latin-ext, arabic | display | 0.60 MB | [OFL-1.1](fonts/cairo/OFL.txt) |
| Cardo | `cardo` | latin, latin-ext, hebrew, greek | serif | 0.40 MB | [OFL-1.1](fonts/cardo/OFL.txt) |
| Caudex | `caudex` | latin, latin-ext, greek | serif | 0.47 MB | [OFL-1.1](fonts/caudex/OFL.txt) |
| Caveat | `caveat` | latin, latin-ext, cyrillic | handwriting | 0.40 MB | [OFL-1.1](fonts/caveat/OFL.txt) |
| Chakra Petch | `chakrapetch` | latin, latin-ext, vietnamese, thai | sans | 0.08 MB | [OFL-1.1](fonts/chakrapetch/OFL.txt) |
| Changa | `changa` | latin, latin-ext, arabic | sans | 0.13 MB | [OFL-1.1](fonts/changa/OFL.txt) |
| Charm | `charm` | latin, latin-ext, vietnamese, thai | calligraphy | 0.14 MB | [OFL-1.1](fonts/charm/OFL.txt) |
| Charmonman | `charmonman` | latin, latin-ext, vietnamese, thai | calligraphy | 0.12 MB | [OFL-1.1](fonts/charmonman/OFL.txt) |
| Chocolate Classical Sans | `chocolateclassicalsans` | latin, latin-ext, vietnamese, han-traditional, greek, cyrillic | sans | 12.18 MB | [OFL-1.1](fonts/chocolateclassicalsans/OFL.txt) |
| Chonburi | `chonburi` | latin, latin-ext, vietnamese, thai | display | 0.17 MB | [OFL-1.1](fonts/chonburi/OFL.txt) |
| Cinzel | `cinzel` | latin, latin-ext | serif | 0.13 MB | [OFL-1.1](fonts/cinzel/OFL.txt) |
| Cinzel Decorative | `cinzeldecorative` | latin, latin-ext | display | 0.06 MB | [OFL-1.1](fonts/cinzeldecorative/OFL.txt) |
| Comfortaa | `comfortaa` | latin, latin-ext, vietnamese, greek, cyrillic | display | 0.20 MB | [OFL-1.1](fonts/comfortaa/OFL.txt) |
| Courgette | `courgette` | latin, latin-ext | handwriting | 0.12 MB | [OFL-1.1](fonts/courgette/OFL.txt) |
| Creepster | `creepster` | latin | display | 0.06 MB | [OFL-1.1](fonts/creepster/OFL.txt) |
| Cute Font | `cutefont` | latin, hangul | display | 1.03 MB | [OFL-1.1](fonts/cutefont/OFL.txt) |
| Dancing Script | `dancingscript` | latin, latin-ext, vietnamese | handwriting | 0.13 MB | [OFL-1.1](fonts/dancingscript/OFL.txt) |
| Dela Gothic One | `delagothicone` | latin, latin-ext, vietnamese, japanese, greek, cyrillic | display | 2.51 MB | [OFL-1.1](fonts/delagothicone/OFL.txt) |
| Diphylleia | `diphylleia` | latin, hangul | serif | 1.95 MB | [OFL-1.1](fonts/diphylleia/OFL.txt) |
| DM Serif Display | `dmserifdisplay` | latin, latin-ext | serif | 0.08 MB | [OFL-1.1](fonts/dmserifdisplay/OFL.txt) |
| Do Hyeon | `dohyeon` | latin, hangul | sans | 0.88 MB | [OFL-1.1](fonts/dohyeon/OFL.txt) |
| Dokdo | `dokdo` | latin, hangul | display | 2.15 MB | [OFL-1.1](fonts/dokdo/OFL.txt) |
| Dongle | `dongle` | latin, latin-ext, vietnamese, hangul | sans | 4.46 MB | [OFL-1.1](fonts/dongle/OFL.txt) |
| DotGothic16 | `dotgothic16` | latin, japanese, cyrillic | sans | 2.07 MB | [OFL-1.1](fonts/dotgothic16/OFL.txt) |
| El Messiri | `elmessiri` | latin, latin-ext, arabic, cyrillic | sans | 0.14 MB | [OFL-1.1](fonts/elmessiri/OFL.txt) |
| Fahkwang | `fahkwang` | latin, latin-ext, vietnamese, thai | sans | 0.09 MB | [OFL-1.1](fonts/fahkwang/OFL.txt) |
| Fascinate Inline | `fascinateinline` | latin, latin-ext | display | 0.06 MB | [OFL-1.1](fonts/fascinateinline/OFL.txt) |
| Frank Ruhl Libre | `frankruhllibre` | latin, latin-ext, hebrew | serif | 0.18 MB | [OFL-1.1](fonts/frankruhllibre/OFL.txt) |
| Gaegu | `gaegu` | latin, hangul | handwriting | 3.17 MB | [OFL-1.1](fonts/gaegu/OFL.txt) |
| GFS Didot | `gfsdidot` | latin, latin-ext, vietnamese, greek | serif | 0.19 MB | [OFL-1.1](fonts/gfsdidot/OFL.txt) |
| Gotu | `gotu` | latin, latin-ext, vietnamese, devanagari | sans | 0.70 MB | [OFL-1.1](fonts/gotu/OFL.txt) |
| Great Vibes | `greatvibes` | latin, latin-ext, vietnamese, cyrillic | calligraphy | 0.46 MB | [OFL-1.1](fonts/greatvibes/OFL.txt) |
| Gugi | `gugi` | latin, hangul | display | 0.99 MB | [OFL-1.1](fonts/gugi/OFL.txt) |
| Hachi Maru Pop | `hachimarupop` | latin, japanese, cyrillic | handwriting | 4.39 MB | [OFL-1.1](fonts/hachimarupop/OFL.txt) |
| Heebo | `heebo` | latin, latin-ext, hebrew | sans | 0.12 MB | [OFL-1.1](fonts/heebo/OFL.txt) |
| Hind | `hind` | latin, latin-ext, devanagari | sans | 0.30 MB | [OFL-1.1](fonts/hind/OFL.txt) |
| Iansui | `iansui` | latin, han-traditional, cyrillic | handwriting | 9.42 MB | [OFL-1.1](fonts/iansui/OFL.txt) |
| Indie Flower | `indieflower` | latin, latin-ext, vietnamese | handwriting | 0.11 MB | [OFL-1.1](fonts/indieflower/OFL.txt) |
| Itim | `itim` | latin, latin-ext, vietnamese, thai | handwriting | 0.37 MB | [OFL-1.1](fonts/itim/OFL.txt) |
| Jua | `jua` | latin, hangul | sans | 2.12 MB | [OFL-1.1](fonts/jua/OFL.txt) |
| Kalam | `kalam` | latin, latin-ext, devanagari | handwriting | 0.43 MB | [OFL-1.1](fonts/kalam/OFL.txt) |
| Kanit | `kanit` | latin, latin-ext, vietnamese, thai | sans | 0.17 MB | [OFL-1.1](fonts/kanit/OFL.txt) |
| Karantina | `karantina` | latin, hebrew | display | 0.05 MB | [OFL-1.1](fonts/karantina/OFL.txt) |
| Kaushan Script | `kaushanscript` | latin, latin-ext | handwriting | 0.21 MB | [OFL-1.1](fonts/kaushanscript/OFL.txt) |
| Khand | `khand` | latin, latin-ext, devanagari | sans | 0.32 MB | [OFL-1.1](fonts/khand/OFL.txt) |
| Kodchasan | `kodchasan` | latin, latin-ext, vietnamese, thai | sans | 0.10 MB | [OFL-1.1](fonts/kodchasan/OFL.txt) |
| Kurale | `kurale` | latin, latin-ext, devanagari, cyrillic | serif | 0.27 MB | [OFL-1.1](fonts/kurale/OFL.txt) |
| Lalezar | `lalezar` | latin, latin-ext, vietnamese, arabic | sans | 0.29 MB | [OFL-1.1](fonts/lalezar/OFL.txt) |
| Lemonada | `lemonada` | latin, latin-ext, vietnamese, arabic | display | 0.19 MB | [OFL-1.1](fonts/lemonada/OFL.txt) |
| Liu Jian Mao Cao | `liujianmaocao` | latin, han-simplified | calligraphy | 4.95 MB | [OFL-1.1](fonts/liujianmaocao/OFL.txt) |
| Lobster | `lobster` | latin, latin-ext, vietnamese, cyrillic | display | 0.41 MB | [OFL-1.1](fonts/lobster/OFL.txt) |
| Lobster Two | `lobstertwo` | latin | display | 0.25 MB | [OFL-1.1](fonts/lobstertwo/OFL.txt) |
| Long Cang | `longcang` | latin, han-simplified | calligraphy | 5.16 MB | [OFL-1.1](fonts/longcang/OFL.txt) |
| Lora | `lora` | latin, latin-ext, vietnamese, cyrillic | serif | 0.21 MB | [OFL-1.1](fonts/lora/OFL.txt) |
| LXGW WenKai TC | `lxgwwenkaitc` | latin, latin-ext, vietnamese, han-simplified, han-traditional, greek, cyrillic | handwriting | 13.11 MB | [OFL-1.1](fonts/lxgwwenkaitc/OFL.txt) |
| Mali | `mali` | latin, latin-ext, vietnamese, thai | handwriting | 0.11 MB | [OFL-1.1](fonts/mali/OFL.txt) |
| Ma Shan Zheng | `mashanzheng` | latin, han-simplified | calligraphy | 5.86 MB | [OFL-1.1](fonts/mashanzheng/OFL.txt) |
| Mitr | `mitr` | latin, latin-ext, vietnamese, thai | sans | 0.22 MB | [OFL-1.1](fonts/mitr/OFL.txt) |
| Modak | `modak` | latin, latin-ext, devanagari | display | 0.65 MB | [OFL-1.1](fonts/modak/OFL.txt) |
| Monoton | `monoton` | latin, latin-ext | display | 0.05 MB | [OFL-1.1](fonts/monoton/OFL.txt) |
| Montserrat Alternates | `montserratalternates` | latin, latin-ext, vietnamese, cyrillic | sans | 0.22 MB | [OFL-1.1](fonts/montserratalternates/OFL.txt) |
| Nanum Brush Script | `nanumbrushscript` | latin, hangul | calligraphy | 3.56 MB | [OFL-1.1](fonts/nanumbrushscript/OFL.txt) |
| Nanum Pen Script | `nanumpenscript` | latin, hangul | handwriting | 3.20 MB | [OFL-1.1](fonts/nanumpenscript/OFL.txt) |
| Orbit | `orbit` | latin, latin-ext, hangul | sans | 0.78 MB | [OFL-1.1](fonts/orbit/OFL.txt) |
| Orbitron | `orbitron` | latin | sans | 0.04 MB | [OFL-1.1](fonts/orbitron/OFL.txt) |
| Oswald | `oswald` | latin, latin-ext, vietnamese, cyrillic | sans | 0.17 MB | [OFL-1.1](fonts/oswald/OFL.txt) |
| Pacifico | `pacifico` | latin, latin-ext, vietnamese, cyrillic | handwriting | 0.33 MB | [OFL-1.1](fonts/pacifico/OFL.txt) |
| Patrick Hand | `patrickhand` | latin, latin-ext, vietnamese | handwriting | 0.21 MB | [OFL-1.1](fonts/patrickhand/OFL.txt) |
| Pattaya | `pattaya` | latin, latin-ext, vietnamese, thai, cyrillic | sans | 0.42 MB | [OFL-1.1](fonts/pattaya/OFL.txt) |
| Paytone One | `paytoneone` | latin, latin-ext, vietnamese | sans | 0.11 MB | [OFL-1.1](fonts/paytoneone/OFL.txt) |
| Philosopher | `philosopher` | latin, latin-ext, vietnamese, cyrillic | sans | 0.11 MB | [OFL-1.1](fonts/philosopher/OFL.txt) |
| Playfair Display | `playfairdisplay` | latin, latin-ext, vietnamese, cyrillic | serif | 0.30 MB | [OFL-1.1](fonts/playfairdisplay/OFL.txt) |
| Playwrite VN | `playwritevn` | latin, latin-ext, vietnamese | handwriting | 0.34 MB | [OFL-1.1](fonts/playwritevn/OFL.txt) |
| Poor Story | `poorstory` | latin, hangul | display | 3.97 MB | [OFL-1.1](fonts/poorstory/OFL.txt) |
| Poppins | `poppins` | latin, latin-ext, devanagari | sans | 0.16 MB | [OFL-1.1](fonts/poppins/OFL.txt) |
| Potta One | `pottaone` | latin, latin-ext, vietnamese, japanese | display | 4.92 MB | [OFL-1.1](fonts/pottaone/OFL.txt) |
| Press Start 2P | `pressstart2p` | latin, latin-ext, greek, cyrillic | display | 0.12 MB | [OFL-1.1](fonts/pressstart2p/OFL.txt) |
| Prompt | `prompt` | latin, latin-ext, vietnamese, thai | sans | 0.17 MB | [OFL-1.1](fonts/prompt/OFL.txt) |
| Rajdhani | `rajdhani` | latin, latin-ext, devanagari | sans | 0.38 MB | [OFL-1.1](fonts/rajdhani/OFL.txt) |
| Rakkas | `rakkas` | latin, arabic | calligraphy | 0.15 MB | [OFL-1.1](fonts/rakkas/OFL.txt) |
| Rampart One | `rampartone` | latin, japanese, cyrillic | display | 3.72 MB | [OFL-1.1](fonts/rampartone/OFL.txt) |
| Reem Kufi | `reemkufi` | latin, latin-ext, vietnamese, arabic | sans | 0.13 MB | [OFL-1.1](fonts/reemkufi/OFL.txt) |
| Reggae One | `reggaeone` | latin, japanese, cyrillic | display | 2.15 MB | [OFL-1.1](fonts/reggaeone/OFL.txt) |
| Righteous | `righteous` | latin, latin-ext | display | 0.04 MB | [OFL-1.1](fonts/righteous/OFL.txt) |
| RocknRoll One | `rocknrollone` | latin, japanese, cyrillic | sans | 2.68 MB | [OFL-1.1](fonts/rocknrollone/OFL.txt) |
| Rozha One | `rozhaone` | latin, latin-ext, devanagari | serif | 0.32 MB | [OFL-1.1](fonts/rozhaone/OFL.txt) |
| Rubik Mono One | `rubikmonoone` | latin, latin-ext, hebrew, cyrillic | sans | 0.14 MB | [OFL-1.1](fonts/rubikmonoone/OFL.txt) |
| Rye | `rye` | latin | display | 0.18 MB | [OFL-1.1](fonts/rye/OFL.txt) |
| Sacramento | `sacramento` | latin, latin-ext | handwriting | 0.08 MB | [OFL-1.1](fonts/sacramento/OFL.txt) |
| Sahitya | `sahitya` | latin, latin-ext, devanagari | serif | 0.26 MB | [OFL-1.1](fonts/sahitya/OFL.txt) |
| Sarabun | `sarabun` | latin, latin-ext, vietnamese, thai | sans | 0.09 MB | [OFL-1.1](fonts/sarabun/OFL.txt) |
| Sarpanch | `sarpanch` | latin, latin-ext, devanagari | sans | 0.29 MB | [OFL-1.1](fonts/sarpanch/OFL.txt) |
| Secular One | `secularone` | latin, latin-ext, hebrew | sans | 0.08 MB | [OFL-1.1](fonts/secularone/OFL.txt) |
| Sedgwick Ave | `sedgwickave` | latin, latin-ext, vietnamese | handwriting | 0.15 MB | [OFL-1.1](fonts/sedgwickave/OFL.txt) |
| Shadows Into Light | `shadowsintolight` | latin, latin-ext | handwriting | 0.05 MB | [OFL-1.1](fonts/shadowsintolight/OFL.txt) |
| Sigmar | `sigmar` | latin, latin-ext, vietnamese | display | 0.21 MB | [OFL-1.1](fonts/sigmar/OFL.txt) |
| Single Day | `singleday` | latin, hangul | display | 0.82 MB | [OFL-1.1](fonts/singleday/OFL.txt) |
| Sofia Sans | `sofiasans` | latin, latin-ext, greek, cyrillic | sans | 0.35 MB | [OFL-1.1](fonts/sofiasans/OFL.txt) |
| Song Myung | `songmyung` | latin, hangul | serif | 2.04 MB | [OFL-1.1](fonts/songmyung/OFL.txt) |
| Sriracha | `sriracha` | latin, latin-ext, vietnamese, thai | handwriting | 0.32 MB | [OFL-1.1](fonts/sriracha/OFL.txt) |
| Srisakdi | `srisakdi` | latin, latin-ext, vietnamese, thai | display | 0.10 MB | [OFL-1.1](fonts/srisakdi/OFL.txt) |
| Stick | `stick` | latin, japanese, cyrillic | sans | 2.22 MB | [OFL-1.1](fonts/stick/OFL.txt) |
| Suez One | `suezone` | latin, latin-ext, hebrew | serif | 0.07 MB | [OFL-1.1](fonts/suezone/OFL.txt) |
| Thasadith | `thasadith` | latin, latin-ext, vietnamese, thai | sans | 0.10 MB | [OFL-1.1](fonts/thasadith/OFL.txt) |
| Tillana | `tillana` | latin, latin-ext, devanagari | display | 0.33 MB | [OFL-1.1](fonts/tillana/OFL.txt) |
| Titan One | `titanone` | latin | display | 0.06 MB | [OFL-1.1](fonts/titanone/OFL.txt) |
| Train One | `trainone` | latin, japanese, cyrillic | display | 2.15 MB | [OFL-1.1](fonts/trainone/OFL.txt) |
| Varela Round | `varelaround` | latin, latin-ext, vietnamese, hebrew | sans | 0.13 MB | [OFL-1.1](fonts/varelaround/OFL.txt) |
| VT323 | `vt323` | latin, latin-ext, vietnamese | mono | 0.15 MB | [OFL-1.1](fonts/vt323/OFL.txt) |
| Yatra One | `yatraone` | latin, latin-ext, devanagari | display | 0.28 MB | [OFL-1.1](fonts/yatraone/OFL.txt) |
| Yeon Sung | `yeonsung` | latin, hangul | display | 2.51 MB | [OFL-1.1](fonts/yeonsung/OFL.txt) |
| Yeseva One | `yesevaone` | latin, latin-ext, vietnamese, cyrillic | display | 0.11 MB | [OFL-1.1](fonts/yesevaone/OFL.txt) |
| Yomogi | `yomogi` | latin, latin-ext, vietnamese, japanese, cyrillic | handwriting | 4.05 MB | [OFL-1.1](fonts/yomogi/OFL.txt) |
| Yuji Syuku | `yujisyuku` | latin, japanese, cyrillic | calligraphy | 8.43 MB | [OFL-1.1](fonts/yujisyuku/OFL.txt) |
| Yusei Magic | `yuseimagic` | latin, japanese | sans | 3.13 MB | [OFL-1.1](fonts/yuseimagic/OFL.txt) |
| ZCOOL KuaiLe | `zcoolkuaile` | latin, han-simplified | sans | 1.51 MB | [OFL-1.1](fonts/zcoolkuaile/OFL.txt) |
| ZCOOL XiaoWei | `zcoolxiaowei` | latin, han-simplified | sans | 6.31 MB | [OFL-1.1](fonts/zcoolxiaowei/OFL.txt) |
| Zen Kurenaido | `zenkurenaido` | latin, japanese, greek, cyrillic | sans | 4.30 MB | [OFL-1.1](fonts/zenkurenaido/OFL.txt) |
| Zen Maru Gothic | `zenmarugothic` | latin, japanese, greek, cyrillic | sans | 3.83 MB | [OFL-1.1](fonts/zenmarugothic/OFL.txt) |
| Zhi Mang Xing | `zhimangxing` | latin, han-simplified | calligraphy | 4.06 MB | [OFL-1.1](fonts/zhimangxing/OFL.txt) |
