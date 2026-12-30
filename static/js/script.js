$(function () {
    $('.navbar .nav-link').filter(function () { return this.pathname === location.pathname; }).addClass('active');
    if ($.fn.owlCarousel) $('.owl-carousel').owlCarousel({
        loop: true, margin: 10, nav: true, autoplay: true,
        autoplayTimeout: 3000, autoplayHoverPause: true,
        responsive: { 0: { items: 1 }, 700: { items: 3 }, 1200: { items: 4 } }
    });
    $('#cityFilter').on('change', function () {
        const city = this.value;
        $('.review-card').each(function () { $(this).parent().toggle(city === 'all' || this.dataset.city === city); });
    });
    $('#blogSearch').on('input', function () {
        const q = this.value.toLowerCase();
        $('.blog-section .card').each(function () { $(this).parent().toggle(this.textContent.toLowerCase().includes(q)); });
    });
    $('#faqSearch').on('input', function () {
        const q = this.value.toLowerCase();
        $('#faqList .accordion-item').each(function () { $(this).toggle(this.textContent.toLowerCase().includes(q)); });
    });
    $('.expire').each(function () {
        const m = this.textContent.match(/(\d{2})\.(\d{2})\.(\d{4})/);
        if (m && new Date(+m[3], m[2] - 1, +m[1], 23, 59) < new Date()) {
            $(this).text('Expired on ' + m[0]).closest('.coupon-card').addClass('expired');
        }
    });
    const label = $('#cityName');
    try { label.text(localStorage.getItem('city') || 'Select City'); } catch (e) {}
    $('#locationBtn').next().on('click', 'a', function (e) {
        e.preventDefault();
        const city = $(this).text().trim();
        label.text(city);
        try { localStorage.setItem('city', city); } catch (err) {}
    });
});
