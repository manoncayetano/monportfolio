const observer=new IntersectionObserver((entries)=>{entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add("visible");observer.unobserve(e.target)}})},{threshold:.12});
document.querySelectorAll(".reveal").forEach(el=>observer.observe(el));
const menu=document.querySelector(".menu-toggle"),nav=document.querySelector(".main-nav");
if(menu&&nav){menu.addEventListener("click",()=>{const open=document.body.classList.toggle("menu-open");if(open){nav.style.display="flex";nav.style.position="fixed";nav.style.inset="82px 0 0";nav.style.background="var(--bg)";nav.style.flexDirection="column";nav.style.padding="7rem 6vw";nav.style.fontSize="2rem";nav.style.gap="1.5rem";nav.style.zIndex="19"}else nav.removeAttribute("style")})}
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener("click",()=>{document.body.classList.remove("menu-open");if(nav)nav.removeAttribute("style")}));
