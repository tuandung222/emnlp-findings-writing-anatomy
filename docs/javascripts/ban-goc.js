// Mở đúng đoạn trên arXiv ngay trong trang. Chỉ tải khi người đọc bấm.
document.addEventListener("click", (e) => {
  const nut = e.target.closest("button.goc");
  if (!nut) return;
  const cu = nut.nextElementSibling;
  if (cu && cu.matches("iframe.goc")) {
    cu.remove();
    nut.textContent = "Mở bản gốc tại đây";
    nut.setAttribute("aria-expanded", "false");
    return;
  }
  const khung = document.createElement("iframe");
  khung.className = "goc";
  khung.title = "Bản gốc trên arXiv";
  khung.referrerPolicy = "no-referrer";
  khung.addEventListener("load", () => { nut.textContent = "Đóng bản gốc"; });
  khung.src = nut.dataset.src;
  nut.after(khung);
  nut.textContent = "Đang tải từ arXiv… (bấm để đóng)";
  nut.setAttribute("aria-expanded", "true");
});
