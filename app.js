// Runs the program in a worker, in this browser only. Nothing typed here is sent anywhere.
const $=i=>document.getElementById(i),code=$("code"),out=$("out"),run=$("run"),stop=$("stop"),word=$("word"),msg=$("msg"),first=code.value;
let w,ready=false,busy=false,waiting=false,last=word?word.dataset.start:"";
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
  w.onerror=()=>{busy=waiting=false;run.disabled=false;stop.hidden=true;say("This browser couldn’t start Python. Try a newer one.")};
}
function go(){
  run.disabled=true;
  if(!ready){waiting=true;say("Loading Python. The first time can take a little while…");return}
  busy=true;out.textContent="";out.classList.remove("bad");stop.hidden=false;say("Running…");w.postMessage(code.value);
}
run.onclick=go;
stop.onclick=()=>{w.terminate();busy=false;stop.hidden=true;run.disabled=false;out.textContent+="(stopped)\n";start();say("Stopped.")};
$("reset").onclick=()=>{code.value=first;if(word){last=word.dataset.start;word.value=""}out.textContent="";say("Back to the poster’s program.")};
if(word){
  word.oninput=()=>{
    const v=word.value.normalize("NFD").toUpperCase().replace(/[^A-Z]/g,"").slice(0,+word.dataset.max)||word.dataset.start;
    code.value=code.value.replaceAll('"'+last+'"','"'+v+'"');last=v;
  };
  word.onkeydown=e=>{if(e.key==="Enter"&&!busy){word.blur();go()}};
}
code.onkeydown=e=>{if(e.key==="Tab"&&!e.shiftKey){e.preventDefault();code.setRangeText("    ",code.selectionStart,code.selectionEnd,"end")}};
start();
