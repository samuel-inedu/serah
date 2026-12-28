import {useEffect,useState} from 'react';
import P from './project.json';
import D from '../data.json';
import {Theme,TopBar} from '../parts/Menu.jsx';
import {Icon,Rich,range} from '../lesson/Bits.jsx';
import {py} from '../lesson/python.js';
import Work from '../lesson/Work.jsx';

const TIMES=['Under 30 minutes','30 to 60 minutes','1 to 2 hours','Over 2 hours'];
const example=D.lessons.find(l=>l.id===P.after).show,name=P.t.toLowerCase();

export default function Project(){
  const [dark,setDark]=useState(()=>matchMedia('(prefers-color-scheme: dark)').matches),[guess,setGuess]=useState(''),[code,setCode]=useState(P.s),[ticks,setTicks]=useState({}),[mine,setMine]=useState(null);
  useEffect(()=>{document.documentElement.classList.toggle('dark',dark)},[dark]);
  // Once it passes, show what their own program printed.
  async function pass(src){const r=await py('run',{src,in:[],files:{},seed:1});setMine(r.out.trimEnd());setTicks(Object.fromEntries(P.need.map((_,i)=>[i,true])))}
  const built=mine!==null;
  return <>
    <a className="skip" href="#main">Skip to the project</a>
    <TopBar dark={dark} setDark={setDark} done={0} at="projects"/>
    <main id="main" className="lesson project in">
      <div className="head"><a className="round press" href="#projects" data-name="all projects" aria-label="All projects"><Icon k="back"/></a><p><b>Project {P.no} of {P.of}</b></p><div><Theme dark={dark} setDark={setDark}/></div></div>
      <div className="wallet hero"><div>
          <div className="up"><a className="chip press" href="#projects" data-name="all projects"><span><Icon k="back"/>All projects</span></a><span className="count">Project {P.no} of {P.of}</span></div>
          <h1>{P.t}</h1><p className="sub">{P.big}</p><p className="story">{P.story}</p></div>
        <figure><pre>{built?mine:example}</pre><figcaption>{built?`Your ${name}`:'One example. Yours will look different.'}</figcaption></figure></div>

      <section aria-labelledby="plan"><div className="t"><div><h2 id="plan">Before you type</h2><p>Say in plain words what happens first, next and last.</p></div><a className="soft press" href={'#'+P.lesson.id} data-name={`"${P.lesson.t}"`}>Easier after lesson {P.lesson.no}</a></div>
        <div className="plan"><div className="paper"><h3>Start small</h3><p className="first"><Rich>{P.mvp}</Rich></p><p className="small">Run that first, then add the rest one line at a time. At work this is called an MVP, or minimum viable product: the simplest version that works.</p></div>
          <div className="paper"><h3 id="est">How long do you think it will take you?</h3><div className="opts two" role="group" aria-labelledby="est">{TIMES.map(t=><button key={t} className="opt" aria-pressed={guess===t} onClick={()=>setGuess(t)}>{t}</button>)}</div><p className="small" role="status">{guess?`We'd say ${range(P.time)}. An estimate is an honest range, not a deadline. People at work are asked for one all the time.`:'Pick one, then see what we would say.'}</p></div></div></section>

      <section aria-labelledby="build"><div className="t"><h2 id="build">Build it</h2></div>
        <div className="bench"><fieldset className="paper needs"><legend>What it must do</legend><p className="small">Tick each one off as you go.</p>{P.need.map((x,i)=><label key={x}><input type="checkbox" checked={!!ticks[i]} onChange={e=>setTicks({...ticks,[i]:e.target.checked})}/><i aria-hidden="true"><Icon k="check"/></i><p><Rich>{x}</Rich></p></label>)}</fieldset>
          <div className="desk"><Work e={P} code={code} setCode={setCode} onPass={pass} words={`You built that from a list of needs, the way it happens at work. Now change something in it that nobody asked for.${guess?` You guessed ${guess.toLowerCase()}. How close was that? Checking is how estimates get better.`:''}`}
            show={<div className="done"><h3>Your {name}</h3><pre>{mine}</pre></div>}
            after={<a className="big press" href={'#'+P.nextLesson.id} data-name={`"${P.nextLesson.t}"`}>Next lesson: {P.nextLesson.t}</a>}/></div></div></section>

      <section aria-labelledby="own"><div className="t"><div><h2 id="own">Make it yours</h2><p>The checks prove it works. These make it your own, which is what people will ask you about.</p></div></div>
        <ul className="plan">{P.own.map(x=><li key={x} className="paper"><Rich>{x}</Rich></li>)}</ul></section>
      <section aria-labelledby="more"><div className="t"><h2 id="more">When you're ready</h2></div><ul className="list more">
        <li><a href={'#'+P.nextLesson.id} data-name={`"${P.nextLesson.t}"`}><span className="ico"><Icon k="arrow"/></span><span className="g"><b>Next lesson</b>{P.nextLesson.t}</span></a></li>
        <li><a href={'#project-'+P.nextProject.id} data-name={`the ${P.nextProject.t.toLowerCase()} project`}><span className="ico"><Icon k="build"/></span><span className="g"><b>Next project</b>{P.nextProject.t}</span></a></li>
        {built&&<li><a href="#post" data-name="a page that helps you write the post"><span className="ico"><Icon k="share"/></span><span className="g"><b>Share it on LinkedIn</b>Show people what you built.</span></a></li>}</ul></section>
    </main></>;
}
