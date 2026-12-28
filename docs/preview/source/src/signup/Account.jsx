import {useRef,useState} from 'react';
import Icon,{GitHub,Google} from './Icon.jsx';
import Field from './Field.jsx';
import {send} from './send.js';
import {say} from '../say.js';

const CHECK={
  first:v=>v.trim()?'':'Add your first name.',
  last:v=>v.trim()?'':'Add your last name.',
  email:v=>!v.trim()?'Add your email address.':/^\S+@\S+\.\S+$/.test(v.trim())?'':'That email looks incomplete. It should look like ada@example.com.',
  password:v=>v.length>=8?'':v?`Add ${8-v.length} more character${v.length===7?'':'s'}.`:'Choose a password with at least 8 characters.'};

export default function Account({done}){
  const [v,setV]=useState({first:'',last:'',email:'',password:''}),[wrong,setWrong]=useState({}),[show,setShow]=useState(false),[state,setState]=useState('');
  const form=useRef(),busy=state==='busy';
  const field=name=>({name,value:v[name],wrong:wrong[name],onChange:e=>{const text=e.target.value;setV({...v,[name]:text});if(wrong[name])setWrong({...wrong,[name]:CHECK[name](text)})}});
  async function submit(e){
    e.preventDefault();if(busy)return;
    const bad=Object.fromEntries(Object.keys(CHECK).map(k=>[k,CHECK[k](v[k])])),first=Object.keys(bad).find(k=>bad[k]);
    setWrong(bad);setState('');if(first)return form.current.elements[first].focus();
    setState('busy');
    try{await send();done(v.first.trim())}catch{setState('failed')}
  }
  return <><h2 tabIndex="-1">Create your account</h2><p className="lead">Keep your progress and pick it up on any device.</p>
    <div className="two"><button className="other" onClick={()=>say('On the real site, this opens Google.')}><Google/>Google</button><button className="other" onClick={()=>say('On the real site, this opens GitHub.')}><GitHub/>GitHub</button></div>
    <p className="or"><span>Or</span></p>
    <form ref={form} onSubmit={submit} noValidate>
      <div className="two"><Field label="First name" placeholder="e.g. Ada" autoComplete="given-name" {...field('first')}/><Field label="Last name" placeholder="e.g. Okafor" autoComplete="family-name" {...field('last')}/></div>
      <Field label="Email" type="email" inputMode="email" placeholder="e.g. ada@example.com" autoComplete="email" {...field('email')}/>
      <Field label="Password" type={show?'text':'password'} placeholder="Choose a password" autoComplete="new-password" help="At least 8 characters." {...field('password')}><button type="button" className="eye" aria-label="Show password" aria-pressed={show} onClick={()=>setShow(!show)}><Icon k={show?'eye':'eyeoff'}/></button></Field>
      {state==='failed'&&<p className="failed" role="alert"><Icon k="warn"/>We couldn't create your account. Check your signal and try again. What you typed is still here.</p>}
      <button className="go" aria-disabled={busy}>{busy?<><Icon k="spin"/>Creating your account</>:state==='failed'?'Try again':'Sign up'}</button>
    </form>
    <p className="end">Already have an account? <a href="#login" onClick={e=>{e.preventDefault();say('On the real site, this opens the log-in page.')}}>Log in</a></p>
    <p className="end skip"><a href="../" onClick={e=>{if(location.protocol==='file:'||location.protocol==='blob:'||location.protocol==='about:'){e.preventDefault();say('This opens the lessons, with no account needed.')}}}>Start learning without an account</a></p></>;
}
