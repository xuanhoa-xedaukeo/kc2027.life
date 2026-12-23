# NGĂN 1 — `core/` (LÕI GỐC CHỈ ĐỌC — KHÔNG CHỈNH SỬA)

- **Kho gốc (Upstream):** https://github.com/tuangemini/kc2027.life
- **Chủ sở hữu & chữ ký tác giả duy nhất:** XUÂN HOÀ XE ĐẦU KÉO
- **Trạng thái:** Bảo toàn nguyên bản 100%, không sửa đổi các tệp lõi để dễ đồng bộ cập nhật mới.

## Vị trí mã nguồn lõi gốc trong kho
- `01_LOI_CHUAN/` — Bộ quy tắc `AGENTS.md`, skills, thư viện dùng chung và Cổng Soi Đèn Bảo Mật 3 lớp.
- `02_KHO_UNG_DUNG/<ten-ung-dung>/core/` — Lõi gốc của từng ứng dụng (20 ứng dụng).
- `catalog.json`, `CATALOG.md`, `CATALOG_AI_INDEX.md`, `MANIFEST_TONG.json`, `index.html`.

## Quy tắc
- Mọi tùy biến, Việt hóa và mẫu riêng của Chủ Nhân đặt trong thư mục `custom/`.
- Dữ liệu nhạy cảm thật (API key, token, STK, SĐT, cookie, session) đặt trong `KTCS_BI_MAT_CA_NHAN/` (đã khóa trong `.gitignore`).
- Video xuất ra nặng định tuyến về `D:\Video\` (trên máy này chưa có ổ `D:`, tạm dự phòng tại `03_SANG_TAO_CUA_TOI\Video_Output\`).
- Khi chạy script tự động hóa hỗ trợ, giữ phím dừng khẩn cấp `Ctrl + Shift + Q`.
