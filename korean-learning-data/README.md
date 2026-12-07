# Dữ liệu ngoài cho app Học tiếng Hàn (Learn Korean)

Các tệp ở đây là bản đã rút gọn bằng `Tools/prepare_sources.py` trong repo korealearning (nhánh v5.0-swiftui). Chép chúng vào `Tools/data/` rồi chạy `python3 Tools/build_content.py --audio` để tạo `content.sqlite`, `course.json` và file âm thanh. Dữ liệu được tải ngày 2026-12-07.

## krdict.jsonl.gz
- 51.249 mục từ (từ 74.936 nghĩa), mỗi dòng một mục (từ, từ loại, chữ Hán gốc): phát âm, cấp độ (1 = 초급, 2 = 중급, 3 = 고급, 0 = không ghi), gốc từ (고유어/한자어/외래어), các nghĩa với giải thích tiếng Hàn, từ tương đương và giải thích tiếng Việt và tiếng Anh, tối đa 4 câu ví dụ tiếng Hàn, cách chia (활용) và từ liên quan.
- Nguồn: 한국어기초사전 (Korean Basic Dictionary) của 국립국어원 (Viện Quốc ngữ Hàn Quốc), https://krdict.korean.go.kr, qua bản trên Hugging Face `hac541309/basic_korean_dict` (dựng từ xls_20230601). Trang tải XML gốc của krdict cần đăng nhập nên dùng bản này.
- Giấy phép: CC BY-SA 2.0 KR. Phải ghi công 국립국어원 trong app.

## hanviet.tsv
- 13.140 chữ Hán, mỗi dòng: chữ, các âm Hán Việt cách nhau bằng dấu cách (khi build, app chọn âm khớp nghĩa tiếng Việt trong từ điển hoặc khớp âm Hàn).
- Nguồn: danh sách từ Hán Việt hanviet-pinyin-wordlist của Phong Phan, https://github.com/ph0ngp/hanviet-pinyin-wordlist (giấy phép MIT, xem LICENSE-hanviet-pinyin-wordlist), bổ sung chữ còn thiếu từ trường `kVietnamese` của Unicode Unihan.
- Giấy phép: MIT (danh sách Hán Việt) và Unicode License v3 (Unihan). Ghi công cả hai trong app.

## hangul_readings.tsv
- 8.525 chữ Hán với âm Hàn (trường `kHangul` của Unihan), dùng để chọn âm Hán Việt hợp với âm Hàn.
- Nguồn và giấy phép: Unicode Unihan Database, Unicode License v3.

## tatoeba.tsv.gz
- 10.707 câu tiếng Hàn kèm bản dịch tiếng Anh, và tiếng Việt khi có (37 câu). Cột: id câu tiếng Hàn, câu Hàn, câu Anh, câu Việt (có thể trống).
- Nguồn: bản xuất hàng tuần https://downloads.tatoeba.org/exports/.
- Giấy phép: CC BY 2.0 FR. Phải ghi công Tatoeba (tatoeba.org) trong app.
