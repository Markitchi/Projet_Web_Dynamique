/**
 * Bauhaus Platform — Client-side interactions
 */

document.addEventListener('DOMContentLoaded', function () {

    // Auto-dismiss flash messages after 5 seconds
    const alerts = document.querySelectorAll('.bh-alert');
    alerts.forEach(function (alert) {
        setTimeout(function () {
            alert.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
            alert.style.opacity = '0';
            alert.style.transform = 'translateY(-10px)';
            setTimeout(function () {
                alert.remove();
            }, 400);
        }, 5000);
    });

    // Confirm delete actions
    const deleteForms = document.querySelectorAll('[data-confirm]');
    deleteForms.forEach(function (form) {
        form.addEventListener('submit', function (e) {
            const message = form.getAttribute('data-confirm');
            if (!confirm(message)) {
                e.preventDefault();
            }
        });
    });

    // Add staggered fade-in animation to card lists
    const cards = document.querySelectorAll('.bh-card');
    cards.forEach(function (card, index) {
        card.style.opacity = '0';
        card.style.animation = 'fadeInUp 0.4s ease forwards';
        card.style.animationDelay = (index * 0.08) + 's';
    });

    // Character counter for motivation textarea
    const motivationField = document.getElementById('motivation');
    const charCounter = document.getElementById('char-counter');
    if (motivationField && charCounter) {
        motivationField.addEventListener('input', function () {
            const count = motivationField.value.length;
            charCounter.textContent = count + ' / 3000';
            if (count < 50) {
                charCounter.style.color = '#E63946';
            } else {
                charCounter.style.color = '#27AE60';
            }
        });
    }
});
