import Icon from './Icon.jsx';

const GAIN=[
  ['signpost','Always know what comes next',"New to code? Start at lesson 1 and follow the order. Stop whenever you need to, because your place is saved."],
  ['build','Build from the first lesson',"Every lesson ends with a project. You get a real problem and an empty page, and Serah tells you what's still missing."],
  ['proof','Turn learning into proof',"Keep every project you finish. Open it, explain it and change it in front of anyone."]];

export default function Gain(){
  return <section className="in" aria-labelledby="gain"><div className="t"><h2 id="gain">Learn it, build it, show it</h2></div>
    <ul className="gain">{GAIN.map(([icon,t,d])=><li key={t}><span className="ico"><Icon k={icon}/></span><h3>{t}</h3><p>{d}</p></li>)}</ul></section>;
}
