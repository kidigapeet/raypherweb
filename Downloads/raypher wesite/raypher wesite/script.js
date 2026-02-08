// Smooth scrolling for navigation links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
            // Close mobile menu if open
            document.querySelector('.nav-links')?.classList.remove('active');
            document.querySelector('.mobile-menu-toggle')?.classList.remove('active');
        }
    });
});

// Mobile menu toggle
const mobileMenuToggle = document.querySelector('.mobile-menu-toggle');
const navLinks = document.querySelector('.nav-links');

if (mobileMenuToggle) {
    mobileMenuToggle.addEventListener('click', () => {
        mobileMenuToggle.classList.toggle('active');
        navLinks.classList.toggle('active');
    });
}

// Close mobile menu when clicking outside
document.addEventListener('click', (e) => {
    if (navLinks?.classList.contains('active') && 
        !e.target.closest('.nav-links') && 
        !e.target.closest('.mobile-menu-toggle')) {
        navLinks.classList.remove('active');
        mobileMenuToggle?.classList.remove('active');
    }
});

// Wait for DOM to be fully loaded
document.addEventListener('DOMContentLoaded', function() {
    console.log('FAQ script loaded');
    
    // FAQ accordion functionality
    const faqQuestions = document.querySelectorAll('.faq-question');
    console.log('Found FAQ questions:', faqQuestions.length);
    
    faqQuestions.forEach(question => {
        question.addEventListener('click', function() {
            console.log('FAQ clicked');
            const faqItem = this.parentElement;
            
            // Close all other FAQ items
            document.querySelectorAll('.faq-item').forEach(item => {
                if (item !== faqItem) {
                    item.classList.remove('active');
                }
            });
            
            // Toggle current item
            faqItem.classList.toggle('active');
            console.log('FAQ item active:', faqItem.classList.contains('active'));
        });
    });
});

// Navbar background on scroll
const navbar = document.querySelector('.navbar');
window.addEventListener('scroll', () => {
    if (window.scrollY > 50) {
        navbar.style.background = 'rgba(15, 15, 15, 0.95)';
    } else {
        navbar.style.background = 'rgba(15, 15, 15, 0.8)';
    }
});

// Intersection Observer for fade-in animations
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -100px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe all stage cards
document.querySelectorAll('.stage-card, .problem-card, .tech-card, .how-step').forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(30px)';
    el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(el);
});

// Waitlist form submission
const waitlistForm = document.querySelector('.waitlist-form');
if (waitlistForm) {
    // Netlify Forms handles submission automatically
    // No need for preventDefault since we want the form to submit
}

// CTA button clicks
document.querySelectorAll('.cta-button, .primary-button').forEach(button => {
    button.addEventListener('click', () => {
        const ctaSection = document.querySelector('#contact');
        if (ctaSection) {
            ctaSection.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Watch Demo button
document.querySelector('.secondary-button')?.addEventListener('click', () => {
    alert('Demo video coming soon! Join the waitlist to be notified when it\'s ready.');
});

// Parallax effect for hero visual
window.addEventListener('scroll', () => {
    const heroVisual = document.querySelector('.hero-visual');
    if (heroVisual) {
        const scrolled = window.pageYOffset;
        heroVisual.style.transform = `translate(-50%, -50%) scale(${1 + scrolled * 0.0005})`;
        heroVisual.style.opacity = 1 - scrolled * 0.002;
    }
});

// Add pulse animation to trust indicators on scroll
const trustIndicators = document.querySelector('.trust-indicators');
if (trustIndicators) {
    const trustObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.querySelectorAll('.trust-item').forEach((item, index) => {
                    setTimeout(() => {
                        item.style.animation = 'fadeInUp 0.6s ease forwards';
                    }, index * 100);
                });
            }
        });
    }, { threshold: 0.5 });
    
    trustObserver.observe(trustIndicators);
}

// Counter animation for trust numbers
function animateCounter(element, target) {
    const duration = 2000;
    const start = 0;
    const increment = target / (duration / 16);
    let current = start;
    
    const timer = setInterval(() => {
        current += increment;
        if (current >= target) {
            element.textContent = target + (target >= 1000000 ? 'M+' : target === 0 ? '' : '%');
            clearInterval(timer);
        } else {
            if (target >= 1000000) {
                element.textContent = Math.floor(current / 1000000) + 'M+';
            } else if (target < 1) {
                element.textContent = (current * 100).toFixed(2) + '%';
            } else {
                element.textContent = Math.floor(current);
            }
        }
    }, 16);
}

// Trigger counter animations when trust indicators are visible
const trustNumbers = document.querySelectorAll('.trust-number');
const counterObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting && !entry.target.dataset.counted) {
            entry.target.dataset.counted = 'true';
            const text = entry.target.textContent;
            if (text === '10M+') {
                animateCounter(entry.target, 10000000);
            } else if (text === '99.99%') {
                animateCounter(entry.target, 0.9999);
            } else if (text === '0') {
                entry.target.textContent = '0';
            }
        }
    });
}, { threshold: 0.5 });

trustNumbers.forEach(num => counterObserver.observe(num));

// Mobile menu toggle (for future implementation)
const mobileMenuToggle = () => {
    const navLinks = document.querySelector('.nav-links');
    // This is a placeholder for mobile menu functionality
    // Will be implemented when adding hamburger menu icon
};

// Add active state to navigation on scroll
const sections = document.querySelectorAll('section[id]');
const navItems = document.querySelectorAll('.nav-links a');

window.addEventListener('scroll', () => {
    let current = '';
    sections.forEach(section => {
        const sectionTop = section.offsetTop;
        const sectionHeight = section.clientHeight;
        if (window.pageYOffset >= (sectionTop - 200)) {
            current = section.getAttribute('id');
        }
    });

    navItems.forEach(item => {
        item.classList.remove('active');
        if (item.getAttribute('href') === `#${current}`) {
            item.classList.add('active');
        }
    });
});

// Add CSS for fadeInUp animation
const style = document.createElement('style');
style.textContent = `
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .nav-links a.active {
        color: var(--primary-red);
    }
`;
document.head.appendChild(style);

// Easter egg: Konami code
let konamiCode = [];
const konamiSequence = ['ArrowUp', 'ArrowUp', 'ArrowDown', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'ArrowLeft', 'ArrowRight', 'b', 'a'];

document.addEventListener('keydown', (e) => {
    konamiCode.push(e.key);
    konamiCode = konamiCode.slice(-10);
    
    if (konamiCode.join('') === konamiSequence.join('')) {
        document.body.style.animation = 'rainbow 2s linear infinite';
        setTimeout(() => {
            document.body.style.animation = '';
        }, 5000);
    }
});

const rainbowStyle = document.createElement('style');
rainbowStyle.textContent = `
    @keyframes rainbow {
        0% { filter: hue-rotate(0deg); }
        100% { filter: hue-rotate(360deg); }
    }
`;
document.head.appendChild(rainbowStyle);

console.log('%c🛡️ Raypher Security', 'color: #DC2626; font-size: 24px; font-weight: bold;');
console.log('%cSilicon-level protection for the digital age', 'color: #A3A3A3; font-size: 14px;');
console.log('%cInterested in joining our team? Contact us at careers@raypher.com', 'color: #FCA5A5; font-size: 12px;');
