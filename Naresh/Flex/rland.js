document.addEventListener("DOMContentLoaded", () => {
    initializeTextAnimation();
    initializeEyeTracking();
});

const initializeTextAnimation = () => {
    try {
        const textElements = document.querySelectorAll('.text');
        
        if (!textElements.length) {
            console.warn('No text elements found with class "text"');
            return;
        }

        textElements.forEach(element => {
            const text = element.textContent.trim();
            element.textContent = '';

            const wrapper = document.createElement('div');
            wrapper.className = 'text-wrapper';

            const createTextContainer = () => {
                const container = document.createElement('div');
                container.className = 'text-container';
                
                [...text].forEach(letter => {
                    const span = document.createElement('span');
                    span.className = 'letter';
                    span.textContent = letter.trim() === '' ? '\u00A0' : letter;
                    container.appendChild(span);
                });
                
                return container;
            };

            wrapper.appendChild(createTextContainer());
            wrapper.appendChild(createTextContainer());
            element.appendChild(wrapper);

            element.addEventListener('mouseenter', () => {
                TweenMax.to(wrapper, 0.3, {
                    y: '-15%',
                    ease: Power2.easeInOut
                });
            });

            element.addEventListener('mouseleave', () => {
                TweenMax.to(wrapper, 0.3, {
                    y: '20%',
                    ease: Power2.easeInOut
                });
            });
        });
    } catch (error) {
        console.error('Error in text animation:', error);
    }
};

const initializeEyeTracking = () => {
    try {
        const leftEyeInner = document.querySelector('#left-eye .eye-inner');
        const rightEyeInner = document.querySelector('#right-eye .eye-inner');
        
        if (!leftEyeInner || !rightEyeInner) {
            console.warn('Eye elements not found');
            return;
        }

        const maxEyeMovement = 20; 

        document.addEventListener('mousemove', (e) => {
            const mouseX = e.clientX;
            const mouseY = e.clientY;
            
            const leftEyeRect = document.querySelector('#left-eye .eye-outer').getBoundingClientRect();
            const rightEyeRect = document.querySelector('#right-eye .eye-outer').getBoundingClientRect();
            
            const moveEye = (eyeRect) => {
                const eyeCenterX = eyeRect.left + (eyeRect.width / 2);
                const eyeCenterY = eyeRect.top + (eyeRect.height / 2);
                
                const angle = Math.atan2(mouseY - eyeCenterY, mouseX - eyeCenterX);
                
                const moveX = Math.cos(angle) * maxEyeMovement;
                const moveY = Math.sin(angle) * maxEyeMovement;
                
                return { x: moveX, y: moveY };
            };

            const leftEyeMove = moveEye(leftEyeRect);
            const rightEyeMove = moveEye(rightEyeRect);

            TweenMax.to(leftEyeInner, 0.3, {
                x: leftEyeMove.x,
                y: leftEyeMove.y,
                ease: Power2.easeOut
            });

            TweenMax.to(rightEyeInner, 0.3, {
                x: rightEyeMove.x,
                y: rightEyeMove.y,
                ease: Power2.easeOut
            });
        });
    } catch (error) {
        console.error('Error in eye tracking:', error);
    }
};