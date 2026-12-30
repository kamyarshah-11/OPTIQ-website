'use strict';
const meeting = document.querySelector('#meeting');
const meetingLink = document.querySelector('[data-meeting]');
meetingLink?.addEventListener('click', event => {
  if (!meeting?.showModal) return;
  event.preventDefault();
  meeting.showModal();
});
document.querySelector('[data-close]')?.addEventListener('click', () => meeting.close());
document.querySelector('#meeting-form')?.addEventListener('submit', event => {
  event.preventDefault();
  const data = new FormData(event.currentTarget);
  const subject = 'درخواست جلسه معرفی OPTIQ';
  const body = 'نام: ' + data.get('name') + '\n\n' + data.get('message');
  window.location.href = 'mailto:?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
  meeting.close();
});
if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.08 });
  document.querySelectorAll('.section-head, .card, .statement, .flow').forEach(element => {
    element.classList.add('reveal-ready');
    observer.observe(element);
  });
}
