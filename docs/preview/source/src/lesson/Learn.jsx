import {useEffect,useRef,useState} from 'react';
import L from './lesson.json';
import {Icon,Rich} from './Bits.jsx';

const WAYS=[['read','Read','words'],['listen','Listen','listen'],['see','See it run','see']];

export default function Learn({work,keep}){
  const way=work.way||'read';
  return <div className="side-by"><section aria-labelledby="learn"><div className="t"><h2 id="learn" tabIndex="-1">Why it works</h2><div className="ways" role="group" aria-label="How do you want to learn it?">{WAYS.map(([k,t,i])=><button key={k} aria-pressed={k===way} onClick={()=>keep('way',k)}><Icon k={i}/>{t}</button>)}</div></div>
      <div className="paper"><p className="picture">{L.pic}</p>{way==='read'?<Read/>:way==='listen'?<Listen/>:<See/>}</div></section>
    <section className="aside" aria-labelledby="terms"><div className="t"><h2 id="terms">Words people use at work</h2></div><dl className="paper">{L.terms.map(([t,d])=><div key={t}><dt>{t}</dt><dd><Rich>{d}</Rich></dd></div>)}</dl></section></div>;
}
function Read(){return <div className="text">{L.read.map(p=><p key={p}><Rich>{p}</Rich></p>)}</div>}

function Listen(){
  const synth=window.speechSynthesis,[at,setAt]=useState(0),[on,setOn]=useState(false),[slow,setSlow]=useState(false),[note,setNote]=useState(synth?"Uses your device's own voice. Tap a line to start there.":'This browser has no built-in voice. The words are below.'),turn=useRef(0);
  const stop=()=>{turn.current++;synth?.cancel();setOn(false)};
  useEffect(()=>stop,[]);
  function speak(i,rate=slow){
    const me=++turn.current;synth.cancel();
    if(i>=L.say.length){setAt(0);setOn(false);return}
    setAt(i);setOn(true);
    const u=new SpeechSynthesisUtterance(L.say[i]),voices=synth.getVoices().filter(v=>v.lang.startsWith('en'));let began=false;
    u.lang='en';u.rate=rate?.78:.97;u.voice=voices.find(v=>/natural|enhanced|premium|google/i.test(v.name))||voices[0]||null;
    u.onstart=()=>{began=true};u.onend=()=>{if(me===turn.current)speak(i+1,rate)};
    setTimeout(()=>{if(me===turn.current&&!began){stop();setNote("This browser won't play its voice here. Try Chrome, Edge or Safari. The words are below.")}},4000);
    synth.speak(u)}
  return <><div className="row"><button className="big press" disabled={!synth} onClick={()=>on?stop():speak(at)}><Icon k={on?'pause':'run'}/>{on?'Pause':at?'Carry on':'Play'}</button><button className="soft press" disabled={!synth} aria-pressed={slow} onClick={()=>{setSlow(!slow);if(on)speak(at,!slow)}}>Slower</button></div><p className="small" role="status">{note}</p>
    <ol className="lines">{L.say.map((s,i)=><li key={s}><button disabled={!synth} className={on&&i===at?'on':''} onClick={()=>speak(i)}>{s}</button></li>)}</ol></>;
}

function See(){
  const [i,setI]=useState(0),F=L.frames,f=F[i],last=i===F.length-1;
  return <><div className="see"><pre className="code" aria-label="The program">{L.see.split('\n').map((c,k)=><span key={k} className={k+1===f.l?(f.e?'bad':'on'):''}><i>{k+1}</i>{c||' '}</span>)}</pre>
      <div className="code screen"><h3>On screen</h3><pre>{f.o}{f.e&&<em>{f.e}</em>}</pre></div></div>
    <p className="note" role="status"><Rich>{f.n}</Rich></p>
    {f.s.some(([,v])=>v.length>0)&&<div className="mem">{f.s.flatMap(([,v])=>v).map(([k,v])=><p key={k}><b>{k}</b>{v}</p>)}</div>}
    <div className="row"><button className="soft press" disabled={!i} onClick={()=>setI(i-1)}>Back</button><button className="big press" onClick={()=>setI(last?0:i+1)}>{last?'Start again':'Next line'}</button><span className="small">Step {i+1} of {F.length}</span></div></>;
}
