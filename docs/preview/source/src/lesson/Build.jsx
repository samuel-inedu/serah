import L from './lesson.json';
import D from '../data.json';
import {Icon,Rich,range} from './Bits.jsx';

const P=L.project,screen=D.lessons.find(l=>l.id===L.id).show;

export default function Build({work,go}){
  const left=L.ex.length-Object.keys(work.passed||{}).length;
  return <><section aria-labelledby="make"><div className="t"><h2 id="make" tabIndex="-1">Now build your {P.t.toLowerCase()}</h2></div>
      <div className="make paper"><div className="cover basics" aria-hidden="true"><div className="scr">{screen}</div></div>
        <div><p>{P.story}</p><h3>What it must do</h3><ul className="dots">{P.need.map(x=><li key={x}><Rich>{x}</Rich></li>)}</ul><p className="small">Plan for {range(P.time)}. Smallest version worth running: {P.mvp[0].toLowerCase()+P.mvp.slice(1)}</p>
          <div className="row"><a className="big press" href={'#project-'+P.id} data-name={`the ${P.t.toLowerCase()} project`}>Start building<Icon k="arrow"/></a>{left>0&&<button className="soft press" onClick={()=>go(2)}>{left} exercise{left>1?'s':''} left to practise</button>}</div></div></div></section>
    <section aria-labelledby="own"><div className="t"><h2 id="own">Try it on your own computer</h2></div><ol className="paper own">{L.own.map((x,i)=><li key={x}><b>{i+1}</b><p><Rich>{x}</Rich></p></li>)}</ol></section>
    <section aria-labelledby="more"><div className="t"><h2 id="more">When you're ready</h2></div><ul className="list more">
      <li><a href={'#'+L.next.id} data-name={`"${L.next.t}"`}><span className="ico"><Icon k="arrow"/></span><span className="g"><b>Next lesson</b>{L.next.t}</span></a></li>
      <li><a href="https://www.youtube.com/watch?v=nLRL_NcnK-4&t=288s" target="_blank" rel="noopener"><span className="ico"><Icon k="video"/></span><span className="g"><b>Watch the matching video</b>Harvard's CS50 Python lecture on YouTube, starting at the right part. Opens in a new tab.</span></a></li>
      {left<L.ex.length&&<li><a href="#post" data-name="a page that helps you write the post"><span className="ico"><Icon k="share"/></span><span className="g"><b>Share it on LinkedIn</b>Tell people what you learned today.</span></a></li>}
      <li><a href="https://github.com/samuel-inedu/serah/issues/new?title=Confusing%3A%20Run%20a%20program%20and%20read%20an%20error" target="_blank" rel="noopener"><span className="ico"><Icon k="explain"/></span><span className="g"><b>Tell us if anything confused you</b>Opens GitHub in a new tab. What you write there is public.</span></a></li></ul></section></>;
}
