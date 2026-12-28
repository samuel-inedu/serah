import Icon from './Icon.jsx';

const LOOK={Basics:'basics',Data:'data','Real apps':'real','Fix and test':'fix'};
const cap=s=>s[0].toUpperCase()+s.slice(1);

export default function Lesson({l,i,done}){
  const ok=i<done,now=i===done;
  return <li><a className="card press" href={'#'+l.id}>
    <div className={'cover '+LOOK[l.kind]}>
      <div className="scr" aria-hidden="true">{l.show.split('\n').map((line,j)=>{const [ask,typed]=line.split('>');return <i key={j} style={{'--i':j}}>{ask}{typed&&<u>{typed}</u>}</i>})}</div>
      {ok?<span className="tag">Done</span>:now&&<span className="tag go">{done?'Carry on':'Start here'}</span>}<span className="min">{l.m.join('\u2013')} min</span>
    </div>
    <div><p className="no">Lesson {i+1}</p><h3>{l.t}</h3><p className="by"><Icon k={l.id}/><em><span className="sr">Build: </span>{cap(l.p)}</em>{ok&&<b><Icon k="check"/>Built</b>}</p></div>
  </a></li>;
}
