function animateKpi(node) {
  const target = Number(node.dataset.target || "0");
  if (!target) return;

  const hasPercent = node.textContent.includes("%");
  const hasMinutes = node.textContent.includes("min");
  const hasPlus = node.textContent.includes("+");
  const duration = 1200;
  const start = performance.now();

  function frame(now) {
    const progress = Math.min((now - start) / duration, 1);
    const value = Math.round(target * progress);
    let suffix = "";

    if (hasPercent) suffix = "%";
    if (hasPlus) suffix = "+";
    if (hasMinutes) {
      node.textContent = `~${value} min`;
    } else {
      node.textContent = `${value}${suffix}`;
    }

    if (progress < 1) {
      window.requestAnimationFrame(frame);
    }
  }

  window.requestAnimationFrame(frame);
}

function setupSpotlight() {
  const cards = document.querySelectorAll(".spotlight-card");
  cards.forEach((card) => {
    card.addEventListener("mousemove", (event) => {
      const rect = card.getBoundingClientRect();
      const x = event.clientX - rect.left;
      const y = event.clientY - rect.top;
      card.style.setProperty("--spotlight-x", `${x}px`);
      card.style.setProperty("--spotlight-y", `${y}px`);
      card.style.setProperty("--spotlight-opacity", "1");
    });

    card.addEventListener("mouseleave", () => {
      card.style.setProperty("--spotlight-opacity", "0");
    });
  });
}

function setupReveal() {
  const revealNodes = document.querySelectorAll(".reveal");
  revealNodes.forEach((node) => {
    if (node.dataset.delay) {
      node.style.setProperty("--delay", `${node.dataset.delay}ms`);
    }
  });

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("in-view");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12 }
  );

  revealNodes.forEach((node) => observer.observe(node));
}

function setupHeaderState() {
  const header = document.getElementById("siteHeader");
  if (!header) return;

  const setState = () => {
    if (window.scrollY > 18) {
      header.classList.add("scrolled");
    } else {
      header.classList.remove("scrolled");
    }
  };
  window.addEventListener("scroll", setState, { passive: true });
  setState();
}

function setupAnchorScrollSpy() {
  const anchorLinks = Array.from(document.querySelectorAll('.header-nav a[href^="/#"]'));
  if (!anchorLinks.length) return;

  const sectionIds = anchorLinks
    .map((link) => link.getAttribute("href")?.replace("/#", ""))
    .filter(Boolean);
  const sections = sectionIds.map((id) => document.getElementById(id)).filter(Boolean);
  if (!sections.length) return;

  const setActive = (id) => {
    anchorLinks.forEach((link) => {
      const targetId = link.getAttribute("href")?.replace("/#", "");
      link.classList.toggle("nav-link-active", targetId === id);
    });
  };

  const observer = new IntersectionObserver(
    (entries) => {
      const visible = entries
        .filter((entry) => entry.isIntersecting)
        .sort((a, b) => b.intersectionRatio - a.intersectionRatio);
      if (visible[0]?.target?.id) {
        setActive(visible[0].target.id);
      }
    },
    { rootMargin: "-35% 0px -45% 0px", threshold: [0.2, 0.35, 0.5, 0.7] }
  );

  sections.forEach((section) => observer.observe(section));
}

function setupAnchorSmoothScroll() {
  const links = document.querySelectorAll('.header-nav a[href^="/#"]');
  if (!links.length) return;

  links.forEach((link) => {
    link.addEventListener("click", (event) => {
      const href = link.getAttribute("href");
      if (!href?.startsWith("/#")) return;

      const id = href.replace("/#", "");
      const target = document.getElementById(id);
      if (!target) return;

      event.preventDefault();
      const header = document.getElementById("siteHeader");
      const headerHeight = header ? header.getBoundingClientRect().height : 0;
      const top = target.getBoundingClientRect().top + window.scrollY - headerHeight - 24;
      window.scrollTo({ top, behavior: "smooth" });
    });
  });
}

function setupAos() {
  if (!window.AOS) return;
  window.AOS.init({
    duration: 650,
    once: true,
    easing: "ease-out-cubic",
    offset: 50,
  });
}

function setupLucide() {
  if (!window.lucide) return;
  window.lucide.createIcons();
}

function setupGsap() {
  if (!window.gsap) return;
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  const hero = document.querySelector(".hero-card");
  if (hero) {
    const tl = window.gsap.timeline({ defaults: { ease: "power2.out" } });
    tl.from(".hero-kicker", { y: 10, opacity: 0, duration: 0.35 })
      .from(".hero-headline", { y: 16, opacity: 0, duration: 0.45 }, "-=0.15")
      .from(".hero-subcopy", { y: 12, opacity: 0, duration: 0.4 }, "-=0.2")
      .from(".hero-tags-row .chip", { y: 10, opacity: 0, duration: 0.26, stagger: 0.05 }, "-=0.2")
      .from(".hero-actions .cta-btn", { y: 10, opacity: 0, duration: 0.26, stagger: 0.05 }, "-=0.15")
      .from(".hero-avatar-wrap", { scale: 0.95, opacity: 0, duration: 0.45 }, "-=0.35");
  }

  const archSteps = document.querySelectorAll(".arch-steps-animated .arch-step");
  if (archSteps.length) {
    window.gsap.from(archSteps, {
      y: 10,
      opacity: 0,
      duration: 0.35,
      stagger: 0.06,
      ease: "power1.out",
    });
  }
}

document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".kpi-number").forEach(animateKpi);
  setupSpotlight();
  setupReveal();
  setupHeaderState();
  setupAnchorScrollSpy();
  setupAnchorSmoothScroll();
  setupAos();
  setupLucide();
  setupGsap();
});
