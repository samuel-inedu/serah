import L from './lesson.json';
import {Icon,Rich} from './Bits.jsx';
import {say} from '../say.js';

const AI=[['Know it yourself',L.ai.keep],['Hand it to AI',L.ai.give],['Then check',L.ai.check]];

export default function Explain({work,keep,finish}){
  async function copy(){try{await navigator.clipboard.writeText(L.ai.prompt);say('Copied. Paste it into any AI tool.')}catch{say("Your browser wouldn't copy it. Select the words and copy them yourself.")}}
  return <><section aria-labelledby="back"><div className="t"><h2 id="back" tabIndex="-1">Say it back</h2></div>
      <div className="paper"><label htmlFor="words"><b>{L.why[0]}</b><span>Use your own words. Nobody marks this.</span></label><textarea id="words" rows="4" value={work.words||''} onChange={e=>keep('words',e.target.value)}/>
        <button className="soft press" aria-expanded={!!work.compare} onClick={()=>{keep('compare',!work.compare);finish()}}>{work.compare?'Hide the answer':'Compare with one answer'}</button>
        <div role="status">{work.compare&&<div className="msg"><p>{L.why[1]}</p><p className="small">Same idea in different words is a pass. If yours missed the reason, go back to Learn and try another way in.</p></div>}</div></div></section>
    <section aria-labelledby="ai"><div className="t"><h2 id="ai">You and AI on this one</h2></div>
      <div className="gain">{AI.map(([t,xs])=><div key={t} className="paper"><h3>{t}</h3><ul className="dots">{xs.map(x=><li key={x}><Rich>{x}</Rich></li>)}</ul></div>)}</div>
      <div className="paper prompt"><h3>A prompt that helps you learn</h3><pre>{L.ai.prompt}</pre><button className="soft press" onClick={copy}><Icon k="copy"/>Copy prompt</button></div></section></>;
}
