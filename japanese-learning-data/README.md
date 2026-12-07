# Dữ liệu ngoài cho app Học tiếng Nhật (Learn Japanese)

Các tệp ở đây là bản đã rút gọn bằng `Tools/prepare_sources.py` trong repo japaneselearningIOS (nhánh v5.0-swiftui). Chép chúng vào `Tools/data/` rồi chạy `python3 Tools/build_content.py --audio` để tạo `content.sqlite`, `course.json` và file âm thanh. Công cụ tách từ `Tools/data/jp_tokenize` được dựng từ `Tools/jp_tokenize.swift` (macOS). Dữ liệu được tải ngày 2026-12-07.

## jmdict.jsonl.gz
- 31.715 mục từ thông dụng, mỗi dòng một mục: số thứ tự JMdict, cách viết kanji và kana (kèm mức thông dụng), các nghĩa tiếng Anh với từ loại và ghi chú, cách chia động từ (lớp từ), và furigana của từng cách viết.
- Nguồn: JMdict của EDRDG, tệp JMdict_e.gz (https://www.edrdg.org/jmdict/j_jmdict.html); furigana từ JmdictFurigana của Doublevil (https://github.com/Doublevil/JmdictFurigana).
- Giấy phép: CC BY-SA 4.0 (cả hai). Phải ghi công EDRDG và JmdictFurigana trong app.

## kanji.jsonl.gz
- 3.125 chữ kanji: số nét, cấp lớp, mức JLPT cũ, tần suất, âm On, âm Kun, nghĩa tiếng Anh, âm Hán Việt.
- Nguồn: KANJIDIC2 của EDRDG, tệp kanjidic2.xml.gz (https://www.edrdg.org/wiki/index.php/KANJIDIC_Project); âm Hán Việt từ danh sách Hán Việt của Phong Phan và Unicode Unihan (trường `kVietnamese`).
- Giấy phép: CC BY-SA 4.0 (KANJIDIC2), MIT và Unicode License v3 (Hán Việt).

## strokes.json.gz
- Đường nét (SVG path) theo thứ tự viết của 638 chữ: toàn bộ hiragana, katakana và kanji N5–N4 cùng các chữ trong từ vựng N5–N4.
- Nguồn: KanjiVG của Ulrich Apel (https://kanjivg.tagaini.net).
- Giấy phép: CC BY-SA 3.0. Phải ghi công KanjiVG trong app.

## jlpt.tsv
- 1.386 từ vựng N5 và N4. Cột: kanji (có thể trống), kana, nghĩa tiếng Anh, cấp (5 hoặc 4).
- Nguồn: danh sách JLPT của Jonathan Waller (https://www.tanos.co.uk/jlpt/), bản lưu trong https://github.com/jamsinclair/open-anki-jlpt-decks (MIT).
- Giấy phép: CC BY. Ghi công trong app.

## hanviet.tsv
- 9.946 chữ Hán, mỗi dòng: chữ, các âm Hán Việt cách nhau bằng dấu cách.
- Nguồn: danh sách từ Hán Việt hanviet-pinyin-wordlist của Phong Phan, https://github.com/ph0ngp/hanviet-pinyin-wordlist (giấy phép MIT, xem LICENSE-hanviet-pinyin-wordlist), bổ sung từ Unicode Unihan.

## tatoeba.tsv.gz
- 232.844 câu tiếng Nhật kèm bản dịch tiếng Anh, và tiếng Việt khi có. Cột: id câu, câu Nhật, câu Anh, câu Việt (có thể trống). Khi build, app chỉ lấy các câu ngắn có từ N5–N4.
- Nguồn: bản xuất hàng tuần https://downloads.tatoeba.org/exports/.
- Giấy phép: CC BY 2.0 FR. Phải ghi công Tatoeba (tatoeba.org) trong app.
