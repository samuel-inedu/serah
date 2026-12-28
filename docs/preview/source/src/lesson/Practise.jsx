import {useState} from 'react';
import L from './lesson.json';
import {py,ready} from './python.js';
import {Icon,Rich} from './Bits.jsx';
import Lab from './Lab.jsx';

const KIND={fix:'Fix it',make:'Build it',ai:"Check the AI's work"};

export default function Practise({work,keep,finish}){
  const at=work.ex||0,passed=work.passed||{},count=Object.keys(passed).length;
  function pass(i){const now={...passed,[i]:true};keep('passed',now);if(Object.keys(now).length===L.ex.length)finish()}
  return <section aria-labelledby="practise"><div className="t"><div><h2 id="practise" tabIndex="-1">Practise</h2><p role="status">{count} of {L.ex.length} passed</p></div></div>
    <div className="ways wide" role="group" aria-label="Exercises">{L.ex.map((e,i)=><button key={e.k} aria-pressed={i===at} onClick={()=>keep('ex',i)}>{passed[i]&&<Icon k="check"/>}{KIND[e.k]}{passed[i]&&<span className="sr">, passed</span>}</button>)}</div>
    <Exercise key={at} e={L.ex[at]} i={at} work={work} keep={keep} pass={()=>pass(at)} next={L.ex.findIndex((_,k)=>k!==at&&!passed[k])}/></section>;
}

function Exercise({e,i,work,keep,pass,next}){
  const saved='code'+i,code=work[saved]??e.s,[msg,setMsg]=useState(null),[hint,setHint]=useState(0),[tries,setTries]=useState(0),[busy,setBusy]=useState('');
  const canSee=tries>=3||hint>=e.h.length;
  async function check(){
    if(busy)return;setBusy(ready?'Checking':'Loading Python');
    const {res}=await py('check',{src:code,tests:e.T});setBusy('');
    if(res.ok){pass();setMsg({ok:true})}else{setTries(tries+1);setMsg({why:res.why})}}
  const clean=<pre className="code">{e.a}</pre>;
  return <>
    <div className="task"><h3>{e.t}</h3>{e.p&&<div className="asked"><p><b>You asked an AI:</b> {e.p}</p><p className="small">We wrote this code for practice, with the kind of mistake AI tools make.</p></div>}<p><Rich>{e.q}</Rich></p></div>
    <Lab code={code} setCode={v=>keep(saved,v)} reset={()=>{keep(saved,e.s);setMsg(null)}}/>
    <div className="row"><button className="big press" aria-disabled={!!busy} onClick={check}>{busy?busy+'...':'Check my answer'}</button><button className="soft press" onClick={()=>{setMsg({hint:e.h[Math.min(hint,e.h.length-1)]});setHint(hint+1)}}><Icon k="hint"/>Give me a hint</button>{canSee&&<button className="soft press" onClick={()=>setMsg({show:true})}>Show one answer</button>}</div>
    <div role="status">{msg&&<div className={'msg'+(msg.ok?' ok':'')}>
      {msg.ok&&<><p><b>It passes.</b> {e.k==='ai'?'You caught it by checking, which is the skill that matters.':'Before you move on, say out loud why it works.'}</p><details><summary>Compare yours with a clean version<Icon k="down"/></summary>{clean}<p><b>Why it's written this way:</b> <Rich>{e.c}</Rich></p><p>Yours can look different and still be good.</p></details>{next>-1&&<button className="big press" onClick={()=>keep('ex',next)}>Next: {KIND[L.ex[next].k]}</button>}</>}
      {msg.why&&<p><b>Not yet.</b> <Rich>{msg.why}</Rich></p>}
      {msg.hint&&<p><b>Hint.</b> <Rich>{msg.hint}</Rich></p>}
      {msg.show&&<><p>One way to do it. Read it, close it, then write yours from memory.</p>{clean}</>}</div>}</div></>;
}
