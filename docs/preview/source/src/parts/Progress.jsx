import {useState} from 'react';
import D from '../data.json';
import Icon from './Icon.jsx';
import {say} from '../say.js';

export default function Progress({done}){
  const [skip,setSkip]=useState(false),n=D.lessons.length,next=D.lessons[done];
  function toggle(){setSkip(!skip);say(skip?'Lessons start from the beginning again.':'Each lesson now opens with three quick questions. Get them right and go straight to the project.')}
  return <div className="wallet">
    <div className="up"><span className="lab"><Icon k="path"/>{done?'Your progress':'Free, no account'}</span><button className="chip press" aria-pressed={skip} onClick={toggle}><span><Icon k={skip?'check':'skip'}/>I've coded before</span></button></div>
    <h1>{done?<>{done}<span>/{n} lessons</span></>:<>Learn tech<span className="low"> by building</span></>}</h1>
    <p className="sub">{done?<><b>+2</b> finished this week</>:<><b>{n} lessons, {n} real projects.</b> Learn at your own pace.</>}</p>
    <div className="act"><a className="chip white press" href={'#'+next.id}><span><Icon k="play"/>{done?'Carry on':'Start lesson 1'}</span></a><a className="chip press" href="#terminal"><span><Icon k="term"/>Terminal</span></a><span className="end">Stage 1 of {D.road.length}</span></div>
  </div>;
}
