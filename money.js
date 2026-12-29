// The slider on /interest: $100 with compound and with plain interest. No Python needed, nothing sent or saved.
(()=>{const $=i=>document.getElementById(i),box=$("grow");if(!box)return;
const N="http://www.w3.org/2000/svg",X=y=>50+y*6,Y=m=>204-m*.0158,usd=(n,c=0)=>n.toLocaleString("en-US",{style:"currency",currency:"USD",minimumFractionDigits:c,maximumFractionDigits:c});
const el=(t,a,s)=>{const e=document.createElementNS(N,t);for(const k in a)e.setAttribute(k,a[k]);if(s!=null)e.textContent=s;g.append(e);return e};
const g=$("graph"),line=f=>{let d="";for(let y=0;y<=50;y++)d+=(y?"L":"M")+X(y)+" "+Y(f(y)).toFixed(1);return d};
for(const m of [0,4000,8000,12000]){el("path",{d:`M50 ${Y(m)}H350`,class:m?"gl":"ax"});el("text",{x:44,y:Y(m)+4,class:"tk e"},usd(m))}
for(let y=0;y<=50;y+=10)el("text",{x:X(y),y:221,class:"tk m"},y||"start");el("text",{x:200,y:236,class:"tk m"},"years");
const pl=el("path",{class:"lp"}),co=el("path",{class:"lc"}),d2=el("circle",{r:4.5,class:"dp"}),d1=el("circle",{r:6.5,class:"dc"});
function draw(){
  const r=+$("rate").value,t=+$("years").value,c=y=>100*(1+r/100)**y,p=y=>100+r*y;
  co.setAttribute("d",line(c));pl.setAttribute("d",line(p));for(const [e,f] of [[d1,c],[d2,p]]){e.setAttribute("cx",X(t));e.setAttribute("cy",Y(f(t)).toFixed(1))}
  $("rv").textContent=r+"%";$("yv").textContent=t+(t==1?" year":" years");$("cv").textContent=usd(c(t));$("pv").textContent=usd(p(t));
  $("dv").textContent=r?`Doubling trick: 72 ÷ ${r} = about ${+(72/r).toFixed(1)} years to double. The exact answer is ${(Math.log(2)/Math.log(1+r/100)).toFixed(1)}.`:"At 0%, it never doubles. It just sits there.";
  $("rate").setAttribute("aria-valuetext",`${r} percent: ${usd(c(t))} after ${t} years`);$("years").setAttribute("aria-valuetext",`${t} years: ${usd(c(t))}`);
}
$("rate").oninput=$("years").oninput=draw;$("again").onclick=()=>{$("rate").value=7;$("years").value=50;draw()};box.hidden=false;draw()})();
