import L from './lesson.json';
import {Icon,Rich} from './Bits.jsx';
import Work from './Work.jsx';

const KIND={fix:'Fix it',make:'Build it',ai:"Check the AI's work"};

export default function Practise({work,keep,finish}){
  const at=work.ex||0,passed=work.passed||{},count=Object.keys(passed).length;
  function pass(i){const now={...passed,[i]:true};keep('passed',now);if(Object.keys(now).length===L.ex.length)finish()}
  return <section aria-labelledby="practise"><div className="t"><div><h2 id="practise" tabIndex="-1">Practise</h2><p role="status">{count} of {L.ex.length} passed</p></div></div>
    <div className="ways wide" role="group" aria-label="Exercises">{L.ex.map((e,i)=><button key={e.k} aria-pressed={i===at} onClick={()=>keep('ex',i)}>{passed[i]&&<Icon k="check"/>}{KIND[e.k]}{passed[i]&&<span className="sr">, passed</span>}</button>)}</div>
    <Exercise key={at} e={L.ex[at]} i={at} work={work} keep={keep} pass={()=>pass(at)} next={L.ex.findIndex((_,k)=>k!==at&&!passed[k])}/></section>;
}

function Exercise({e,i,work,keep,pass,next}){
  const saved='code'+i;
  return <>
    <div className="task"><h3>{e.t}</h3>{e.p&&<div className="asked"><p><b>You asked an AI:</b> {e.p}</p><p className="small">We wrote this code for practice, with the kind of mistake AI tools make.</p></div>}<p><Rich>{e.q}</Rich></p></div>
    <Work e={e} code={work[saved]??e.s} setCode={v=>keep(saved,v)} onPass={pass} words={e.k==='ai'?'You caught it by checking, which is the skill that matters.':'Before you move on, say out loud why it works.'}
      after={next>-1&&<button className="big press" onClick={()=>keep('ex',next)}>Next: {KIND[L.ex[next].k]}</button>}/></>;
}
