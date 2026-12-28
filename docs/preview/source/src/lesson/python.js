// Runs code with the site's own py.js, in the background, so a runaway loop can't freeze the page.
let worker=null,calls={},n=0;
export let ready=false;
const make=()=>{const inside=document.getElementById('py');return new Worker(inside?URL.createObjectURL(new Blob([inside.textContent],{type:'text/javascript'})):'../../../py.js')};
export const start=()=>(worker||=new Promise((ok,no)=>{
  const w=make();
  w.onmessage=e=>{if(e.data.ready){if(e.data.boot)no(new Error(e.data.boot));else{ready=true;ok(w)}}else{calls[e.data.id]?.(e.data);delete calls[e.data.id]}};
  w.onerror=e=>{worker=null;ready=false;no(new Error(e.message))};
}));
const LOOP='Stopped. It ran for too long, so there is probably a loop that never ends.',LOST='Python did not load. Check your connection and try again.';
const failed=why=>({out:'',stop:why,res:{state:'error',ok:false,why}});
export async function py(kind,data){
  let w;try{w=await start()}catch{worker=null;return failed(LOST)}
  return new Promise(done=>{
    const id=++n,timer=setTimeout(()=>{delete calls[id];w.terminate();worker=null;ready=false;start().catch(()=>{});done(failed(LOOP))},5000);
    calls[id]=d=>{clearTimeout(timer);if(/too much output/.test(d.err||''))d={...d,out:d.out.split('\n').slice(0,12).join('\n')+'\n...\n',stop:LOOP,res:{...d.res,state:'error',ok:false,why:LOOP}};done(d)};
    w.postMessage({id,kind,data})})}
