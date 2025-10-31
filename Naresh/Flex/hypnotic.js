import { data } from "./data.js";

gsap.registerPlugin(ScrollTrigger);

const lenis = new Lenis();

function raf(time) {
    lenis.raf(time);
    requestAnimationFrame(raf);
}

requestAnimationFrame(raf);
lenis.on("scroll", ScrollTrigger.update);

const pinnedSection = document.querySelector(".pinned");
const progressBar = document.querySelector(".progress");
const images = gsap.utils.toArray(".img");

const pinnedHeight = window.innerHeight * 10;

function animateImageEntry(img) {
    const timeline = gsap.timeline();
    
    timeline.fromTo(img, {
        scale: 1.25,
        clipPath: "polygon(0% 100%, 100% 100%, 100% 100%, 0% 100%)",
        opacity: 0
    }, {
        scale: 1,
        clipPath: "polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)",
        opacity: 1,
        duration: 1,
        ease: "power2.inOut"
    })
    .fromTo(img.querySelector("img"), {
        filter: "contrast(2) brightness(10)"
    }, {
        filter: "contrast(1) brightness(1)",
        duration: 1,
        ease: "power2.inOut"
    }, 0);

    return timeline;
}

function animateImageExitForward(img) {
    return gsap.to(img, {
        scale: 0.5,
        opacity: 0,
        duration: 1,
        ease: "power2.inOut"
    });
}

function animateImageExitReverse(img) {
    const timeline = gsap.timeline();
    
    timeline.to(img, {
        scale: 1.25,
        clipPath: "polygon(0% 100%, 100% 100%, 100% 100%, 0% 100%)",
        duration: 1,
        ease: "power2.inOut"
    })
    .to(img.querySelector("img"), {
        filter: "contrast(2) brightness(10)",
        duration: 1,
        ease: "power2.inOut"
    }, 0);

    return timeline;
}

function updateInfoContent(index) {
    const infoItems = document.querySelectorAll(".info > div p");
    const link = document.querySelector(".info .link a");
    
    infoItems.forEach(item => item.innerHTML = "");
    link.innerHTML = "";
    
    if (!data[index]) return;
    
    const item = data[index];
    const contentArray = [item.title, item.tagline, item.year, item.tag];

    infoItems.forEach((element, i) => {
        if (i < 4 && contentArray[i]) {
            const letters = contentArray[i].split("");
            letters.forEach((letter, letterIndex) => {
                const span = document.createElement("span");
                span.textContent = letter;
                span.style.opacity = 0;
                element.appendChild(span);

                gsap.to(span, {
                    opacity: 1,
                    duration: 0.01,
                    delay: 0.03 * letterIndex,
                    ease: "power2.inOut"
                });
            });
        }
    });

    if (item.link) {
        link.setAttribute("href", item.link);
        const linkText = "Explore";
        linkText.split(" ").forEach((word, index) => {
            const span = document.createElement("span");
            span.textContent = word;
            span.style.opacity = 0;
            link.appendChild(span);

            gsap.to(span, {
                opacity: 1,
                duration: 0.01,
                delay: 0.03 * index,
                ease: "power2.inOut"
            });
        });
    }
}

updateInfoContent(0);
animateImageEntry(images[0]);

let lastCycle = 0;

ScrollTrigger.create({
    trigger: pinnedSection,
    start: "top top",
    end: `+=${pinnedHeight}`,
    pin: true,
    pinSpacing: true,
    scrub: 0.1,
    onUpdate: (self) => {
        const totalProgress = self.progress * 5;
        const currentCycle = Math.floor(totalProgress);
        const cycleProgress = (totalProgress % 1) * 100;

        if (currentCycle < images.length) {
            const currentImage = images[currentCycle];
            const scale = 1 - (0.25 * cycleProgress) / 100;
            gsap.to(currentImage, {
                scale,
                duration: 0.1,
                overwrite: "auto"
            });

            if (currentCycle !== lastCycle) {
                if (self.direction > 0) {
                    if (lastCycle < images.length) {
                        animateImageExitForward(images[lastCycle]);
                    }
                    if (currentCycle < images.length) {
                        animateImageEntry(images[currentCycle]);
                        gsap.delayedCall(0.5, () => updateInfoContent(currentCycle));
                    }
                } else {
                    if (currentCycle < images.length) {
                        animateImageEntry(images[currentCycle]);
                        gsap.delayedCall(0.5, () => updateInfoContent(currentCycle));
                    }
                    if (lastCycle < images.length) {
                        animateImageExitReverse(images[lastCycle]);
                    }
                }
                lastCycle = currentCycle;
            }

            const progressHeight = currentCycle < 4 ? cycleProgress : 
                                 self.direction > 0 ? 100 : cycleProgress;
            
            gsap.to(progressBar, {
                height: `${progressHeight}%`,
                duration: 0.1,
                overwrite: true
            });
        }
    }
});



