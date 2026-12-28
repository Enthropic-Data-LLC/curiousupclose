// Runs the program in a worker, in this browser only. Nothing typed here is sent anywhere.
const $=i=>document.getElementById(i),code=$("code"),out=$("out"),run=$("run"),stop=$("stop"),word=$("word"),msg=$("msg"),first=code.value;
let w,ready=false,busy=false,waiting=false,last=word?word.dataset.start:"";
// Colors: a painted copy sits behind the box you type in. It only changes the look, never the code.
const hl=$("hl").firstChild,TOK=/(#.*)|([fFrRbB]{0,2}(?:"""[^]*?(?:"""|$)|'''[^]*?(?:'''|$)|"(?:\\.|[^"\\\n])*"?|'(?:\\.|[^'\\\n])*'?))|(\b\d[\d_]*(?:\.\d*)?(?:[eE][+-]?\d+)?j?|\.\d+)|\b(for|while|if|elif|else|return|import|from|as|try|except|finally|with|break|continue|pass|raise|yield|assert|del|async|await)\b|\b(def|class|lambda|in|is|and|or|not|True|False|None|global|nonlocal)\b|\b([A-Za-z_]\w*)(?=\()|([A-Za-z_]\w*)/g;
const span=(t,c)=>{const s=document.createElement("span");s.className=c;s.textContent=t;return s};
function paint(){
  const v=code.value,o=[];let at=0;
  if(v.length<20000)for(const m of v.matchAll(TOK)){
    if(m.index>at)o.push(v.slice(at,m.index));at=m.index+m[0].length;
    if(m[2]&&/^[rR]?[fF]/.test(m[2]))for(const x of m[2].split(/(\{[^{}]*\})/))o.push(x[0]==="{"?span(x,"v"):span(x,"q"));
    else o.push(span(m[0],m[1]?"r":m[2]?"q":m[3]?"n":m[4]?"k":m[5]?"d":m[6]?"f":"v"));
  }
  o.push(v.slice(at)+"\n");hl.replaceChildren(...o);
}
const slide=()=>{hl.style.transform=`translate(${-code.scrollLeft}px,${-code.scrollTop}px)`};
code.addEventListener("input",paint);code.addEventListener("scroll",slide);
const say=t=>{msg.textContent=t};
function start(){
  ready=false;// A worker made from a blob keeps this page's security rules; one loaded from a file would not, because GitHub Pages sends no rules with files.
  const u=URL.createObjectURL(new Blob(["import("+JSON.stringify(new URL("../worker.js",document.baseURI).href)+").catch(e=>postMessage({fail:String(e)}))"],{type:"text/javascript"}));w=new Worker(u,{type:"module"});
  w.onmessage=({data:d})=>{
    if(d.ready){ready=true;if(waiting){waiting=false;go()}else say("Python is ready.")}
    else if(d.out!==undefined){if(out.textContent.length<20000)out.textContent+=d.out}
    else if(d.done){busy=false;const r=out.getBoundingClientRect();if(r.bottom>innerHeight||r.top<0)out.scrollIntoView({block:"center"});stop.hidden=true;run.disabled=false;say(d.error?"Python found a problem. Read the last line.":"Done.");if(d.error)out.textContent+=(out.textContent&&!out.textContent.endsWith("\n")?"\n":"")+d.error;out.classList.toggle("bad",!!d.error)}
    else if(d.fail){busy=waiting=false;run.disabled=false;stop.hidden=true;say("Python didn’t load. Check the connection and reload the page.")}
  };
  const me=w;setTimeout(()=>{if(w===me&&!ready&&waiting)say("Python is still loading. If nothing happens in a minute, try a newer browser or another connection.")},25000);
  w.onerror=()=>{busy=waiting=false;run.disabled=false;stop.hidden=true;say("This browser couldn’t start Python. Try a newer one.")};
}
function go(){
  run.disabled=true;
  if(!ready){waiting=true;say("Loading Python. The first time can take a little while…");return}
  busy=true;out.textContent="";out.classList.remove("bad");stop.hidden=false;say("Running…");w.postMessage(code.value);
}
run.onclick=go;
stop.onclick=()=>{w.terminate();busy=false;stop.hidden=true;run.disabled=false;out.textContent+="(stopped)\n";start();say("Stopped.")};
$("reset").onclick=()=>{code.value=first;paint();if(word){last=word.dataset.start;word.value=""}out.textContent="";say("Back to the poster’s program.")};
if(word){
  word.oninput=()=>{
    const v=word.value.normalize("NFD").toUpperCase().replace(/[^A-Z]/g,"").slice(0,+word.dataset.max)||word.dataset.start;
    code.value=code.value.replaceAll('"'+last+'"','"'+v+'"');last=v;paint();
  };
  $("go").onclick=()=>{if(!busy){word.blur();go()}};
  word.onkeydown=e=>{if(e.key==="Enter"&&!busy){word.blur();go()}};
}
code.onkeydown=e=>{if(e.key==="Tab"&&!e.shiftKey){e.preventDefault();code.setRangeText("    ",code.selectionStart,code.selectionEnd,"end");paint()}};
paint();code.parentNode.classList.add("on");start();
