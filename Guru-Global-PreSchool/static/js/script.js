// ================= ANIMATED COUNTERS =================
function animateCounters() {
    const counters = document.querySelectorAll(".counter");
    if (!counters.length) return;

    const speed = 60; // lower = faster

    counters.forEach(counter => {
        const target = +counter.getAttribute("data-target");
        let current = 0;
        const increment = Math.max(1, Math.ceil(target / speed));

        const update = () => {
            current += increment;
            if (current >= target) {
                counter.innerText = target;
            } else {
                counter.innerText = current;
                requestAnimationFrame(update);
                setTimeout(() => requestAnimationFrame(update), 20);
            }
        };
        update();
    });
}

// Only animate once the counters section scrolls into view
function initCounterObserver() {
    const counterSection = document.querySelector(".counters");
    if (!counterSection) return;

    let animated = false;

    const observer = new IntersectionObserver(entries => {
        entries.forEach(entry => {
            if (entry.isIntersecting && !animated) {
                animateCounters();
                animated = true;
            }
        });
    }, { threshold: 0.4 });

    observer.observe(counterSection);
}

// ================= TESTIMONIAL CAROUSEL =================
function initTestimonialCarousel() {
    const slides = document.querySelectorAll(".testimonial-slide");
    const dots = document.querySelectorAll(".carousel-dots .dot");
    if (!slides.length) return;

    let current = 0;

    function showSlide(index) {
        slides.forEach(s => s.classList.remove("active"));
        dots.forEach(d => d.classList.remove("active"));
        slides[index].classList.add("active");
        if (dots[index]) dots[index].classList.add("active");
        current = index;
    }

    dots.forEach(dot => {
        dot.addEventListener("click", () => {
            showSlide(+dot.getAttribute("data-slide"));
        });
    });

    setInterval(() => {
        const next = (current + 1) % slides.length;
        showSlide(next);
    }, 5000);
}

// ================= FAQ ACCORDION =================
function initFaqAccordion() {
    const items = document.querySelectorAll(".faq-item");
    if (!items.length) return;

    items.forEach(item => {
        const question = item.querySelector(".faq-question");
        question.addEventListener("click", () => {
            const isOpen = item.classList.contains("open");

            // Close all others (accordion behavior)
            items.forEach(i => i.classList.remove("open"));

            if (!isOpen) {
                item.classList.add("open");
            }
        });
    });
}

// ================= INIT =================
document.addEventListener("DOMContentLoaded", () => {
    initCounterObserver();
    initTestimonialCarousel();
    initFaqAccordion();
});