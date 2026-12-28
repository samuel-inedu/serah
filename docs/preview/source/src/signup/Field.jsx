import {useId} from 'react';
import Icon from './Icon.jsx';

export default function Field({label,help,wrong,children,...input}){
  const id=useId(),note=wrong||help;
  return <div className="field"><label htmlFor={id}>{label}</label>
    <div className="box"><input id={id} aria-invalid={!!wrong} aria-describedby={note?id+'n':undefined} {...input}/>{children}</div>
    {note&&<p id={id+'n'} className={wrong?'bad':''}>{wrong&&<Icon k="warn"/>}{note}</p>}</div>;
}
