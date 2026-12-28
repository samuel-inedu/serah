import L from './lesson.json';
import {Icon,Rich} from './Bits.jsx';

// The first option in the lesson file is the right one, so mix them the same way the site does.
const mixed=L.quiz.map((q,s)=>q[2].map((t,i)=>({t,i})).sort((a,b)=>((a.i*7+s*5+3)%11)-((b.i*7+s*5+3)%11)));

export default function Guess({work,keep,finish,go}){
  const picked=work.guess||{},n=L.quiz.length,all=Object.keys(picked).length===n,right=Object.values(picked).filter(x=>x===0).length;
  function pick(q,i){if(q in picked)return;keep('guess',{...picked,[q]:i});if(Object.keys(picked).length===n-1)finish()}
  return <section aria-labelledby="guess"><div className="t"><div><h2 id="guess" tabIndex="-1">Guess before you run</h2><p>Say your answer in your head first. A wrong guess shows you what to look at again.</p></div></div>
    <ol className="quiz">{L.quiz.map(([q,code,,why],k)=>{const got=picked[k],answered=k in picked;return <li key={k} className="paper"><h3>{q}</h3>{code&&<pre className="code">{code.split('\n').map((c,j)=><span key={j}><i>{j+1}</i>{c}</span>)}</pre>}
      <div className="opts" role="group" aria-label={q}>{mixed[k].map(({t,i})=>{const mark=answered&&(i===0?'yes':i===got?'no':'');return <button key={i} className={'opt '+(mark||'')} aria-disabled={answered} onClick={()=>pick(k,i)}>{mark&&<Icon k={mark==='yes'?'check':'x'}/>}{t}{mark&&<span className="sr">{mark==='yes'?', the right answer':', your guess'}</span>}</button>})}</div>
      <p className="why" role="status">{answered&&<><b>{got===0?'Yes.':'Not this time.'}</b> <Rich>{why}</Rich></>}</p></li>})}</ol>
    <div role="status">{all&&<div className={'msg'+(right===n?' ok':'')}><p><b>{right} of {n}.</b> {right===n?'Now go and use it. If you knew this already, you can go straight to the project.':'Good, now you know which part to look at again.'}</p>{right===n&&<button className="big press" onClick={()=>go(4)}>Go to the project</button>}</div>}</div></section>;
}
