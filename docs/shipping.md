# Đưa bản mới lên và quay lại bản cũ

Gộp vào `main` là lên môi trường chạy thử, khi đã có môi trường đó (OPS-1). Tag cuối sprint là bản để demo và để quay lại khi hỏng.

Agent chuẩn bị lệnh và ghi chú bằng skill `ship-sprint`. **Người giữ vai "Đưa bản mới lên" bấm** tag, GitHub Release và triển khai. Ai giữ vai: bảng vai trò ở [workflow.md](workflow.md).

Cách đánh số, gắn tag và quyền cho qua điều kiện ở trang này là **đề xuất, nhóm chưa chốt**.

## Nơi chạy: đang chờ CH-05

> [MÂU THUẪN: MT-8. README.md, AGENTS.md và .railway/railway.ts của repo này triển khai bằng Railway. Kiến trúc v0.2 mục 8.2 đặt mọi container trên một máy chạy Docker Compose. CH-05 chưa chốt.]

Tới khi CH-05 được trả lời, nhóm chạy trên máy cá nhân (QD-73), tức cột giữa của bảng này.

| Repo | Chưa có máy chủ | Có máy chủ |
|---|---|---|
| Backend | `docker compose up --build` từ tag | Tự triển khai khi gộp `main`, migration chạy trước |
| Web | Build CMS từ tag. SDK mang cùng số phiên bản với tag | Như backend |
| Mobile | `flutter build apk` từ tag, gắn APK vào GitHub Release | Như cột bên trái |

Chốt CH-05 xong thì sửa trang này trong cùng PR với cấu hình triển khai:

| Nếu chọn | Việc phải viết thêm |
|---|---|
| Railway | Cách đưa `api` và `worker` về bản trước mà không chạy `preDeploy`, vì `alembic upgrade head` của bản cũ sẽ hỏng như ở bước 6. Nơi chạy Keycloak và scanner không có mạng (QD-61), vì `.railway/railway.ts` hiện chỉ có `api`, `worker`, `postgres` |
| Một máy Docker Compose | Ai vào được máy chủ, lệnh triển khai từ tag, mạng riêng cho worker và scanner, nơi để bản sao lưu (OPS-4) |

## Sáu bước cuối sprint

Làm sau khi PR archive của cả ba repo đã gộp.

### 1. Kiểm điều kiện

- [ ] CI của `main` xanh ở cả ba repo.
- [ ] Không còn PR nào gắn nhãn `needs-spec`, kể cả PR đã gộp. Trả xong spec PR thì gỡ nhãn.
- [ ] Không còn lỗi nghiêm trọng đang mở trên sheet.
- [ ] PR archive của sprint đã gộp ở cả ba repo.

Một điều chưa đạt thì dừng. Chưa đạt mà vẫn phải demo thì người quản lý sprint quyết định, và ghi vào ghi chú phát hành.

### 2. Đánh số

Cả ba repo cùng tag `v0.<số sprint>.0`, ví dụ S02 là `v0.2.0`. Repo không đổi gì trong sprint vẫn gắn tag, để ba số luôn khớp. Sửa gấp thì tăng số cuối ở cả ba repo: `v0.2.1`.

### 3. Lên theo thứ tự backend, web, mobile

API phải chạy được với app của sprint trước, vì người dùng cập nhật app chậm hơn. Thay đổi phá tương thích thì tách hai sprint: sprint này thêm cái mới, sprint sau mới bỏ cái cũ.

Lệnh ở mỗi repo, chạy trên `main` đã cập nhật:

```powershell
git switch main
git pull --ff-only
git tag -a v0.2.0 -m "S02"
git push origin v0.2.0
```

Chạy backend từ tag khi chưa có máy chủ:

```powershell
git switch --detach v0.2.0
docker compose up --build -d
curl.exe http://localhost:8000/health/ready
```

Xong khi lệnh cuối trả mã 200.

Lệnh build và cài của web và mobile chưa có, vì hai repo chưa có app. Change `demo-local` của mỗi repo dựng khung xong thì thêm lệnh vào đây.

### 4. Kiểm nhanh

- [ ] Đăng nhập.
- [ ] Mở một mini-app.
- [ ] Thu hồi mini-app đó trên CMS. Bản đang mở bị đóng.
- [ ] Mở lại thì bị từ chối.

Chức năng nào chưa làm xong thì ghi "chưa có", không đánh dấu đạt.

### 5. Ghi chú phát hành

Viết ở GitHub Release của từng repo:

- UC và AC mới chạy được.
- Migration: tên file, và code của bản trước có chạy được sau migration này không.
- Biến môi trường mới.
- Phần chưa làm và lỗi đã biết.

### 6. Hỏng thì quay lại tag trước

Quay lại khi bước 4 có một dòng hỏng mà không sửa được ngay trong buổi đó. Theo thứ tự ngược: mobile, web, backend.

```powershell
git switch --detach v0.1.0
docker compose up --build -d --no-deps api worker
curl.exe http://localhost:8000/health/ready
```

- Lần đầu chưa có tag trước thì không có bản để quay lại: dừng, sửa trên `main`, rồi ra số kế tiếp.
- **Không chạy migration lùi.** Mỗi migration phải chạy được với code của bản trước: thêm cột thì cho phép trống, đổi tên cột thì tách hai sprint.
- Phải có `--no-deps`. Bỏ nó đi thì Compose chạy lại `alembic upgrade head` bằng code của tag cũ, Alembic báo `Can't locate revision` vì không biết migration mới, và `api` không lên. Lỗi Alembic này đã thử thật, còn lệnh Compose ở trên **chưa chạy thử** vì máy viết tài liệu không có Docker. Người giữ vai thử một lần ở S01.
- Mỗi lần triển khai hoặc quay lại phải xong trong 5 phút. API ngừng quá 5 phút thì mọi mini-app đang mở bị đóng (RR-12).
- Không xoá tag hỏng và không dùng lại số đó. Sửa xong thì ra số kế tiếp.
- Bản mobile đã cài thì không tự lùi được: gửi lại APK của tag trước. Android không cho cài đè bản có số thấp hơn, phải gỡ app trước, và mất dữ liệu trên máy.

## Sửa gấp giữa sprint

1. Nhánh `fix/UC-xx-<tên>` từ `main`, gắn nhãn `needs-spec` nếu có đổi hành vi.
2. Một dev khác duyệt, CI xanh, rồi gộp.
3. Kiểm điều kiện riêng: CI của commit sắp gắn tag xanh, và lỗi cần sửa đã hết. Không cần PR archive, và được còn nhãn `needs-spec` của chính bản sửa này.
4. Tag số kế tiếp, lên theo thứ tự ở bước 3, chạy lại bước 4. Tag từ `main` mang theo cả phần đã gộp của sprint đang chạy. Không muốn vậy thì tạo nhánh từ tag đang dùng, `git cherry-pick` commit sửa rồi tag trên nhánh đó.
5. Có đổi hành vi thì mở spec PR trong 24 giờ, rồi gỡ nhãn.
