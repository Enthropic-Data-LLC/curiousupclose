// Worksheet maker: every problem is made here in the browser. Nothing is sent anywhere or saved.
(()=>{
const $=s=>document.querySelector(s),{floor,min,max}=Math,F=$("#ws-pick"),DEF={d:"3",r:"none",c:"4",h:"seven"},OK={d:["2","3","4"],r:["none","some","all"],c:["4","6","9"],h:["bite","seven","none"]};
let num=0;
// the same sheet number and choices always give the same sheet
const rng=a=>()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const opts=()=>Object.fromEntries(Object.keys(DEF).map(k=>[k,F.elements[k].value]));
function problems(o,seed){
  const R=rng(seed*31+Number(o.d)*7+OK.r.indexOf(o.r)),lo=[0,0,20,100,1000][o.d],hi=[0,0,99,999,9999][o.d],P=[],used=new Set;let bag=[];
  const pick=()=>{if(!bag.length)bag=[3,4,5,6,7,8,9].concat(o.d=="2"?[2]:[]).sort((a,b)=>a-b).map(x=>[R(),x]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);return bag.pop()};
  const left=[...Array(+o.c)].map((_,i)=>o.r=="all"||o.r=="some"&&i%2==1).map(x=>[R(),x]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);
  while(P.length<+o.c){
    const d=pick(),rem=left[P.length]?1+floor(R()*(d-1)):0,a=max(11,Math.ceil((lo-rem)/d)),b=floor((hi-rem)/d);if(b<a)continue;
    const q=a+floor(R()*(b-a+1)),n=q*d+rem;if(used.has(n+"/"+d))continue;used.add(n+"/"+d);P.push({n,d,q,r:rem});
  }
  return P;
}
// easy bites: tens one at a time while there are only a few, then thousands, hundreds, tens and ones
function bites(q){if(q<40)return[...Array(floor(q/10)).fill(10),...(q%10?[q%10]:[])];return[1000,100,10,1].map(p=>floor(q/p)%10*p).filter(x=>x)}
const com=x=>x.toLocaleString("en-US"),NS="http://www.w3.org/2000/svg";
function draw(p,i,o,key,H){
  const s=document.createElementNS(NS,"svg"),add=(t,a,x)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(x!=null)e.textContent=x;s.append(e)},T=(x,y,t,c)=>add("text",{x,y,class:c},t),L=(a,b,c,d)=>add("line",{x1:a,y1:b,x2:c,y2:d,class:"w1"});
  s.setAttribute("viewBox","0 0 240 "+H);s.setAttribute("role","img");s.setAttribute("aria-label",key?`Answer ${i+1}: ${p.n} divided by ${p.d} is ${p.q}${p.r?", with "+p.r+" left over":""}`:`Problem ${i+1}: ${p.n} divided by ${p.d}`);
  T(2,15,i+1+".","wn");
  const B=bites(p.q),R=150,w=String(p.n).length*12.2+(p.n>999?4:0),x0=R-19-w,seven=key||o.h!="none";
  if(!seven){T(120,34,`${com(p.n)} ÷ ${p.d} =`,"wb wm");return s}
  T(x0-9,32,p.d,"wb we");T(R-9,32,com(p.n),"wb we");add("path",{d:`M${x0-3} 38Q${x0+4} 25 ${x0-3} 12H${R}V${key?min(H-4,46+34*B.length):H-34}`,class:"w7"});
  const k=key?B.length:o.h=="bite"?1:0,g=min(17,(H-46)/(2*B.length));let y=32,left=p.n;
  for(let j=0;j<k;j++){const m=B[j]*p.d;y+=g;left-=m;T(R-9,y,"−"+com(m),"ws we wg");T(R+9,y,`${com(B[j])} × ${p.d}`,"ws");L(x0-2,y+3.2,R-6,y+3.2);y+=g;T(R-9,y,com(left),"ws we")}
  if(key){L(R+8,y-g+4.6,R+66,y-g+4.6);T(R+9,y+3.4,com(p.q)+(p.r?" R"+p.r:""),"wa")}else{T(6,H-8,"Answer:","wl");L(60,H-7,R+66,H-7)}
  return s;
}
function show(){
  const o=opts(),P=problems(o,num),H={4:290,6:182,9:272}[o.c];
  for(const [id,key] of [["#ws-q",false],["#ws-a",true]]){const b=$(id);b.className="wgrid n"+o.c;b.replaceChildren(...P.map((p,i)=>draw(p,i,o,key,H)))}
  document.querySelectorAll(".wno").forEach(e=>e.textContent=num);
  history.replaceState(null,"",`#${o.d}-${o.r}-${o.c}-${o.h}-${num}`);
}
const fresh=()=>{let n;do n=1000+floor(Math.random()*9000);while(n==num);num=n;show()};
function read(){const a=location.hash.slice(1).split("-");if(a.length!=5||!Object.keys(DEF).every((k,i)=>OK[k].includes(a[i]))||!/^[1-9]\d{3}$/.test(a[4]))return false;Object.keys(DEF).forEach((k,i)=>F.elements[k].value=a[i]);num=+a[4];show();return true}
F.addEventListener("change",show);F.addEventListener("submit",e=>e.preventDefault());$("#ws-new").addEventListener("click",fresh);$("#ws-print").addEventListener("click",()=>window.print());addEventListener("hashchange",read);
if(!read()){for(const k in DEF)F.elements[k].value=DEF[k];fresh()}
})();
