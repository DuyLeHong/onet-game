# Dữ liệu ngoài cho app Học tiếng Pháp (Learn French)

Các tệp ở đây là bản đã rút gọn bằng `Tools/prepare_sources.py` trong repo frenchlearningIOS (nhánh v5.0-swiftui). Chép chúng vào `Tools/data/` rồi chạy `python3 Tools/build_content.py --audio` để tạo `content.sqlite`, `course.json` và file âm thanh. Dữ liệu được tải ngày 2026-12-07.

## lexique.tsv
- 142.686 dạng từ tiếng Pháp với phiên âm, từ gốc, từ loại, giống, số và tần suất (phim và sách).
- Nguồn: Lexique 3.83, http://www.lexique.org (New, Pallier và cộng sự).
- Giấy phép: CC BY-SA 4.0. Phải ghi công Lexique trong app.
- Chỉ giữ các cột: ortho, phon, lemme, cgram, genre, nombre, freqlemfilms2, freqlemlivres, freqfilms2, freqlivres, infover.

## wiktionary.jsonl.gz
- 39.637 dòng, mỗi dòng là một cặp (từ, từ loại): IPA, giống, nghĩa tiếng Anh, câu ví dụ và bảng chia động từ (35 ô + trợ động từ).
- Nguồn: bản trích xuất các mục tiếng Pháp từ Wiktionary tiếng Anh của kaikki.org (wiktextract), https://kaikki.org/dictionary/French/.
- Giấy phép: CC BY-SA 4.0 (và GFDL) như Wiktionary. Phải ghi công Wiktionary trong app.

## tatoeba.tsv.gz
- 366.670 câu tiếng Pháp ngắn kèm bản dịch tiếng Anh, và tiếng Việt khi có. Cột: id câu tiếng Pháp, câu Pháp, câu Anh, câu Việt (có thể trống).
- Nguồn: bản xuất hàng tuần https://downloads.tatoeba.org/exports/.
- Giấy phép: CC BY 2.0 FR. Phải ghi công Tatoeba (tatoeba.org) trong app.
