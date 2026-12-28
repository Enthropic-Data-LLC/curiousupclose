import {loadPyodide} from "./py-314.0.8/pyodide.mjs";
let py;
try{py=await loadPyodide({indexURL:new URL("./py-314.0.8/",import.meta.url).href});py.setStdout({batched:s=>postMessage({out:s})});py.setStderr({batched:s=>postMessage({out:s})});postMessage({ready:1})}
catch(e){postMessage({fail:String(e)})}
onmessage=({data})=>{
  const ns=py.toPy({__name__:"__main__"});let error="";
  try{py.runPython(data,{globals:ns,filename:"program.py"})}
  catch(e){const t=String(e.message||e).split("\n"),i=t.findIndex(l=>l.includes('File "program.py"'));error=(i<0?t:t.slice(i)).join("\n").trim()}
  ns.destroy();postMessage({done:1,error});
};
