# Dữ liệu ngoài cho app Học tiếng Nga

## openrussian/
- Nguồn: https://github.com/Badestrand/russian-dictionary (dữ liệu của OpenRussian.org), tải ngày 2026-12-06.
- Giấy phép: CC BY-SA 4.0. Phải ghi công OpenRussian.org trong app và giữ cùng giấy phép cho dữ liệu phái sinh.
- Tệp TSV (phân cách bằng tab), dấu trọng âm đánh bằng ký tự ' sau nguyên âm:
  - nouns.csv: 26.982 danh từ, có giống, động vật tính, 12 dạng biến cách.
  - verbs.csv: 14.871 động từ, có thể, cặp thể, chia ngôi, quá khứ, mệnh lệnh.
  - adjectives.csv: 11.941 tính từ, có dạng ngắn, so sánh, biến cách đầy đủ.
  - others.csv: 5.031 từ loại khác.
- Nghĩa chỉ có tiếng Anh và tiếng Đức. Nghĩa tiếng Việt lấy từ Russ Dict, ghép theo cột `bare`.
- README của repo gốc ghi các tệp CSV này đã cũ so với cơ sở dữ liệu trực tuyến.

## frequency/
- ru_50k.txt: 50.000 dạng từ tiếng Nga thường gặp nhất kèm số lần xuất hiện, tính từ phụ đề phim OpenSubtitles 2018.
- Nguồn: https://github.com/hermitdave/FrequencyWords, tải ngày 2026-12-06.
- Giấy phép nội dung: CC BY-SA 4.0.
- Đây là dạng từ đã biến đổi, chưa quy về từ gốc. Muốn xếp hạng từ gốc thì ghép với các cột biến cách trong openrussian/.

## comer/
- comer_5000_annotated_csv.csv: 5.000 từ gốc tiếng Nga thường gặp nhất (theo từ điển tần suất Lyashevskaya và Sharov 2009, Kho ngữ liệu Quốc gia Nga), có từ loại, tần suất, tiền tố, gốc, hậu tố, họ từ, cặp thể, cách chi phối của động từ, động từ chuyển động. readme.txt giải thích 33 cột.
- Nguồn: William J. Comer, "Data from: Russian's Most Frequent Words and Vocabulary Instruction" (2020), https://doi.org/10.15760/wll-data.01, tải ngày 2026-12-06.
- Giấy phép: CC0 1.0 (không cần ghi công, nhưng nên trích dẫn).
- App dùng cột Rank để xếp thứ tự từ cho bài học, thẻ ghi nhớ và trò chơi.

## tatoeba/
- rus-eng.tsv.gz: 720.057 câu tiếng Nga kèm một bản dịch tiếng Anh (nén gzip, 77 MB khi giải nén).
- rus-vie.tsv: 410 câu tiếng Nga kèm bản dịch tiếng Việt (Tatoeba có rất ít cặp Nga-Việt).
- Cột: rus_id, rus, eng_id/vie_id, eng/vie. ID là số câu trên tatoeba.org, dùng để ghi công từng câu.
- Nguồn: bản xuất hàng tuần https://downloads.tatoeba.org/exports/ (rus/eng/vie_sentences.tsv.bz2 và links.tar.bz2), tải ngày 2026-12-06. Chỉ giữ cặp có liên kết dịch trực tiếp.
- Giấy phép: CC BY 2.0 FR. Phải ghi công Tatoeba (tatoeba.org) trong app. Một số câu có giấy phép CC0, ghi công chung là đủ.
- Câu chưa có dấu trọng âm; app đánh dấu bằng bảng dạng từ của openrussian/.
