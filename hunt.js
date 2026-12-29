// The birthday hunt on /67: looks through a million decimal places of eight numbers, right here in the browser. What you type isn't sent or saved.
(()=>{const $=i=>document.getElementById(i),box=$("hunt");if(!box)return;
const L=[["√5","sqrt5",2],["τ","tau",6],["√2","sqrt2",1],["e","e",2],["√3","sqrt3",1],["π","pi",3],["ln 2","ln2",0],["φ","phi",1]],D={},T=["092129","092936","122058","061370","092078","041283","022684","020889","042212","092614"],n=x=>x.toLocaleString("en-US");
const get=async f=>{if(!D[f]){const r=await fetch("../digits/"+f+".bin");if(!r.ok)throw 0;const b=new Uint8Array(await r.arrayBuffer());let s="";for(let i=0;i<b.length;i+=5e4){let q="";for(let j=i;j<i+5e4&&j<b.length;j++)q+=(b[j]<10?"0":"")+b[j];s+=q}if(s.length!=1e6)throw 0;D[f]=s}return D[f]};
let run=0;const q=$("bd"),list=$("hits"),say=$("hsay");
const row=(name,i,s,w)=>{const li=document.createElement("li"),a=document.createElement("b"),p=document.createElement("span"),c=document.createElement("code");a.textContent=name;
 if(i<0){p.textContent="not in the first million";li.className="no"}else{p.textContent="decimal place "+n(i+1);const m=document.createElement("mark");m.textContent=w;c.append((i>7?"…":"")+s.slice(Math.max(0,i-7),i),m,s.slice(i+w.length,i+w.length+7)+"…")}li.append(a,p,c);return li};
async function go(){const w=q.value.replace(/\D/g,""),me=++run;list.replaceChildren();if(w.length<2||w.length>8){say.textContent="Type 2 to 8 digits. For a birthday, use six, like 031415.";return}
 q.value=w;let hit=[],done=0;say.textContent="Looking through π first…";
 try{for(const [name,f] of [...L].sort((a,b)=>(b[1]=="pi")-(a[1]=="pi"))){const s=await get(f);if(me!=run)return;const i=s.indexOf(w);hit.push([name,i,s]);done++;
  hit.sort((a,b)=>(a[1]<0)-(b[1]<0)||a[1]-b[1]);list.replaceChildren(...hit.map(h=>row(...h,w)));say.textContent=done<8?`Checked ${n(done*1e6)} digits so far…`:"";await new Promise(r=>setTimeout(r,0))}}
 catch{if(me==run)say.textContent="The digits didn’t load. Check your connection and try again.";return}
 const k=hit.filter(h=>h[1]>=0).length;
 say.textContent=k?`Found it in ${k} of the 8 numbers! ${hit[0][0]} gets there first, at decimal place ${n(hit[0][1]+1)}.`:T.includes(w)?"Wow, you’re rare! Out of all the birthdays from 1927 to 2026, only 10 aren’t in any of these 8 million digits. Yours is one of them. It’s probably farther down.":w.length>6?"Not in these 8 million digits. Seven and eight digits need a much longer hunt. Try six!":"Not in these 8 million digits. It’s probably farther down."}
$("hgo").onclick=go;q.onkeydown=e=>{if(e.key=="Enter")go()};box.hidden=false})();
