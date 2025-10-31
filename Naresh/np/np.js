document.addEventListener('DOMContentLoaded', () => {
    revealToSpan();
    loaderAnimation();
    initializeLocoScroll();
    cardHoverEffect();
    contentAnimation();
    updateLocalTime();
    setInterval(updateLocalTime, 60000); // Update time every minute
    contactForm();
});

function revealToSpan() {
    document.querySelectorAll(".reveal").forEach(elem => {
        const parent = document.createElement("span");
        const child = document.createElement("span");
        
        parent.classList.add("parent");
        child.classList.add("child");
        
        child.innerHTML = elem.innerHTML;
        parent.appendChild(child);
        
        elem.innerHTML = "";
        elem.appendChild(parent);
    });
}

function loaderAnimation() {
    const tl = gsap.timeline();
    
    tl.from("#loader .child span", {
        x: 100,
        delay: 1,
        stagger: 0.2,
        duration: 1.4,
        ease: "power3.inOut"
    })
    .to("#loader .parent .child", {
        y: "-110%",
        duration: 1,
        delay: 1.5,
        ease: "circ.inOut"
    })
    .to("#loader", {
        height: 0,
        duration: 1,
        ease: "circ.inOut"
    })
    .to("#green", {
        height: "100%",
        top: 0,
        duration: 1,
        delay: -0.5,
        ease: "circ.inOut",
    })
    .to("#green", {
        height: "0%",
        duration: 1,
        delay: -0.5,
        ease: "circ.inOut",
    });
}

function initializeLocoScroll() {
    new LocomotiveScroll({
        el: document.querySelector('#main'),
        smooth: true
    });
}


function cardHoverEffect() {
    const cursor = document.querySelector("#cursor");
    const work = document.querySelector("#work");
    
    document.querySelectorAll(".cnt").forEach((cnt) => {
        const cursorChild = cursor.children[cnt.dataset.index];
        
        cnt.addEventListener("mousemove", (e) => {
            const rect = cnt.getBoundingClientRect();
            const x = e.clientX - rect.left - cursorChild.offsetWidth / 2;
            const y = e.clientY - rect.top - cursorChild.offsetHeight / 2;
            
            cursorChild.style.opacity = '1';
            cursorChild.style.transform = `translate(${x}px, ${y}px)`;
            cnt.style.filter = "grayscale(0)";
            work.style.backgroundColor = "#" + cnt.dataset.color;
        });
        
        cnt.addEventListener("mouseleave", () => {
            cursorChild.style.opacity = '0';
            cnt.style.filter = "none";
            work.style.backgroundColor = "#F2F2F2";
        });
    });
}

function contentAnimation() {
    const tl = gsap.timeline({delay: 7}); // 7 second delay

    // Navigation bar animation
    tl.from("#nav a", {
        y: (index) => index % 2 === 0 ? "100%" : "-100%",
        duration: 0.8,
        ease: "power3.out",
        stagger: 0.2
    })

    // Animate "Creative" from bottom to top
    .from(".row:nth-child(2) h1.reveal .child", {
        y: "100%",
        duration: 1,
        ease: "power3.out"
    })
    
    // Animate the text below "Creative"
    .from(".row:nth-child(2) .text h5.reveal .child", {
        y: "100%",
        duration: 0.8,
        stagger: 0.2,
        ease: "power3.out"
    }, "-=0.5")
    
    // Pixel animation for "AI"
    .from(".row:nth-child(3) span", {
        opacity: 0,
        duration: 1,
        ease: "power3.out",
        onStart: pixelAnimation
    }, "-=0.5")
    
    // Animate "Developer" from top to bottom
    .from(".row:nth-child(3) h1.reveal .child", {
        y: "-100%",
        duration: 1,
        ease: "power3.out"
    }, "-=0.7")

    // Animate imagery section
    .from("#imagery", {
        opacity: 0,
        y: 50,
        duration: 1,
        ease: "cubic-bezier(0.19, 1, 0.22, 1)"
    })
    .from("#imglef h1", {
        opacity: 0,
        y: 50,
        duration: 2,
        ease: "cubic-bezier(0.19, 1, 0.22, 1)",
        stagger: 0.2
    }, "-=0.5")
    .from("#imgrig .imgcntnr", {
        opacity: 0,
        y: 50,
        rotation: 10,
        duration: 3,
        ease: "cubic-bezier(0.19, 1, 0.22, 1)",
        stagger: 0.2
    }, "-=0.5");
}

function pixelAnimation() {
    const aiSpan = document.querySelector(".row:nth-child(3) span");
    aiSpan.style.opacity = 1;
    const html = aiSpan.innerHTML;
    aiSpan.innerHTML = '';
    for (let i = 0; i < html.length; i++) {
        setTimeout(() => {
            aiSpan.innerHTML += html[i];
        }, i * 100);
    }
}

function updateLocalTime() {
    const now = new Date();
    const hours = now.getHours().toString().padStart(2, '0');
    const minutes = now.getMinutes().toString().padStart(2, '0');
    document.getElementById('localTime').textContent = `${hours}:${minutes}`;
}

function contactForm() {
    document.getElementById('contactForm').addEventListener('submit', function(e) {
        e.preventDefault();
        const button = this.querySelector('button[type="submit"]');
        button.style.animation = 'sendAnimation 0.5s ease';
        setTimeout(() => {
            button.style.animation = '';
            console.log('Form submitted');
            // Here you would typically send the form data to a server
        }, 500);
    });
}