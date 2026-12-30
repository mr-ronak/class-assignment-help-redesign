(function () {
    const header = document.querySelector("[data-header]");
    const menuToggle = document.querySelector(".nav-toggle");
    const navMenu = document.querySelector(".nav-menu");

    function closeMenu() {
        if (!menuToggle || !navMenu) return;
        menuToggle.setAttribute("aria-expanded", "false");
        menuToggle.setAttribute("aria-label", "Open navigation menu");
        navMenu.classList.remove("open");
        document.body.classList.remove("menu-open");
    }

    if (menuToggle && navMenu) {
        menuToggle.addEventListener("click", function () {
            const opening = menuToggle.getAttribute("aria-expanded") !== "true";
            menuToggle.setAttribute("aria-expanded", String(opening));
            menuToggle.setAttribute("aria-label", opening ? "Close navigation menu" : "Open navigation menu");
            navMenu.classList.toggle("open", opening);
            document.body.classList.toggle("menu-open", opening);
        });

        navMenu.querySelectorAll("a").forEach(function (link) {
            link.addEventListener("click", function () {
                closeMenu();
                const destination = new URL(link.href, window.location.href);
                if (destination.pathname === window.location.pathname && destination.hash) {
                    const target = document.querySelector(destination.hash);
                    if (target) {
                        target.setAttribute("tabindex", "-1");
                        window.setTimeout(function () {
                            target.focus({ preventScroll: true });
                        }, 0);
                    }
                }
            });
        });

        document.addEventListener("keydown", function (event) {
            if (event.key === "Escape" && menuToggle.getAttribute("aria-expanded") === "true") {
                closeMenu();
                menuToggle.focus();
            }
        });

        window.addEventListener("resize", function () {
            if (window.innerWidth > 768) closeMenu();
        });
    }

    const themeToggle = document.querySelector(".theme-toggle");
    function setTheme(theme) {
        document.documentElement.setAttribute("data-theme", theme);
        try { localStorage.setItem("cah-theme", theme); } catch (error) {}
        if (themeToggle) {
            themeToggle.setAttribute("aria-label", theme === "dark" ? "Switch to light theme" : "Switch to dark theme");
        }
    }

    if (themeToggle) {
        const current = document.documentElement.getAttribute("data-theme") || "light";
        themeToggle.setAttribute("aria-label", current === "dark" ? "Switch to light theme" : "Switch to dark theme");
        themeToggle.addEventListener("click", function () {
            setTheme(document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark");
        });
    }

    document.querySelectorAll(".faq-item button").forEach(function (button) {
        const answer = document.getElementById(button.getAttribute("aria-controls"));
        if (answer) {
            answer.hidden = button.getAttribute("aria-expanded") !== "true";
        }

        button.addEventListener("click", function () {
            const expanded = button.getAttribute("aria-expanded") === "true";
            const controlledAnswer = document.getElementById(button.getAttribute("aria-controls"));
            if (!controlledAnswer) return;
            button.setAttribute("aria-expanded", String(!expanded));
            controlledAnswer.hidden = expanded;
        });
    });

    const reveals = document.querySelectorAll(".reveal");
    if ("IntersectionObserver" in window) {
        const observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.12 });
        reveals.forEach(function (element) { observer.observe(element); });
    } else {
        reveals.forEach(function (element) { element.classList.add("is-visible"); });
    }

    const backToTop = document.querySelector(".back-to-top");
    function updateScrollState() {
        const y = window.scrollY || document.documentElement.scrollTop;
        if (header) header.classList.toggle("scrolled", y > 20);
        if (backToTop) backToTop.hidden = y < 500;
    }
    window.addEventListener("scroll", updateScrollState, { passive: true });
    updateScrollState();
    if (backToTop) {
        backToTop.addEventListener("click", function () {
            window.scrollTo({ top: 0, behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
        });
    }

    const path = window.location.pathname.replace(/\/+$/, "") || "/";
    document.querySelectorAll(".nav-links a[data-nav-route]").forEach(function (link) {
        const isCurrentRoute = link.pathname.replace(/\/+$/, "") === path;
        link.classList.toggle("active", isCurrentRoute);
        if (isCurrentRoute && !link.hasAttribute("aria-current")) {
            link.setAttribute("aria-current", "page");
        } else if (!isCurrentRoute) {
            link.removeAttribute("aria-current");
        }
    });

    if (path === "" || path === "/") {
        const sectionLinks = Array.from(document.querySelectorAll(".nav-links [data-nav-section]"));
        const sections = sectionLinks.map(function (link) {
            return document.querySelector("#" + link.getAttribute("data-nav-section"));
        }).filter(Boolean);

        function highlightSection() {
            let current = null;
            const homeLink = document.querySelector('.nav-links a[data-nav-route="home"]');
            const offset = window.scrollY + 150;
            sections.forEach(function (section) {
                if (section.offsetTop <= offset) current = section.id;
            });
            sectionLinks.forEach(function (link) {
                const isCurrent = link.getAttribute("data-nav-section") === current;
                link.classList.toggle("active", isCurrent);
                if (isCurrent) {
                    link.setAttribute("aria-current", "location");
                    if (homeLink) {
                        homeLink.classList.remove("active");
                        homeLink.removeAttribute("aria-current");
                    }
                } else {
                    link.removeAttribute("aria-current");
                }
            });
            if (!current && homeLink) {
                homeLink.classList.add("active");
                homeLink.setAttribute("aria-current", "page");
            }
        }
        window.addEventListener("scroll", highlightSection, { passive: true });
        highlightSection();
    }
}());
