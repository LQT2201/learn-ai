# Lọc dữ liệu và bảo mật cấp ô trong Lake Formation / Data filtering and cell-level security in Lake Formation

- **Source URL:** https://docs.aws.amazon.com/lake-formation/latest/dg/data-filtering.html

---

## Tổng quan (Overview)

**Data filters** trong AWS Lake Formation cho phép hạn chế dữ liệu trả về trong kết quả truy vấn ở 3 cấp độ: **Column-level**, **Row-level**, và **Cell-level** (bao gồm cả cấu trúc **nested columns / `struct`**).

> **Quy tắc bảo mật quan trọng:** Data filters **chỉ áp dụng cho thao tác đọc (`SELECT`)**. Bạn chỉ có thể cấp quyền **`SELECT`** của Lake Formation khi đính kèm data filter.

---

## 3 Cấp độ bảo mật với Data Filters

1. **Column-level security (Bảo mật cấp cột):**
   - Chỉ cho phép xem một số cột (hoặc sub-structure của cột lồng nhau) nhất định — ví dụ ẩn PII (SSN, ngày sinh) với nhân viên ngoài phòng HR.
   - Cấu hình: Chỉ định danh sách cột (`ColumnNames` hoặc `ColumnWildcard.ExcludedColumnNames`) + cho phép tất cả các hàng (**Access to all rows** / `AllRowsWildcard`).
2. **Row-level security (Bảo mật cấp hàng):**
   - Chỉ cho phép xem các hàng thỏa mãn điều kiện lọc trên một hoặc nhiều cột — ví dụ nhân viên HR khu vực nào chỉ xem được hồ sơ khu vực đó.
   - Cấu hình: Chọn tất cả các cột (**Access to all columns** / all-columns wildcard) + chỉ định **Row filter expression**.
3. **Cell-level security (Bảo mật cấp ô):**
   - Kết hợp **Row filtering + Column filtering** để giới hạn các ô cụ thể trong lưới bảng (ví dụ: ẩn cột `street_address` nếu `country = 'UK'`, nhưng cho xem nếu `country = 'US'`).
   - Cấu hình: Chỉ định cả **Column specification** (include/exclude cột) **và** **Row filter expression**.

---

## Cấu trúc Data Filter & API `CreateDataCellsFilter`

Mỗi data filter gắn với một bảng cụ thể trong Data Catalog và gồm các thành phần:
- **Filter name (`Name`)**, **Catalog ID (`TableCatalogId`)**, **Database (`DatabaseName`)**, **Table (`TableName`)**.
- **Column specification:** `ColumnNames` (danh sách cột được xem) hoặc `ColumnWildcard` với `ExcludedColumnNames` (loại trừ cột bị cấm).
- **Row filter expression (`RowFilter.FilterExpression`):** Cú pháp giống mệnh đề `WHERE` của ngôn ngữ **PartiQL** (chuỗi hằng dùng dấu nháy đơn `'pharma'`). Nếu cho phép mọi hàng dùng `AllRowsWildcard`.

### Ví dụ API `CreateDataCellsFilter`
- **Cell-level filter** (chỉ xem các dòng `product_type='pharma'` và ẩn cột `customer_name`):
  ```json
  {
    "Name": "restrict-pharma",
    "DatabaseName": "sales",
    "TableName": "orders",
    "TableCatalogId": "111122223333",
    "RowFilter": {"FilterExpression": "product_type='pharma'"},
    "ColumnWildcard": {
      "ExcludedColumnNames": ["customer_name"]
    }
  }
  ```
- **Nested columns (Cột lồng nhau):** Dùng dấu ngoặc kép bọc tên phân cấp để tránh lỗi ký tự đặc biệt và giữ tương thích ngược:
  `"ColumnNames": ["customer", "\"product\".\"offer\""]` và `"FilterExpression": "customer.customerName <> 'John'"`.

---

## Quyền hạn & Dịch vụ hỗ trợ (Permissions & Engine Support)

- **Ai có quyền tạo Data Filter?** **Data Lake Administrators** mặc định có quyền trên mọi bảng. Người dùng khác cần có quyền **`SELECT` với grant option** trên bảng đó.
- **Engine hỗ trợ truy vấn bảng lồng nhau có cell-level/row/column security:** **Amazon Athena**, **Amazon EMR**, và **Amazon Redshift Spectrum**.
