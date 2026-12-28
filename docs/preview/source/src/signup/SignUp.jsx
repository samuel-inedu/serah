import {useEffect,useRef,useState} from 'react';
import Icon from './Icon.jsx';
import Account from './Account.jsx';
import {say} from '../say.js';

const STEPS=['Create your account','Choose where to start','Start your first lesson'];
const STARTS=[['new','plant',"I'm new to coding",'Start at lesson 1. Every idea begins with everyday life.'],['coded','code',"I've coded before",'Answer three quick questions, then go straight to the project.'],['ai','sparkle','I use AI to write code','Learn to find the mistakes it makes.']];

export default function SignUp(){
  const [step,setStep]=useState(0),[name,setName]=useState(''),[start,setStart]=useState('new'),panel=useRef(),moved=useRef(false);
  useEffect(()=>{if(moved.current)panel.current.querySelector('h2').focus();moved.current=true},[step]);
  return <main className="page">
    <section className="side" aria-label="Getting started">
      <div className="in"><p className="brand"><span className="logo"/><span className="name">Serah</span></p>
        <h1>Get started with Serah</h1><p className="lead">Go from your first lesson to real work you can show.</p>
        <ol>{STEPS.map((s,i)=><li key={s} className={i===step?'now':i<step?'past':''} aria-current={i===step?'step':undefined}><b>{i<step?<><Icon k="check"/><span className="sr">Done</span></>:i+1}</b>{s}</li>)}</ol></div>
    </section>
    <section className="side form" ref={panel} aria-label={STEPS[step]}><div className="in">
      {step===0&&<Account done={n=>{setName(n);setStep(1)}}/>}
      {step===1&&<><h2 tabIndex="-1">Where are you starting?</h2><p className="lead">You can change this later.</p>
        <form onSubmit={e=>{e.preventDefault();setStep(2)}}><fieldset><legend className="sr">Where are you starting?</legend>{STARTS.map(([id,icon,t,d])=><label key={id} className="pick"><input type="radio" name="start" value={id} checked={start===id} onChange={()=>setStart(id)}/><Icon k={icon}/><span><b>{t}</b>{d}</span></label>)}</fieldset><button className="go">Continue</button></form></>}
      {step===2&&<><h2 tabIndex="-1">You're ready, {name}</h2><p className="lead">Lesson 1 takes 40 to 60 minutes. You'll run a program and read an error. Then you'll build a price board for a small shop.</p>
        <button className="go" onClick={()=>say('On the real site, this opens lesson 1.')}>Start lesson 1</button><button className="back" onClick={()=>setStep(1)}>Change where I start</button></>}
    </div></section>
  </main>;
}
