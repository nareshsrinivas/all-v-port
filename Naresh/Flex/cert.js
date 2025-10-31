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

function scrollTrigger() {
    const lenis = new Lenis()

function raf(time) {
  lenis.raf(time)
  requestAnimationFrame(raf)
}

requestAnimationFrame(raf)

document.querySelectorAll(".elem").forEach(elem => {
    let image = elem.querySelector("img")
    let tl = gsap.timeline()

    let xTransform = gsap.utils.random(-100, 100);

    tl 
        .set(image, {
            transformOrigin: `${xTransform < 0 ? 0 : '100%'}`,
        }, "start")
        .to(image,{
            scale: 0,
            ease:"none",
            scrollTrigger: {
                trigger: image,
                start: "top top",
                end:"bottom top",
                scrub: true
            }
        }, "start")
        .to(elem, {
            xPercent: xTransform,
            ease: "none",
            scrollTrigger: {
                trigger: image,
                start: "top bottom",
                end: "bottom top",
                scrub: true
            }
        })
})

}

function Gallery () {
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
 
}

revealToSpan();
loaderAnimation();
scrollTrigger();
Gallery();