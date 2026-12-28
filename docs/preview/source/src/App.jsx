import {useEffect,useState} from 'react';
import {Ask,BottomBar,Theme,TopBar} from './parts/Menu.jsx';
import Progress from './parts/Progress.jsx';
import Road from './parts/Road.jsx';
import Lessons from './parts/Lessons.jsx';

export default function App(){
  const [dark,setDark]=useState(()=>matchMedia('(prefers-color-scheme: dark)').matches),[done,setDone]=useState(0);
  useEffect(()=>{document.documentElement.classList.toggle('dark',dark)},[dark]);
  useEffect(()=>{const f=()=>setDone(d=>d?0:4);addEventListener('preview-half',f);return ()=>removeEventListener('preview-half',f)},[]); // preview only
  return <>
    <a className="skip" href="#main">Skip to lessons</a>
    <TopBar dark={dark} setDark={setDark} done={done}/>
    <main id="main">
      <div className="in"><div className="head"><span className="logotile"><span className="logo"/></span><p><b>{done?'Welcome back':'Learn and build'}</b><span>Your lessons and projects</span></p><div>{done>0&&<Ask className="only"/>}<Theme className="only" dark={dark} setDark={setDark}/></div></div><Progress done={done}/></div>
      <Road/><Lessons done={done}/>
      <footer className="in">Nobody can promise you a job. What you'll have is real work that you can open, explain and change in front of someone. Your code and progress stay in this browser, and clearing its data removes them.</footer>
    </main>
    <BottomBar/>
  </>;
}
