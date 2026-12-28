// The code editor and the terminal beside it.
import {useEffect,useRef,useState} from 'react';
import {py,ready,start} from './python.js';
import {Icon} from './Bits.jsx';

const WORDS=/^(and|as|assert|break|class|continue|def|del|elif|else|except|finally|for|from|global|if|import|in|is|lambda|None|not|or|pass|raise|return|self|True|False|try|while|with|yield)$/;
const paint=src=>[...src.matchAll(/(#[^\n]*)|([fr]?"(?:\\.|[^"\\\n])*"?|[fr]?'(?:\\.|[^'\\\n])*'?)|\b(\d+(?:\.\d+)?)\b|([A-Za-z_]\w*)|([\s\S])/g)].map(([m,c,s,d,w],i)=>{const k=c?'c':s?'s':d?'n':w&&WORDS.test(w)?'k':'';return k?<span key={i} className={k}>{m}</span>:m});
const KEYS=['Tab','(',')','"',"'",':','=','[',']','{','}','_','+','#'];
// Everything from the error report on is shown in the error colour.
const split=(text,bad)=>{if(!bad)return [text,''];const t=text.lastIndexOf('Traceback (most'),i=t>=0?t:text.lastIndexOf('  File "main.py"');return i<0?[text,'']:[text.slice(0,i),text.slice(i)]};

export default function Lab({code,setCode,reset}){
  const box=useRef(),view=useRef(),job=useRef(0),answer=useRef(),leaving=useRef(false),[term,setTerm]=useState({state:'idle'});
  useEffect(()=>{start().catch(()=>{});return ()=>{job.current++}},[]);
  const put=t=>{const a=box.current;a.focus();if(!document.execCommand?.('insertText',false,t)){a.setRangeText(t,a.selectionStart,a.selectionEnd,'end');setCode(a.value)}};
  function keys(e){
    const a=e.target,line=a.value.slice(0,a.selectionStart).split('\n').pop();
    if(e.key==='Escape'){leaving.current=true;return}
    if(e.key==='Tab'&&!leaving.current&&!e.shiftKey){e.preventDefault();put('    ')}
    else if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();run()}
    else if(e.key==='Enter'){e.preventDefault();put('\n'+line.match(/^ */)[0]+(/:\s*(#.*)?$/.test(line)?'    ':''))}
    else if(e.key==='Backspace'&&a.selectionStart===a.selectionEnd&&line&&!line.trim()&&line.length%4===0){e.preventDefault();a.setSelectionRange(a.selectionStart-4,a.selectionStart);if(!document.execCommand?.('delete')){a.setRangeText('');setCode(a.value)}}
    leaving.current=false}
  async function run(){
    const me=++job.current,answers=[],seed=1+Math.floor(Math.random()*1e9);
    setTerm({state:'busy',text:ready?'Running...':'Loading Python. This happens once, and a slow connection can take a little while...'});
    for(;;){
      const r=await py('run',{src:code,in:answers,files:{},seed});if(me!==job.current)return;
      if(r.res.state==='input'){setTerm({state:'ask',text:r.out});const a=await new Promise(ok=>{answer.current=ok});if(me!==job.current)return;answers.push(a);continue}
      const [text,bad]=split(r.out,r.res.state==='error');setTerm({state:'done',text,bad:[bad,r.stop].filter(Boolean).join('\n')});return}
  }
  return <div className="coder">
    <div className="edit"><div className="strip"><span>main.py</span><button className="tool" onClick={reset}><Icon k="again"/>Start over</button><button className="go press" onClick={run}><Icon k="run"/>Run</button></div>
      <div className="ed"><div className="nums" aria-hidden="true">{code.split('\n').map((_,i)=><i key={i}>{i+1}</i>)}</div>
        <div className="wrap"><pre ref={view} aria-hidden="true">{paint(code)}{'\n'}</pre><textarea ref={box} value={code} onChange={e=>setCode(e.target.value)} onKeyDown={keys} onScroll={e=>{view.current.style.transform=`translate(${-e.target.scrollLeft}px,${-e.target.scrollTop}px)`}} style={{height:code.split('\n').length*26+60}} aria-label="Your code" aria-describedby="leave" spellCheck="false" autoCapitalize="off" autoComplete="off" autoCorrect="off" wrap="off"/></div></div>
      <p className="leave" id="leave">Press Esc, then Tab, to leave the editor.</p>
      <div className="keys" role="group" aria-label="Symbols">{KEYS.map(k=><button key={k} onPointerDown={e=>e.preventDefault()} onClick={()=>put(k==='Tab'?'    ':k)}>{k}</button>)}</div></div>
    <div className="result"><div className="strip"><span>Terminal</span>{term.state!=='idle'&&<button className="tool" onClick={()=>{job.current++;setTerm({state:'idle'})}}>Clear</button>}</div>
      <div className="tout" role="log" aria-label="Terminal">{term.state==='idle'?<p>Press Run to see what your code does.</p>:<><p>$ python main.py</p>{term.state==='busy'?<p>{term.text}</p>:<pre>{term.text}{term.bad&&<em>{term.bad}</em>}</pre>}
        {term.state==='done'&&!term.text&&!term.bad&&<p>It ran, but showed nothing on screen.</p>}
        {term.state==='ask'&&<form onSubmit={e=>{e.preventDefault();answer.current(e.target.elements[0].value)}}><input aria-label="Type your answer and press Enter" autoFocus autoComplete="off" autoCapitalize="off" enterKeyHint="send" key={term.text}/></form>}</>}</div></div>
  </div>;
}
