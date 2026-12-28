import {useEffect,useRef,useState} from 'react';
import L from './lesson.json';
import {Theme,TopBar} from '../parts/Menu.jsx';
import {Icon,range} from './Bits.jsx';
import Learn from './Learn.jsx';
import Guess from './Guess.jsx';
import Practise from './Practise.jsx';
import Explain from './Explain.jsx';
import Build from './Build.jsx';

const STEPS=[['Learn','words',Learn],['Guess','ask',Guess],['Practise','s0',Practise],['Explain','explain',Explain],['Build','build',Build]];

export default function Lesson(){
  const [dark,setDark]=useState(()=>matchMedia('(prefers-color-scheme: dark)').matches),[at,setAt]=useState(0),[done,setDone]=useState({}),[work,setWork]=useState({}),steps=useRef(),first=useRef(true);
  useEffect(()=>{document.documentElement.classList.toggle('dark',dark)},[dark]);
  useEffect(()=>{if(first.current){first.current=false;return}scrollTo(0,0);steps.current.querySelector('.step h2').focus({preventScroll:true})},[at]);
  const finish=i=>setDone(d=>({...d,[i]:true})),keep=(k,v)=>setWork(w=>({...w,[k]:typeof v==='function'?v(w[k]):v}));
  const Step=STEPS[at][2],after=STEPS[at+1];
  return <>
    <a className="skip" href="#main">Skip to the lesson</a>
    <TopBar dark={dark} setDark={setDark} done={0}/>
    <main id="main" className="lesson in" ref={steps}>
      <div className="head"><a className="round press" href="#lessons" data-name="all lessons" aria-label="All lessons"><Icon k="back"/></a><p><b>Lesson {L.no} of {L.of}</b></p><div><Theme dark={dark} setDark={setDark}/></div></div>
      <div className={'wallet'+(at?' slim':'')}>
        <div className="up"><a className="chip press" href="#lessons"><span><Icon k="back"/>All lessons</span></a><span className="count">Lesson {L.no} of {L.of}</span></div>
        <h1>{L.t}</h1>{!at&&<><p className="sub">{L.big}</p><p className="time">{range(L.time)}, then {range(L.project.time)} to build your {L.project.t.toLowerCase()}</p></>}
      </div>
      <nav className="steps" aria-label="Steps in this lesson"><ol>{STEPS.map(([name,icon],i)=><li key={name}><button aria-current={i===at?'step':undefined} onClick={()=>setAt(i)}><Icon k={done[i]?'check':icon}/><span>{name}</span>{done[i]&&<span className="sr">, done</span>}</button></li>)}</ol></nav>
      <div className="step" key={at}><Step work={work} keep={keep} finish={()=>finish(at)} go={setAt}/>
        {after&&<div className="onward"><button className={'big press'+(at===2&&!done[2]?' quiet':'')} onClick={()=>{if(at===0)finish(0);setAt(at+1)}}>Next: {after[0]}<Icon k="arrow"/></button></div>}</div>
    </main>
  </>;
}
