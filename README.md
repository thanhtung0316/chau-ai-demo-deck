# chau-ai-demo-deck

Trang công khai chứa **brief kịch bản video demo Châu AI Companion**.

## Cách cập nhật (mọi người reload là thấy bản mới)

1. Sửa nội dung trong [`brief-demo-vi.md`](brief-demo-vi.md).
2. `git add -A && git commit -m "update brief" && git push`.
3. GitHub Actions tự render `brief-demo-vi.md` → `index.html` và deploy lên GitHub Pages.
4. Sau ~30–60s, URL Pages hiển thị bản mới. Người xem chỉ cần reload trình duyệt.

> `index.html` trong repo là bản pre-render để xem nhanh; bản chạy thật do workflow render lại từ `.md` mỗi lần push.

## Một lần duy nhất: bật Pages

Settings → Pages → **Source: GitHub Actions**.

URL sau khi bật: `https://<owner>.github.io/chau-ai-demo-deck/`
