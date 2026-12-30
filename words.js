// The word hunt: a crossword and a word find. Nothing is saved or sent.
(()=>{const D=JSON.parse(document.getElementById("wd").textContent),$=(q,e=document)=>e.querySelector(q),$$=(q,e=document)=>[...e.querySelectorAll(q)],mk=(t,c)=>{const e=document.createElement(t);if(c)e.className=c;return e};
{ // crossword
const R=$("#cw"),X=$(".xw",R),N=$(".wn",R),C={},W=D.cross,at=(w,i)=>w.d?[w.x,w.y+i]:[w.x+i,w.y],cells=w=>[...w.w].map((_,i)=>C[at(w,i)]);let cur=W[0];X.style.gridTemplateColumns=`repeat(${D.w},minmax(0,1fr))`;
for(let y=0;y<D.h;y++)for(let x=0;x<D.w;x++){const c=mk("span","cl"),w=W.filter(w=>[...w.w].some((_,i)=>at(w,i)+""==x+","+y));X.append(c);if(!w.length)continue;c.classList.add("on");const n=W.find(w=>w.x==x&&w.y==y);if(n){const s=mk("i");s.textContent=n.n;c.append(s)}
 const f=mk("input");f.autocomplete="off";f.autocapitalize="characters";f.spellcheck=false;f.inputMode="text";f.setAttribute("aria-label",`Row ${y+1}, column ${x+1}`);c.append(f);C[[x,y]]=f;f.w=w;f.xy=[x,y];
 f.onpointerdown=()=>{if(document.activeElement==f&&w[1])pick(w[w.indexOf(cur)?0:1])};f.onfocus=()=>{if(!w.includes(cur))pick(w[0]);f.select()};
 f.oninput=()=>{f.value=f.value.replace(/[^a-z]/gi,"").slice(-1).toUpperCase();const L=cells(cur),i=L.indexOf(f);if(f.value&&L[i+1])L[i+1].focus();look()};
 f.onkeydown=e=>{const L=cells(cur),i=L.indexOf(f),K={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.key];if(e.key=="Backspace"&&!f.value&&i>0){L[i-1].value="";L[i-1].focus();look();e.preventDefault()}else if(K){const g=C[[x+K[0],y+K[1]]];if(g){const v=g.w.find(q=>!!q.d==!!K[1]);if(v)pick(v);g.focus()}e.preventDefault()}}}
const right=w=>cells(w).every((f,i)=>f.value==w.w[i]);
function pick(w){cur=w;Object.values(C).forEach(f=>f.parentNode.classList.toggle("now",cells(w).includes(f)));$$(".clues button",R).forEach(b=>b.setAttribute("aria-pressed",b.dataset.w==w.w))}
function look(){Object.values(C).forEach(f=>f.parentNode.classList.toggle("ok",f.w.some(right)));$$(".clues button",R).forEach(b=>b.classList.toggle("ok",right(W.find(w=>w.w==b.dataset.w))));const k=W.filter(right).length;N.textContent=k==W.length?"You did it! All "+k+" words.":right(cur)?"Yes! "+cur.w:cells(cur).every(f=>f.value)?"Not yet. Check the bulbs’ signs.":""}
$$(".clues button",R).forEach(b=>b.onclick=()=>{pick(W.find(w=>w.w==b.dataset.w));const L=cells(cur);(L.find((f,i)=>f.value!=cur.w[i])||L[0]).focus()});
$(".hint",R).onclick=()=>{if(right(cur))pick(W.find(w=>!right(w))||cur);const L=cells(cur),i=L.findIndex((f,i)=>f.value!=cur.w[i]);if(i>=0)L[i].value=cur.w[i];look()};
$(".over",R).onclick=()=>{Object.values(C).forEach(f=>f.value="");pick(W[0]);look()};pick(W[0])}
{ // word find
const R=$("#wf"),X=$(".ws",R),N=$(".wn",R),n=D.rows.length,B=[],F=new Set();let a=null,down=null;X.style.gridTemplateColumns=`repeat(${n},minmax(0,1fr))`;
const span=(p,q)=>{const[x,y]=p.xy,[u,v]=q.xy;if(x!=u&&y!=v)return null;const L=Math.max(Math.abs(u-x),Math.abs(v-y));return Array.from({length:L+1},(_,i)=>B[(y+Math.sign(v-y)*i)*n+x+Math.sign(u-x)*i])};
const clear=()=>{a=null;B.forEach(b=>b.classList.remove("st","hi"))},mark=w=>{F.add(w.w);for(let i=0;i<w.w.length;i++)B[(w.y+(w.d?i:0))*n+w.x+(w.d?0:i)].classList.add("ok");const l=$(`.got [data-w="${w.w}"]`,R);l.classList.add("ok");$("b",l).textContent=w.w;N.textContent=F.size==D.find.length?"You found them all!":"Yes! "+w.w};
const go=(p,q)=>{const L=span(p,q),s=L&&L.map(b=>b.textContent).join(""),w=L&&D.find.find(w=>w.w==s||w.w==[...s].reverse().join(""));clear();if(w)mark(w);else N.textContent=L?"Not one of the words. Try again.":"Words go across or down."};
D.rows.forEach((r,y)=>[...r].forEach((c,x)=>{const b=mk("button");b.type="button";b.textContent=c;b.xy=[x,y];b.tabIndex=x+y?-1:0;b.setAttribute("aria-label",`${c}, row ${y+1}, column ${x+1}`);X.append(b);B.push(b);b.onclick=()=>{if(!a){B.forEach(q=>q.classList.remove("hi"));a=b;b.classList.add("st");N.textContent="Now tap the last letter."}else if(a==b)clear();else go(a,b)};b.onkeydown=e=>{const K={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.key];if(!K)return;e.preventDefault();const u=x+K[0],v=y+K[1];if(u<0||v<0||u>=n||v>=n)return;b.tabIndex=-1;B[v*n+u].tabIndex=0;B[v*n+u].focus()}}));
const under=e=>B.find(b=>b==document.elementFromPoint(e.clientX,e.clientY));X.onpointerdown=e=>{down=under(e)};X.onpointermove=e=>{if(!down||!e.buttons)return;const q=under(e),L=q&&q!=down&&span(down,q);B.forEach(b=>b.classList.toggle("st",b==a||!!L&&L.includes(b)))};
addEventListener("pointerup",e=>{const p=down,q=p&&under(e);down=null;if(p&&q&&q!=p){a=null;go(p,q)}});
$(".hint",R).onclick=()=>{const w=D.find.find(w=>!F.has(w.w));clear();if(w){B[w.y*n+w.x].classList.add("hi");N.textContent=`A word starts here. It goes ${w.d?"down":"across"}.`}};
$(".over",R).onclick=()=>{F.clear();clear();B.forEach(b=>b.classList.remove("ok"));$$(".got li",R).forEach(l=>{l.classList.remove("ok");$("b",l).textContent="_ ".repeat(l.dataset.w.length)});N.textContent=""}}
})();
