// Smooth Scroll for Navigation
document.querySelectorAll('nav a').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();

        document.querySelector(this.getAttribute('href')).scrollIntoView({
            behavior: 'smooth'
        });
    });
});

// Animated Social Media Icons
const socialMediaLinks = document.querySelectorAll('.social-media a');
socialMediaLinks.forEach(link => {
    link.addEventListener('mouseover', () => {
        link.classList.add('animate-icon');
    });
    link.addEventListener('mouseout', () => {
        link.classList.remove('animate-icon');
    });
});

// Form Validation
const form = document.querySelector('form');
form.addEventListener('submit', function (e) {
    const name = document.getElementById('name').value;
    const email = document.getElementById('email').value;
    const subject = document.getElementById('subject').value;
    const message = document.getElementById('message').value;

    if (!name || !email || !subject || !message) {
        alert('Please fill in all fields.');
        e.preventDefault();
    }
});

// Animate Icons CSS
const style = document.createElement('style');
style.innerHTML = `
    .animate-icon {
        animation: bounce 0.5s;
    }
    
    @keyframes bounce {
        0%, 20%, 50%, 80%, 100% {
            transform: translateY(0);
        }
        40% {
            transform: translateY(-10px);
        }
        60% {
            transform: translateY(-5px);
        }
    }
`;
document.head.appendChild(style);
// GSAP Animations
gsap.from('.hero-text h1', { duration: 1.5, y: '-50%', opacity: 0, ease: 'power4.out' });
gsap.from('.hero-text p', { duration: 1.5, y: '50%', opacity: 0, ease: 'power4.out', delay: 0.3 });

// ScrollMagic Controller
const controller = new ScrollMagic.Controller();

// About Section Animation
new ScrollMagic.Scene({
    triggerElement: '#about',
    triggerHook: 0.9,
    reverse: false
})
.setTween(gsap.from('#about h2', { duration: 1, x: '-100%', opacity: 0, ease: 'power4.out' }))
.addTo(controller);

// Certifications Section Animation
new ScrollMagic.Scene({
    triggerElement: '#certifications',
    triggerHook: 0.9,
    reverse: false
})
.setTween(gsap.from('#certifications h2', { duration: 1, x: '100%', opacity: 0, ease: 'power4.out' }))
.addTo(controller);

// Portfolio Section Animation
new ScrollMagic.Scene({
    triggerElement: '#portfolio',
    triggerHook: 0.9,
    reverse: false
})
.setTween(gsap.from('#portfolio h2', { duration: 1, y: '-50%', opacity: 0, ease: 'power4.out' }))
.addTo(controller);

