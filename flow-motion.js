"use strict";
(() => {
  const ns = "http://www.w3.org/2000/svg";
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const colors = ["#4cf4ff", "#ffae42", "#ad85ff", "#4dffae", "#ff65bd", "#67aaff"];
  const make = (tag, attrs = {}) => {
    const element = document.createElementNS(ns, tag);
    Object.entries(attrs).forEach(([key, value]) => element.setAttribute(key, value));
    return element;
  };
  document.querySelectorAll(".flow").forEach((flow, flowIndex) => {
    const core = flow.querySelector(".core");
    const nodes = [...flow.querySelectorAll(".node")];
    if (!core || !nodes.length) return;
    const overlay = make("svg", { class: "flow-connections", "aria-hidden": "true" });
    flow.prepend(overlay);
    flow.classList.add("connected-flow");
    let inView = true;
    const syncMotion = () => {
      if (reduced.matches || !inView || document.hidden) overlay.pauseAnimations?.();
      else overlay.unpauseAnimations?.();
    };
    const draw = () => {
      const bounds = flow.getBoundingClientRect();
      if (!bounds.width || !bounds.height) return;
      const target = core.getBoundingClientRect();
      const rtl = getComputedStyle(flow).direction === "rtl";
      overlay.setAttribute("viewBox", "0 0 " + bounds.width + " " + bounds.height);
      overlay.replaceChildren();
      const defs = make("defs");
      const filterId = "flow-glow-" + flowIndex;
      const filter = make("filter", { id: filterId, x: "-200%", y: "-200%", width: "500%", height: "500%" });
      filter.append(make("feGaussianBlur", { stdDeviation: "3" }));
      defs.append(filter);
      overlay.append(defs);
      nodes.forEach((node, i) => {
        const rect = node.getBoundingClientRect();
        const sx = (rtl ? rect.left : rect.right) - bounds.left;
        const sy = rect.top + rect.height / 2 - bounds.top;
        const ex = (rtl ? target.right : target.left) - bounds.left;
        const ey = target.top + target.height / 2 - bounds.top +
          (i - (nodes.length - 1) / 2) * Math.min(7, target.height / (nodes.length + 1));
        const bend = (ex - sx) * .55;
        const path = "M " + sx + " " + sy + " C " + (sx + bend) + " " + sy +
          " " + (ex - bend) + " " + ey + " " + ex + " " + ey;
        const color = colors[i % colors.length];
        overlay.append(make("path", {
          d: path, fill: "none", stroke: color, "stroke-width": "1.25", opacity: ".65"
        }));
        overlay.append(make("circle", { cx: sx, cy: sy, r: "2.5", fill: color }));
        if (reduced.matches) return;
        for (let j = 0; j < 2; j++) {
          const duration = 1.8 + (i % 3) * .35;
          const begin = -(i * .24 + j * duration / 2) + "s";
          const particle = make("g", { class: "flow-particle" });
          particle.append(make("circle", { r: "5", fill: color, filter: "url(#" + filterId + ")", opacity: ".9" }));
          particle.append(make("circle", { r: "2.5", fill: color }));
          particle.append(make("circle", { r: "1", fill: "#fff" }));
          particle.append(make("animateMotion", { path, dur: duration + "s", begin, repeatCount: "indefinite" }));
          particle.append(make("animate", {
            attributeName: "opacity", values: "0;1;1;0", keyTimes: "0;.12;.82;1",
            dur: duration + "s", begin, repeatCount: "indefinite"
          }));
          overlay.append(particle);
        }
      });
      syncMotion();
    };
    let frame = 0;
    const scheduleDraw = () => {
      if (frame) cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => { frame = 0; draw(); });
    };
    draw();
    if ("ResizeObserver" in window) {
      const resize = new ResizeObserver(scheduleDraw);
      resize.observe(flow);
      resize.observe(core);
      nodes.forEach(node => resize.observe(node));
    } else window.addEventListener("resize", scheduleDraw);
    if ("IntersectionObserver" in window) {
      const visibility = new IntersectionObserver(([entry]) => {
        inView = entry.isIntersecting;
        syncMotion();
      });
      visibility.observe(flow);
    }
    reduced.addEventListener("change", scheduleDraw);
    document.addEventListener("visibilitychange", syncMotion);
    document.fonts?.ready.then(scheduleDraw);
  });
})();
