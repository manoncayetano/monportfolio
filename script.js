const io=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add("show");io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll(".project,.service-card,.timeline-row,.about-grid,.section-title").forEach(e=>{e.classList.add("reveal");io.observe(e)});
