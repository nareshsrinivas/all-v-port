document.addEventListener("DOMContentLoaded", () => {
    gsap.registerPlugin(CustomEase, Flip);
    CustomEase.create(
        "hop",
        "M0,0 C0.053,0.604 0.157,0.72 0.293,0.837 0.435,0.959 0.633,1 1,1"
    );

    const ITEMS_COUNT = 30;
    const RADIUS = 200;
    const container = document.querySelector(".container");
    const gallery = document.querySelector(".gallery");
    let isCircularLayout = false;

    const images = [
       "GenAI.jpg",
       "gc1.jpg",
       "guvi1.png",
       "ibm.jpg",
       "if.jpg",
       "in1.jpg",
       "li2.jpg",
       "Google.jpg",
       "unstop.jpg",
       "in2.jpg",
       "micro.png",
   ];

    const createItems = () => {
        const fragment = document.createDocumentFragment();
        for (let i = 0; i < ITEMS_COUNT; i++) {
            const item = document.createElement("div");
            item.classList.add("item");
            const img = document.createElement("img");
            img.src = images[i % images.length];
            img.alt = `Avenger ${i + 1}`;
            item.appendChild(img);
            fragment.appendChild(item);
        }
        gallery.appendChild(fragment);
    };

    const setInitialLinearLayout = () => {
        const items = document.querySelectorAll(".item");
        const totalItemsWidth = (items.length - 1) * 10 + items[0].offsetWidth;
        const startX = (container.offsetWidth - totalItemsWidth) / 2;

        gsap.set(items, {
            left: (index) => `${startX + index * 10}px`,
            top: "150%",
            rotation: 0,
            opacity: 0,
        });

        gsap.to(items, {
            top: "50%",
            y: "-50%",
            opacity: 1,
            duration: 1.5,
            ease: "power3.out",
            stagger: {
                amount: 0.5,
                from: "center",
            },
        });
    };

    const animateCounter = () => {
        const counterElement = document.querySelector(".loader p");
        gsap.to(counterElement, {
            textContent: 100,
            duration: 2,
            ease: "power2.inOut",
            snap: { textContent: 1 },
            onComplete: finishLoading,
        });
    };

    const finishLoading = () => {
        gsap.to(".loader p", {
            y: -20,
            opacity: 0,
            duration: 0.5,
            onComplete: () => {
                toggleLayout();
                animateNavItems();
            },
        });
    };

    const animateNavItems = () => {
        gsap.to(".nav-item p", {
            y: 0,
            duration: 1,
            ease: "power3.inOut",
            stagger: 0.075,
        });
    };

    const toggleLayout = () => {
        const items = document.querySelectorAll(".item");
        const state = Flip.getState(items);

        isCircularLayout ? setLinearLayout(items) : setCircularLayout(items);

        Flip.from(state, {
            duration: 1.5,
            ease: "power2.inOut",
            stagger: {
                amount: 0.3,
                from: "center",
            },
            scale: true,
            spin: true,
        });

        isCircularLayout = !isCircularLayout;
    };

    const setLinearLayout = (items) => {
        const totalItemsWidth = (items.length - 1) * 10 + items[0].offsetWidth;
        const startX = (container.offsetWidth - totalItemsWidth) / 2;

        gsap.set(items, {
            left: (index) => `${startX + index * 10}px`,
            top: "50%",
            y: "-50%",
            rotation: 0,
            scale: 1,
        });
    };

    const setCircularLayout = (items) => {
        const angleIncrement = (2 * Math.PI) / ITEMS_COUNT;
        const centerX = container.offsetWidth / 2;
        const centerY = container.offsetHeight / 2;

        gsap.set(items, {
            left: (index) => `${centerX + RADIUS * Math.cos(index * angleIncrement) - items[0].offsetWidth / 2}px`,
            top: (index) => `${centerY + RADIUS * Math.sin(index * angleIncrement) - items[0].offsetHeight / 2}px`,
            rotation: (index) => (index * angleIncrement * 180) / Math.PI,
            scale: 0.8,
            y: 0,
        });
    };

    const initGallery = () => {
        createItems();
        setInitialLinearLayout();
        gsap.to(".loader p", {
            y: 0,
            opacity: 1,
            duration: 0.5,
            ease: "power3.out",
            delay: 0.5,
            onComplete: animateCounter,
        });
    };

    initGallery();
});