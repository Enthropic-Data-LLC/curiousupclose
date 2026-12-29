// Picture menu on the 4th grade pages: tap a picture, see its activity. Without this script every activity just shows.
(()=>{const B=[...document.querySelectorAll(".pick button")],S=[...document.querySelectorAll(".pan")];if(!B.length||location.hash=="#all")return;
const show=(i,go)=>{S.forEach((s,j)=>{s.hidden=i!=j});B.forEach((b,j)=>b.setAttribute("aria-pressed",i==j));if(go)S[i].scrollIntoView({behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth",block:"start"})};
B.forEach((b,i)=>b.onclick=()=>show(i,1));show(0)})();
