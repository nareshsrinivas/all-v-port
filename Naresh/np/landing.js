const videoUrls = [
    'particlejs.mp4',
    'https://sample-videos.com/video123/mp4/720/big_buck_bunny_720p_2mb.mp4',
    'https://sample-videos.com/video123/mp4/720/big_buck_bunny_720p_3mb.mp4',
    // Add more video URLs
];

const projectTitles = [
    "Cinematic Nature Documentary",
    "Urban Lifestyle Campaign",
    "Product Launch Video",
    "Corporate Brand Story",
    "Travel Adventure Series",
    "Tech Product Showcase",
    "Fashion Collection Film",
    "Event Highlights",
    "Aerial Cinematography",
    "Sports Documentary"
];

const descriptions = [
    "A breathtaking journey through Earth's most stunning landscapes.",
    "Modern city life captured through a creative lens.",
    "Innovative product presentation with dynamic visuals.",
    "Storytelling that captures the essence of brand values.",
    "Exploring hidden gems and cultural treasures.",
    "Sleek and modern tech presentation.",
    "Artistic interpretation of latest fashion trends.",
    "Capturing the energy and excitement of live events.",
    "Bird's eye view of spectacular locations.",
    "Following athletes' journeys to excellence."
];

function createVideoCard(data, index) {
    const card = document.createElement('div');
    card.className = 'video-card';
    card.style.animation = `fadeInUp 0.8s ease forwards ${index * 0.2}s`;
    
    card.innerHTML = `
        <div class="video-container">
            <video poster="/api/placeholder/400/320" loop muted playsinline>
                <source src="${data.videoUrl}" type="video/mp4">
            </video>
            <div class="play-overlay"></div>
        </div>
        <div class="video-info">
            <h3 class="video-title">${data.title}</h3>
            <p class="video-description">${data.description}</p>
        </div>
    `;

    const video = card.querySelector('video');
    
    // Enhanced hover interaction
    card.addEventListener('mouseenter', () => {
        video.play().catch(err => console.log("Video play on hover failed:", err));
    });
    
    card.addEventListener('mouseleave', () => {
        video.pause();
        video.currentTime = 0;
    });
    
    // Modal interaction
    card.addEventListener('click', () => openModal(data.videoUrl, data.title));

    return card;
}

// Enhanced modal functionality
const modal = document.getElementById('videoModal');
const modalVideo = modal.querySelector('.modal-video');
const loadingOverlay = modal.querySelector('.loading-overlay');

function openModal(videoUrl, title) {
    modal.classList.add('active');
    loadingOverlay.classList.add('active');
    modalVideo.src = videoUrl;
    document.body.style.overflow = 'hidden';

    modalVideo.addEventListener('loadeddata', () => {
        loadingOverlay.classList.remove('active');
        modalVideo.play().catch(err => console.log("Modal video play failed:", err));
    });
}

function closeModal() {
    modal.classList.remove('active');
    modalVideo.pause();
    modalVideo.src = '';
    document.body.style.overflow = '';
}

// Close modal when clicking outside
modal.addEventListener('click', (e) => {
    if (e.target === modal) closeModal();
});

// Close modal with Escape key
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && modal.classList.contains('active')) closeModal();
});

// Generate video cards
const videoGrid = document.querySelector('.video-grid');
for (let i = 0; i < 10; i++) {
    const sampleData = {
        title: projectTitles[i],
        description: descriptions[i],
        videoUrl: videoUrls[i % videoUrls.length] || '/api/placeholder/400/320'
    };
    videoGrid.appendChild(createVideoCard(sampleData, i));
}

// Preload videos for smoother playback
function preloadVideos() {
    videoUrls.forEach(url => {
        const video = document.createElement('video');
        video.preload = 'auto';
        video.src = url;
    });
}

// Call preload function when page loads
window.addEventListener('load', preloadVideos);




// JavaScript Part - Save as eye-tracking.js
const initializeEyeTracking = () => {
    document.addEventListener("DOMContentLoaded", () => {
        initializeTextAnimation();
        initializeEyeMovement();
    });

    const initializeTextAnimation = () => {
        try {
            const textElements = document.querySelectorAll('.eye-tracking-container .text');
            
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
                    TweenMax.to(wrapper, 0.4, {
                        y: '-15',
                        ease: Power2.easeInOut
                    });
                });

                element.addEventListener('mouseleave', () => {
                    TweenMax.to(wrapper, 0.3, {
                        y: '15%',
                        ease: Power2.easeInOut
                    });
                });
            });
        } catch (error) {
            console.error('Error in text animation:', error);
        }
    };

    const initializeEyeMovement = () => {
        try {
            const leftEyeInner = document.querySelector('.eye-tracking-container #left-eye .eye-inner');
            const rightEyeInner = document.querySelector('.eye-tracking-container #right-eye .eye-inner');
            
            if (!leftEyeInner || !rightEyeInner) {
                console.warn('Eye elements not found');
                return;
            }

            const maxEyeMovement = 20;

            document.addEventListener('mousemove', (e) => {
                const mouseX = e.clientX;
                const mouseY = e.clientY;
                
                const leftEyeRect = document.querySelector('.eye-tracking-container #left-eye .eye-outer').getBoundingClientRect();
                const rightEyeRect = document.querySelector('.eye-tracking-container #right-eye .eye-outer').getBoundingClientRect();
                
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
};

// Initialize the eye tracking functionality
initializeEyeTracking();


document.addEventListener("DOMContentLoaded", function () {
    const text = "<..Sharing Snippets of My Works.... / >";
    const titleElement = document.querySelector(".section-title");

    let index = 0;

    function typeWriter() {
      if (index < text.length) {
        titleElement.innerHTML += text.charAt(index);
        index++;
        setTimeout(typeWriter, 150); // Adjust the speed of typing
      }
    }

    typeWriter();
  });