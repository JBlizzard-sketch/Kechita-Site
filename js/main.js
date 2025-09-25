
document.addEventListener('DOMContentLoaded', function(){
  // Nav toggle
  const btn = document.getElementById('nav-toggle');
  const nav = document.getElementById('primary-nav');
  if(btn && nav){
    btn.addEventListener('click', function(){
      const expanded = btn.getAttribute('aria-expanded') === 'true';
      btn.setAttribute('aria-expanded', String(!expanded));
      if(nav.style.display === 'none' || getComputedStyle(nav).display === 'none'){
        nav.style.display = 'flex';
      } else {
        nav.style.display = 'none';
      }
    });
  }
  // Smooth scroll for anchor links
  document.querySelectorAll('a[href^="#"]').forEach(a=>{
    a.addEventListener('click', function(e){
      const href = this.getAttribute('href');
      if(href.length>1){ e.preventDefault(); document.querySelector(href)?.scrollIntoView({behavior:'smooth'}); }
    });
  });
  // Simple client-side validation for Netlify forms
  document.querySelectorAll('form[data-netlify]').forEach(form=>{
    form.addEventListener('submit', function(e){
      const name = form.querySelector('[name="name"]');
      const phone = form.querySelector('[name="phone"]');
      if(name && phone && (!name.value.trim() || !phone.value.trim())){
        e.preventDefault();
        alert('Please fill your name and phone number before submitting.');
      }
    });
  });
});
