// Highlight nav link on scroll
const sections = document.querySelectorAll('section');
const navLinks = document.querySelectorAll('nav ul li a');

window.addEventListener('scroll', () => {
  let current = '';
  sections.forEach(section => {
    const sectionTop = section.offsetTop - 80;
    if (pageYOffset >= sectionTop) {
      current = section.getAttribute('id');
    }
  });
  navLinks.forEach(link => {
    link.classList.remove('active');
    if (link.getAttribute('href') === '#' + current) {
      link.classList.add('active');
    }
  });
});

// Animate skill bars on scroll
const skillProgressBars = document.querySelectorAll('.skill-progress');
const skillsSection = document.getElementById('skills');
let skillsAnimated = false;

function animateSkills() {
  if (!skillsAnimated && window.scrollY + window.innerHeight > skillsSection.offsetTop + 100) {
    skillProgressBars.forEach((bar, i) => {
      const widths = ['95%', '90%', '85%'];
      bar.style.width = widths[i];
    });
    skillsAnimated = true;
  }
}
window.addEventListener('scroll', animateSkills);

// Contact form validation and submission
const contactForm = document.getElementById('contactForm');
contactForm.addEventListener('submit', e => {
  e.preventDefault();
  const name = contactForm.name.value.trim();
  const email = contactForm.email.value.trim();
  const message = contactForm.message.value.trim();

  if (!name || !email || !message) {
    alert('Mohon isi semua bidang dengan benar.');
    return;
  }
  // Simple email validation
  const emailPattern = /^[^ ]+@[^ ]+\.[a-z]{2,3}$/;
  if (!emailPattern.test(email)) {
    alert('Mohon masukkan email yang valid.');
    return;
  }
  alert('Terima kasih! Pesan Anda telah dikirim.');
  contactForm.reset();
});