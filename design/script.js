(function () {
  const stage = document.getElementById("canvas-stage");
  const pageCanvas = document.getElementById("page-canvas");
  const viewportButtons = document.querySelectorAll(".viewport-btn");
  const specToggle = document.getElementById("toggle-specs");
  const mobileToggle = document.getElementById("mobile-menu-toggle");
  const mobileDrawer = document.getElementById("mobile-drawer");

  // Viewport Preview Switcher (Desktop 1440 / Tablet 768 / Mobile 375)
  viewportButtons.forEach((button) => {
    button.addEventListener("click", () => {
      const targetViewport = button.getAttribute("data-viewport");
      if (!stage || !targetViewport) return;

      stage.setAttribute("data-viewport", targetViewport);
      viewportButtons.forEach((btn) => {
        const isCurrent = btn === button;
        btn.classList.toggle("is-active", isCurrent);
        btn.setAttribute("aria-pressed", String(isCurrent));
      });

      if (targetViewport === "desktop" && mobileDrawer && mobileToggle) {
        mobileDrawer.hidden = true;
        mobileToggle.setAttribute("aria-expanded", "false");
      }
    });
  });

  // Layout Guide Toggle
  if (specToggle && pageCanvas) {
    specToggle.addEventListener("click", () => {
      const nextState = specToggle.getAttribute("aria-pressed") !== "true";
      specToggle.setAttribute("aria-pressed", String(nextState));
      specToggle.textContent = nextState ? "Hide Guides" : "Layout Guides";
      pageCanvas.classList.toggle("show-specs", nextState);
    });
  }

  // Mobile Navigation Drawer
  if (mobileToggle && mobileDrawer) {
    mobileToggle.addEventListener("click", () => {
      const isExpanded = mobileToggle.getAttribute("aria-expanded") === "true";
      mobileToggle.setAttribute("aria-expanded", String(!isExpanded));
      mobileDrawer.hidden = isExpanded;
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && mobileToggle.getAttribute("aria-expanded") === "true") {
        mobileToggle.setAttribute("aria-expanded", "false");
        mobileDrawer.hidden = true;
        mobileToggle.focus();
      }
    });
  }
})();
