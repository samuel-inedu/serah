import {useState} from 'react';
import D from '../data.json';
import Icon from './Icon.jsx';

export default function Road(){
  const [all,setAll]=useState(false);
  return <section className="in" aria-labelledby="road"><div className="t"><div><h2 id="road">Your road into AI</h2><p>Go from your first program to AI engineering, one step at a time.</p></div><button className="link" aria-expanded={all} onClick={()=>setAll(!all)}>{all?'Show less':`See all ${D.road.length}`}</button></div>
    <ol className="list">{D.road.slice(0,all?undefined:3).map(([name,,time,what],i)=><li key={name}><span className={'ico'+(i?'':' on')}><Icon k={'s'+i}/></span><div className="g"><h3>{name}</h3><p className="what">{what}</p>{time&&<p className="when">{time}</p>}</div><div className="r">{time&&<b>{time.replace(' to ','\u2013')}</b>}{i?'Coming later':<span className="ok">Open now</span>}</div></li>)}</ol>
  </section>;
}
