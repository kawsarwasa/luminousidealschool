const toggle = document.querySelector(".hamb");
const narrow = window.matchMedia("(max-width: 720px)");

function setSidebar(open) {
  document.body.classList.toggle("mobile-open", narrow.matches && open);
  document.body.classList.toggle("sidebar-closed", !narrow.matches && !open);
  toggle.setAttribute("aria-expanded", String(open));
}

toggle.addEventListener("click", () => setSidebar(toggle.getAttribute("aria-expanded") !== "true"));
document.querySelector(".overlay").addEventListener("click", () => {
  setSidebar(false);
  toggle.focus();
});
document.addEventListener("keydown", event => {
  if (event.key === "Escape" && narrow.matches && document.body.classList.contains("mobile-open")) {
    setSidebar(false);
    toggle.focus();
  }
});
narrow.addEventListener("change", () => setSidebar(!narrow.matches));
setSidebar(!narrow.matches);
