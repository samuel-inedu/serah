// Write it, run it, check it, get unstuck. Exercises and projects share this.
import {useState} from 'react';
import {py,ready} from './python.js';
import {Icon,Rich} from './Bits.jsx';
import Lab from './Lab.jsx';

export default function Work({e,code,setCode,onPass,words,show,after}){
  const [msg,setMsg]=useState(null),[hint,setHint]=useState(0),[tries,setTries]=useState(0),[busy,setBusy]=useState('');
  const canSee=tries>=3||hint>=e.h.length;
  async function check(){
    if(busy)return;setBusy(ready?'Checking':'Loading Python');
    const {res}=await py('check',{src:code,tests:e.T});
    if(res.ok){await onPass(code);setMsg({ok:true})}else{setTries(tries+1);setMsg({why:res.why})}
    setBusy('')}
  function reset(){if(code===e.s)return;setMsg({old:code});setCode(e.s)}
  const clean=<pre className="code">{e.a}</pre>;
  return <>
    <Lab code={code} setCode={setCode} reset={reset}/>
    <div className="row"><button className="big press" aria-disabled={!!busy} onClick={check}>{busy?busy+'...':'Check my answer'}</button><button className="soft press" onClick={()=>{setMsg({hint:e.h[Math.min(hint,e.h.length-1)]});setHint(hint+1)}}><Icon k="hint"/>Give me a hint</button>{canSee&&<button className="soft press" onClick={()=>setMsg({show:true})}>Show one answer</button>}</div>
    <div role="status">{msg&&<div className={'msg'+(msg.ok?' ok':'')}>
      {msg.ok&&<><p><b>It passes.</b> {words}</p>{show}<details><summary>Compare yours with a clean version<Icon k="down"/></summary>{clean}{e.c&&<p><b>Why it's written this way:</b> <Rich>{e.c}</Rich></p>}<p>Yours can look different and still be good. Which one would be easier to change next month?</p></details>{after}</>}
      {msg.why&&<p><b>Not yet.</b> <Rich>{msg.why}</Rich></p>}
      {msg.hint&&<p><b>Hint.</b> <Rich>{msg.hint}</Rich></p>}
      {msg.old!==undefined&&<><p>You're back at the start.</p><button className="big press" onClick={()=>{setCode(msg.old);setMsg(null)}}>Bring my code back</button></>}
      {msg.show&&<><p>One way to do it. Read it, close it, then write yours from memory.</p>{clean}</>}</div>}</div></>;
}
