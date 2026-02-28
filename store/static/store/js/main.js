/**
 * Maicha — Main JavaScript
 * Handles: navbar, scroll animations, mobile menu, messages, cart
 */

document.addEventListener('DOMContentLoaded', () => {

  // ─── Navbar Scroll Effect ──────────────────────────────────────
  const navbar = document.querySelector('.navbar');
  if (navbar) {
    window.addEventListener('scroll', () => {
      navbar.classList.toggle('scrolled', window.scrollY > 30);
    });
  }

  // ─── Hamburger / Mobile Menu ───────────────────────────────────
  const hamburger = document.querySelector('.hamburger');
  const mobileMenu = document.querySelector('.navbar-mobile');
  if (hamburger && mobileMenu) {
    hamburger.addEventListener('click', () => {
      hamburger.classList.toggle('active');
      mobileMenu.classList.toggle('open');
    });
    // Close on outside click
    document.addEventListener('click', (e) => {
      if (!hamburger.contains(e.target) && !mobileMenu.contains(e.target)) {
        hamburger.classList.remove('active');
        mobileMenu.classList.remove('open');
      }
    });
  }

  // ─── Scroll Reveal Animations ─────────────────────────────────
  const fadeEls = document.querySelectorAll('.fade-up');
  if (fadeEls.length > 0) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry, i) => {
        if (entry.isIntersecting) {
          // Stagger children
          setTimeout(() => {
            entry.target.classList.add('visible');
          }, 80 * (entry.target.dataset.delay || 0));
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });

    fadeEls.forEach((el, index) => {
      el.dataset.delay = index % 4; // Group stagger
      observer.observe(el);
    });
  }

  // ─── Auto-dismiss Flash Messages ─────────────────────────────
  const toasts = document.querySelectorAll('.message-toast');
  toasts.forEach((toast) => {
    setTimeout(() => {
      toast.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
      toast.style.opacity = '0';
      toast.style.transform = 'translateX(60px)';
      setTimeout(() => toast.remove(), 500);
    }, 4500);
  });

  // ─── Active Nav Link Highlighting ────────────────────────────
  const currentPath = window.location.pathname;
  document.querySelectorAll('.navbar-links a').forEach(link => {
    if (link.getAttribute('href') === currentPath) {
      link.classList.add('active');
    }
  });

  // ─── Newsletter Form ──────────────────────────────────────────
  const newsletterForm = document.querySelector('.newsletter-form');
  if (newsletterForm) {
    newsletterForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const input = newsletterForm.querySelector('input');
      const btn = newsletterForm.querySelector('button');
      if (!input.value) return;
      btn.textContent = '✓ Subscribed!';
      btn.style.background = '#4E7A52';
      btn.disabled = true;
      input.value = '';
      setTimeout(() => {
        btn.textContent = 'Subscribe';
        btn.style.background = '';
        btn.disabled = false;
      }, 3500);
    });
  }

  // ─── Add to Cart Button ───────────────────────────────────────
  document.querySelectorAll('.btn-cart-overlay, .btn-add-cart').forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      const originalText = btn.textContent;
      btn.textContent = '✓ Added!';
      btn.style.background = '#4E7A52';
      setTimeout(() => {
        btn.textContent = originalText;
        btn.style.background = '';
      }, 1800);
      // Update cart badge
      const badge = document.querySelector('.cart-badge');
      if (badge) {
        const count = parseInt(badge.textContent || '0') + 1;
        badge.textContent = count;
        badge.style.transform = 'scale(1.3)';
        setTimeout(() => badge.style.transform = '', 300);
      }
    });
  });

  // ─── OTP Auto-format ─────────────────────────────────────────
  const otpInput = document.querySelector('.otp-input');
  if (otpInput) {
    otpInput.addEventListener('input', () => {
      otpInput.value = otpInput.value.replace(/\D/g, '').slice(0, 6);
    });
  }

  // ─── Product Category Filter ──────────────────────────────────
  const filterBtns = document.querySelectorAll('.filter-btn');
  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const cat = btn.dataset.category;
      filterBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      document.querySelectorAll('.category-section').forEach(section => {
        if (cat === 'all' || section.dataset.category === cat) {
          section.style.display = '';
        } else {
          section.style.display = 'none';
        }
      });
    });
  });

  // ─── Password Toggle ──────────────────────────────────────────
  document.querySelectorAll('[data-toggle-pw]').forEach(btn => {
    const target = document.getElementById(btn.dataset.togglePw);
    if (!target) return;
    btn.addEventListener('click', () => {
      const isText = target.type === 'text';
      target.type = isText ? 'password' : 'text';
      btn.textContent = isText ? '👁' : '🙈';
    });
  });

  // ─── Marquee duplicate for seamless loop ─────────────────────
  const marqueeInner = document.querySelector('.marquee-inner');
  if (marqueeInner) {
    marqueeInner.innerHTML += marqueeInner.innerHTML;
  }

  // ─── Collection card click → products with filter ──────────────
  document.querySelectorAll('.collection-card').forEach(card => {
    card.addEventListener('click', () => {
      const cat = card.dataset.category;
      if (cat) window.location.href = `/products/?category=${cat}`;
    });
  });

});
