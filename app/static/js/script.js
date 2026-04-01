
document.addEventListener('DOMContentLoaded', function() {

    const slides = document.querySelectorAll('.slide'); 
    const indicators = document.querySelectorAll('.indicator'); 
    const prevBtn = document.querySelector('.prev'); 
    const nextBtn = document.querySelector('.next'); 
    let currentIndex = 0; 
    let slideInterval; 
    
    function showSlide(index) {
        if (index < 0) {
            index = slides.length - 1;
        } else if (index >= slides.length) {
            index = 0;
        }
        
        slides.forEach(slide => {
            slide.classList.remove('active');
        });
        
        indicators.forEach(indicator => {
            indicator.classList.remove('active');
        });
        
        slides[index].classList.add('active');
        indicators[index].classList.add('active');
        currentIndex = index;
    }
    
    function nextSlide() {
        showSlide(currentIndex + 1);
    }
    
    function prevSlide() {
        showSlide(currentIndex - 1);
    }
    
    function startAutoPlay() {
        slideInterval = setInterval(nextSlide, 3000); 
    }
    
    function stopAutoPlay() {
        clearInterval(slideInterval);
    }
    
    function initCarousel() {
        showSlide(0); 
        startAutoPlay(); 

        const banner = document.querySelector('.banner');
        banner.addEventListener('mouseenter', stopAutoPlay);
        banner.addEventListener('mouseleave', startAutoPlay);
        
        prevBtn.addEventListener('click', function() {
            stopAutoPlay();
            prevSlide();
            startAutoPlay();
        });
        
        nextBtn.addEventListener('click', function() {
            stopAutoPlay();
            nextSlide();
            startAutoPlay();
        });
        
        indicators.forEach((indicator, index) => {
            indicator.addEventListener('click', function() {
                stopAutoPlay();
                showSlide(index);
                startAutoPlay();
            });
        });
    }
    
    initCarousel();
});