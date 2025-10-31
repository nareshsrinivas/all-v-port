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

revealToSpan();
loaderAnimation();


document.addEventListener("DOMContentLoaded", () => {
    gsap.registerPlugin(CustomEase, Flip);
    CustomEase.create("hop", "M0,0 C0.053,0.604 0.157,0.72 0.293,0.837 0.435,0.959 0.633,1 1,1");

    const ITEMS_COUNT = 30;
    const RADIUS = 200;
    const container = document.querySelector(".container");
    const gallery = document.querySelector(".gallery");
    const counterElement = document.querySelector(".loader p");
    let isCircularLayout = false;

    const images = [
        'acce.jpg',
        'cyber.jpg',
        'GenAI.jpg',
        'guvi1.png',
        'guvi2.png',
        'ibm.jpg',
        'if.jpg',
        'in1.jpg',
        'in4.jpg',
        'in3.jpg',
        'Google.jpg'
    ];

    const createItems = () => {
        const fragment = document.createDocumentFragment();
        const template = document.createElement('template');
        template.innerHTML = images.map((img, i) => 
            `<div class="item"><img src="${img}" alt="Certifications ${i + 1}" style="width: 330px; height: 250px;"></div>`
        ).join('');
        
        for (let i = 0; i < ITEMS_COUNT; i++) {
            fragment.appendChild(template.content.cloneNode(true));
        }
        gallery.appendChild(fragment);
    };

    const setLayout = (circular = false) => {
        const items = gsap.utils.toArray(".item");
        const state = Flip.getState(items);
        const angleIncrement = (2 * Math.PI) / ITEMS_COUNT;
        const { offsetWidth: containerWidth, offsetHeight: containerHeight } = container;
        const { offsetWidth: itemWidth } = items[0];
        const centerX = containerWidth / 2;
        const centerY = containerHeight / 2;
        const totalWidth = circular ? RADIUS * 2 : (ITEMS_COUNT - 1) * 10 + itemWidth;
        const startX = (containerWidth - totalWidth) / 2;

        gsap.set(items, {
            left: (i) => circular 
                ? `${centerX + RADIUS * Math.cos(i * angleIncrement) - itemWidth / 2}px`
                : `${startX + i * 10}px`,
            top: (i) => circular
                ? `${centerY + RADIUS * Math.sin(i * angleIncrement) - itemWidth / 2}px`
                : "50%",
            rotation: circular ? (i) => (i * angleIncrement * 180) / Math.PI - 90 : 0,
            y: circular ? 0 : "-50%",
        });

        return state;
    };

    const animateNavItems = () => {
        gsap.to(".nav-item p", {
            y: 0,
            duration: 1,
            ease: "power3.out",
            stagger: 0.075,
        });
    };

    const initGallery = () => {
        createItems();
        
        const items = gsap.utils.toArray(".item");
        const { offsetWidth: containerWidth, offsetHeight: containerHeight } = container;
        const { offsetWidth: itemWidth, offsetHeight: itemHeight } = items[0];
    
        gsap.set(items, {
            left: containerWidth / 2 - itemWidth / 2,
            top: containerHeight / 2 - itemHeight / 2,
            opacity: 0,
            scale: 0.5
        });
    
        gsap.to(items, {
            opacity: 1,
            scale: 1,
            duration: 1,
            ease: "back.out(1.7)",
            stagger: {
                amount: 1.5,
                grid: "auto",
                from: "center"
            },
            onComplete: () => {
                setLayout();
                animateCounter();
            }
        });
    };
    
    const animateCounter = () => {
        gsap.to(counterElement, {
            innerText: 100,
            duration: 2,
            snap: "innerText",
            ease: "power2.inOut",
            onComplete: finishLoading
        });
    };
    
    const finishLoading = () => {
        gsap.to(counterElement, {
            y: -20,
            opacity: 0,
            duration: 1,
            onComplete: () => {
                toggleLayout();
                animateNavItems();
            },
        });
    };
    
    const toggleLayout = () => {
        const state = setLayout(!isCircularLayout);
        Flip.from(state, {
            duration: 1.5,
            ease: "power2.inOut",
            stagger: {
                each: 0.02,
                from: "center",
            },
            onEnter: (element) => gsap.to(element, { rotation: "+=360", duration: 1.5 }),
        });
        isCircularLayout = !isCircularLayout;
    };
    
    initGallery();

    // Fullscreen functionality
    const photoItems = document.querySelectorAll('.photo-item');
    const fullscreenOverlay = document.getElementById('fullscreen-overlay');
    const fullscreenImage = document.getElementById('fullscreen-image');

    photoItems.forEach(item => {
        item.addEventListener('click', function() {
            fullscreenImage.src = this.src;
            fullscreenOverlay.style.display = 'flex';
        });
    });

    fullscreenOverlay.addEventListener('click', function() {
        this.style.display = 'none';
    });
});