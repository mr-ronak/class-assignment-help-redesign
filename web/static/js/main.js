(function () {
    "document" in window && document.documentElement.classList.add("js");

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
            link.addEventListener("click", closeMenu);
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
        button.addEventListener("click", function () {
            const expanded = button.getAttribute("aria-expanded") === "true";
            const answer = document.getElementById(button.getAttribute("aria-controls"));
            button.setAttribute("aria-expanded", String(!expanded));
            if (answer) answer.hidden = expanded;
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
    document.querySelectorAll(".nav-links a").forEach(function (link) {
        const route = link.getAttribute("data-nav-route");
        if (route === "home" && (path === "" || path === "/")) link.classList.add("active");
        if (route === "contact" && path.endsWith("/contact")) link.classList.add("active");
    });

    if (path === "" || path === "/") {
        const sectionLinks = Array.from(document.querySelectorAll(".nav-links [data-nav-section]"));
        const sections = sectionLinks.map(function (link) {
            return document.querySelector("#" + link.getAttribute("data-nav-section"));
        }).filter(Boolean);

        function highlightSection() {
            let current = null;
            const offset = window.scrollY + 150;
            sections.forEach(function (section) {
                if (section.offsetTop <= offset) current = section.id;
            });
            sectionLinks.forEach(function (link) {
                link.classList.toggle("active", link.getAttribute("data-nav-section") === current);
            });
        }
        window.addEventListener("scroll", highlightSection, { passive: true });
        highlightSection();
    }
}());
