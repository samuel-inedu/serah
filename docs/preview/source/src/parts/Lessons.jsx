import {useState} from 'react';
import D from '../data.json';
import Icon from './Icon.jsx';
import Lesson from './Lesson.jsx';

const KINDS=['All','Basics','Data','Real apps','Fix and test'],n=D.lessons.length;

export default function Lessons({done}){
  const [one,setOne]=useState(false),[find,setFind]=useState(''),[kind,setKind]=useState('All');
  const q=find.trim().toLowerCase();
  const shown=D.lessons.map((l,i)=>[l,i]).filter(([l])=>(kind==='All'||l.kind===kind)&&(!q||`${l.t} ${l.p} ${l.kind}`.toLowerCase().includes(q)));
  return <section className={'in'+(one?' one':'')} aria-labelledby="less">
    <div className="t"><div><h2 id="less">Build skills you can use</h2><p role="status">{shown.length===n?`${n} lessons, ${n} projects`:`${shown.length} of ${n} lessons`}</p></div>
      <div className="lay" role="group" aria-label="Layout"><button aria-label="Pictures" aria-pressed={!one} onClick={()=>setOne(false)}><Icon k="grid"/></button><button aria-label="List" aria-pressed={one} onClick={()=>setOne(true)}><Icon k="rows"/></button></div></div>
    <label className="find"><span className="sr">Search lessons and projects</span><Icon k="search"/><input type="search" placeholder="Search lessons and projects" value={find} onChange={e=>setFind(e.target.value)}/>{find&&<button aria-label="Clear search" onClick={e=>{e.preventDefault();setFind('')}}><Icon k="x"/></button>}</label>
    <div className="kinds" role="group" aria-label="Show">{KINDS.map(k=><button key={k} className="press" aria-pressed={k===kind} onClick={()=>setKind(k)}><span>{k}</span></button>)}</div>
    {shown.length?<ol className="cards">{shown.map(([l,i])=><Lesson key={l.id} l={l} i={i} done={done}/>)}</ol>
      :<div className="none"><p>Nothing matches that here. Try a shorter word.</p><button className="link" style={{margin:0,padding:'0 12px'}} onClick={()=>{setFind('');setKind('All')}}>Show all {n} lessons</button></div>}
  </section>;
}
