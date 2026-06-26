document.addEventListener("DOMContentLoaded", function () {

    // ==========================
    // Navigation
    // ==========================
    document.querySelectorAll('.nav-item').forEach(item => {
        item.addEventListener('click', function (e) {
            e.preventDefault();

            document.querySelectorAll('.nav-item').forEach(link => {
                link.classList.remove('active');
            });

            if (!this.classList.contains('contact')) {
                this.classList.add('active');
            }

            const targetId = this.getAttribute('href');
            const targetSection = document.querySelector(targetId);

            if (targetSection) {
                targetSection.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }

            if (window.innerWidth <= 992) {
                document.getElementById('leftColumn').classList.remove('active');
                document.getElementById('menuOverlay').classList.remove('active');
                document.getElementById('menuToggle').innerHTML =
                    '<i class="fas fa-bars"></i>';
            }
        });
    });

    // ==========================
    // Resume Button
    // ==========================
    const primaryBtn = document.querySelector('.btn-primary-custom');

    if (primaryBtn) {
        primaryBtn.addEventListener('click', function (e) {
            e.preventDefault();
            alert('Resume download started!');
        });
    }

    // ==========================
    // Secondary Button
    // ==========================
    const secondaryBtn = document.querySelector('.btn-secondary-custom');

    if (secondaryBtn) {
        secondaryBtn.addEventListener('click', function (e) {
            e.preventDefault();
            alert('Pro version features coming soon!');
        });
    }

    // ==========================
    // Contact Form
    // ==========================
    const contactForm = document.getElementById('contactForm');

    if (contactForm) {
        contactForm.addEventListener('submit', function (e) {
            e.preventDefault();
            alert('Thank you for your message! I will get back to you soon.');
            this.reset();
        });
    }

    // ==========================
    // Active Menu On Scroll
    // ==========================
    const sections = document.querySelectorAll('section');
    const navItems = document.querySelectorAll('.nav-item');

    window.addEventListener('scroll', function () {

        let currentSectionId = '';

        sections.forEach(section => {

            const sectionTop = section.offsetTop;
            const sectionHeight = section.clientHeight;

            if (
                window.scrollY + 100 >= sectionTop &&
                window.scrollY + 100 < sectionTop + sectionHeight
            ) {
                currentSectionId = '#' + section.id;
            }

        });

        navItems.forEach(item => {

            item.classList.remove('active');

            if (
                item.getAttribute('href') === currentSectionId &&
                !item.classList.contains('contact')
            ) {
                item.classList.add('active');
            }

        });

    });

    // ==========================
    // Bootstrap Tooltip
    // ==========================
    document.querySelectorAll('[title]').forEach(el => {
        new bootstrap.Tooltip(el);
    });

    // ==========================
    // Mobile Menu
    // ==========================
    const menuToggle = document.getElementById('menuToggle');
    const leftColumn = document.getElementById('leftColumn');
    const menuOverlay = document.getElementById('menuOverlay');

    function toggleMenu() {

        leftColumn.classList.toggle('active');
        menuOverlay.classList.toggle('active');

        menuToggle.innerHTML = leftColumn.classList.contains('active')
            ? '<i class="fas fa-times"></i>'
            : '<i class="fas fa-bars"></i>';
    }

    if (menuToggle) {
        menuToggle.addEventListener('click', toggleMenu);
    }

    if (menuOverlay) {
        menuOverlay.addEventListener('click', toggleMenu);
    }

    window.addEventListener('resize', function () {

        if (window.innerWidth > 992) {

            leftColumn.classList.remove('active');
            menuOverlay.classList.remove('active');

            menuToggle.innerHTML = '<i class="fas fa-bars"></i>';

        }

    });

    // ==========================
    // Skills Animation
    // ==========================
    const skillsSection = document.getElementById('skills');

    let skillsAnimated = false;

    function animateSkills() {

        document.querySelectorAll('.skill-bar-fill').forEach(function (bar) {

            const width = bar.dataset.width;

            bar.style.width = width + "%";

        });

    }

    if (skillsSection) {

        const observer = new IntersectionObserver(function (entries) {

            entries.forEach(function (entry) {

                if (entry.isIntersecting && !skillsAnimated) {

                    skillsAnimated = true;

                    animateSkills();

                }

            });

        }, {
            threshold: 0.3
        });

        observer.observe(skillsSection);

    }

});