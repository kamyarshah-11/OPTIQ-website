"use strict";
const meeting = document.querySelector("#meeting");
let contactMode = false;
document.querySelectorAll("[data-meeting], [data-contact]").forEach((link) => {
  link.addEventListener("click", (event) => {
    if (!meeting?.showModal) return;
    event.preventDefault();
    contactMode = link.hasAttribute("data-contact");
    const title = meeting.querySelector("h2");
    if (title) title.textContent = contactMode ? "تماس با تیم OPTIQ" : "درخواست جلسه معرفی";
    meeting.showModal();
  });
});
document.querySelector("[data-close]")?.addEventListener("click", () => meeting.close());
document.querySelector("#meeting-form")?.addEventListener("submit", (event) => {
  event.preventDefault();
  const data = new FormData(event.currentTarget);
  const subject = contactMode ? "تماس با تیم OPTIQ" : "درخواست جلسه معرفی OPTIQ";
  const body = "نام: " + data.get("name") + "\n\n" + data.get("message");
  window.location.href = "mailto:?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
  meeting.close();
});
if ("IntersectionObserver" in window && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible", "is-shown");
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.08 });
  document.querySelectorAll(".section-head, .card, .statement, .flow").forEach((element) => {
    element.classList.add("reveal-ready");
    observer.observe(element);
  });
  document.querySelectorAll(".motion-item").forEach((element) => {
    element.classList.add("is-pending");
    observer.observe(element);
  });
}
document.querySelectorAll(".flow .node").forEach((node, index) => {
  node.style.setProperty("--i", index);
});
document.querySelector("[data-top]")?.addEventListener("click", (event) => {
  event.preventDefault();
  window.scrollTo({ top: 0, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
});

if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const progress = document.createElement("div");
  progress.className = "scroll-progress";
  progress.setAttribute("aria-hidden", "true");
  document.body.append(progress);
  let scheduled = false;
  const updateProgress = () => {
    const range = document.documentElement.scrollHeight - window.innerHeight;
    progress.style.transform = "scaleX(" + (range > 0 ? Math.min(1, window.scrollY / range) : 0) + ")";
    scheduled = false;
  };
  const scheduleProgress = () => {
    if (!scheduled) {
      scheduled = true;
      requestAnimationFrame(updateProgress);
    }
  };
  window.addEventListener("scroll", scheduleProgress, { passive: true });
  window.addEventListener("resize", scheduleProgress);
  updateProgress();
}
