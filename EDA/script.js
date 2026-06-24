
// =========================
// INTEGER COUNTERS
// =========================

const counters = document.querySelectorAll('.counter');

counters.forEach(counter => {

    const target = parseInt(
        counter.getAttribute('data-target')
    );

    let current = 0;

    const increment = target / 100;

    function updateCounter() {

        if (current < target) {

            current += increment;

            counter.textContent =
                Math.ceil(current).toLocaleString();

            requestAnimationFrame(updateCounter);

        } else {

            counter.textContent =
                target.toLocaleString();
        }
    }

    updateCounter();
});


// =========================
// PERCENT COUNTERS
// =========================

const percentCounters =
    document.querySelectorAll('.counter-percent');

percentCounters.forEach(counter => {

    const target = parseFloat(
        counter.getAttribute('data-target')
    );

    let current = 0;

    const increment = target / 100;

    function updateCounter() {

        if (current < target) {

            current += increment;

            counter.textContent =
                current.toFixed(2) + '%';

            requestAnimationFrame(updateCounter);

        } else {

            counter.textContent =
                target.toFixed(2) + '%';
        }
    }

    updateCounter();
});


// =========================
// DECIMAL COUNTERS
// =========================

const decimalCounters =
    document.querySelectorAll('.counter-decimal');

decimalCounters.forEach(counter => {

    const target = parseFloat(
        counter.getAttribute('data-target')
    );

    let current = 0;

    const increment = target / 100;

    function updateCounter() {

        if (current < target) {

            current += increment;

            counter.textContent =
                current.toFixed(1);

            requestAnimationFrame(updateCounter);

        } else {

            counter.textContent =
                target.toFixed(1);
        }
    }

    updateCounter();
});
