// import() and not a plain import line: Firefox checks those against worker-src and refuses
let py;
const text=()=>{const d=new TextDecoder();return{write:b=>{postMessage({out:d.decode(b,{stream:true})});return b.length}}};   // raw text, so a line without an ending still shows
try{const {loadPyodide}=await import("./py-314.0.8/pyodide.mjs");py=await loadPyodide({indexURL:new URL("./py-314.0.8/",import.meta.url).href});py.setStdout(text());py.setStderr(text());postMessage({ready:1})}
catch(e){postMessage({fail:String(e)})}
onmessage=({data})=>{
  const ns=py.toPy({__name__:"__main__"});let error="";
  try{py.runPython(data,{globals:ns,filename:"program.py"})}
  catch(e){const t=String(e.message||e).split("\n"),i=t.findIndex(l=>l.includes('File "program.py"'));error=(i<0?t:t.slice(i)).join("\n").trim()}
  try{py.runPython("import sys;sys.stdout.flush();sys.stderr.flush()")}catch{}
  ns.destroy();postMessage({done:1,error});
};
