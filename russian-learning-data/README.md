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
